#!/usr/bin/env python3
"""Non-destructive audit of PINCHCO benchmark stream and utility transcriptions.

Raw source-table CSVs are immutable. This tool reports source/derived distinctions,
normalizes temperatures to Celsius for comparison, checks only directly reported
mCp/Q pairs, profiles utilities, and detects repeated/scale-related stream systems.
"""
from __future__ import annotations
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

AUDIT_VERSION = "2026-12-17.2"
BASE = Path(__file__).resolve().parents[1]
OUT = BASE / "validation"

def read_rows(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def sha256(path: Path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def first_present(row, candidates):
    return next((k for k in candidates if k in row), None)

def as_float(value):
    if value is None or str(value).strip() == "":
        return None
    x = float(str(value).strip())
    if not math.isfinite(x):
        raise ValueError(f"non-finite numeric value: {value}")
    return x

def row_type(row):
    return str(row.get("stream_type") or row.get("stream_type_source_class") or row.get("Designation") or "").strip().lower()

def direction_of(value):
    v = value.lower()
    # Utility rows are audited in utilities*.csv, not counted as process streams.
    if v in ("hot_utility", "cold_utility", "hot utility", "cold utility", "hotutility", "coldutility"):
        return "non_process"
    if v.startswith("hot"):
        return "hot"
    if v.startswith("cold"):
        return "cold"
    return "non_process"

def source_role(value):
    v = value.lower()
    if "utility" in v:
        return "utility_related"
    return "process_or_unresolved"

def temp_fields(row):
    s = first_present(row, ["supply_temperature_C", "supply_temperature_K", "Supply Temp", "T_in"])
    t = first_present(row, ["target_temperature_C", "target_temperature_K", "Target Temp", "T_out"])
    if not s or not t:
        return None, None, None
    unit = "K" if s.endswith("_K") else "C"
    return s, t, unit

def mcp_field(row):
    # Exclude explicitly derived values; only source-reported or cross-source reported values count as independent checks.
    candidates = [k for k in row if "mcp" in k.lower() and "derived" not in k.lower()]
    for k in candidates:
        if str(row.get(k, "")).strip() != "":
            return k
    return None

def parse_stream_file(path: Path):
    rows = read_rows(path)
    normalized = []
    audit = []
    flags = []
    counts = Counter()
    for row_no, row in enumerate(rows, start=2):
        stype = row_type(row)
        direction = direction_of(stype)
        if direction == "non_process":
            continue
        sid = str(row.get("stream_id") or row.get("Number") or row.get("number") or "").strip()
        sf, tf, unit = temp_fields(row)
        qf = first_present(row, ["heat_duty_kW", "heat_duty_source_value", "heat_duty"])
        if not sid or not sf or not tf or not qf:
            flags.append({"file": str(path.relative_to(BASE)), "row": row_no, "stream_id": sid,
                          "severity": "critical", "issue": "missing stream identity, temperature or heat-duty column"})
            continue
        try:
            ts_raw, tt_raw = as_float(row[sf]), as_float(row[tf])
            q_raw = as_float(row[qf])
        except Exception as e:
            flags.append({"file": str(path.relative_to(BASE)), "row": row_no, "stream_id": sid,
                          "severity": "critical", "issue": str(e)})
            continue
        if ts_raw is None or tt_raw is None or q_raw is None:
            flags.append({"file": str(path.relative_to(BASE)), "row": row_no, "stream_id": sid,
                          "severity": "review", "issue": "missing source temperature or heat duty"})
            continue
        ts_c = ts_raw - 273.15 if unit == "K" else ts_raw
        tt_c = tt_raw - 273.15 if unit == "K" else tt_raw
        dt = abs(tt_raw - ts_raw)
        if direction == "hot" and ts_raw < tt_raw - 1e-9:
            flags.append({"file": str(path.relative_to(BASE)), "row": row_no, "stream_id": sid,
                          "severity": "critical", "issue": "hot stream target exceeds supply temperature"})
        if direction == "cold" and ts_raw > tt_raw + 1e-9:
            flags.append({"file": str(path.relative_to(BASE)), "row": row_no, "stream_id": sid,
                          "severity": "critical", "issue": "cold stream target is below supply temperature"})
        phase = str(row.get("phase_note") or "").lower()
        field_mcp = mcp_field(row)
        mcp = as_float(row[field_mcp]) if field_mcp else None
        derived_mcp = q_raw / dt if dt > 1e-12 else None
        status = "excluded_phase_change_or_isothermal" if ("isothermal" in phase or "phase" in phase) else "not_checkable_no_reported_mCp"
        calc_q = None
        rel = None
        if field_mcp and mcp is not None:
            if dt <= 1e-12 and ("isothermal" in phase or "phase" in phase):
                status = "excluded_phase_change_or_isothermal"
            elif dt <= 1e-12:
                status = "review_zero_deltaT"
                flags.append({"file": str(path.relative_to(BASE)), "row": row_no, "stream_id": sid,
                              "severity": "review", "issue": "reported mCp with zero temperature change; check latent/isothermal treatment"})
            else:
                calc_q = mcp * dt
                rel = 100.0 * (calc_q - q_raw) / max(abs(q_raw), 1e-12)
                if abs(rel) <= 0.1:
                    status = "pass_within_0.1_percent"
                elif abs(rel) <= 1.0:
                    status = "pass_rounding_review"
                    flags.append({"file": str(path.relative_to(BASE)), "row": row_no, "stream_id": sid,
                                  "severity": "review", "issue": f"reported mCp × |dT| differs from Q by {rel:.4f}%"})
                else:
                    status = "fail_energy_balance"
                    flags.append({"file": str(path.relative_to(BASE)), "row": row_no, "stream_id": sid,
                                  "severity": "critical", "issue": f"reported mCp × |dT| differs from Q by {rel:.4f}%"})
        source_unit_status = "ambiguous_source_header_MW_vs_kW" if qf == "heat_duty_source_value" else "source_reported_kW"
        # This Case 9 compact table is the original benchmark classification. The enhanced table carries a later process/utility boundary split.
        boundary_status = "legacy_case9_boundary_requires_enhanced_crosswalk" if "Case-9-Castillo" in str(path) and path.name == "streams.csv" else source_role(stype)
        counts[direction] += 1
        counts[boundary_status] += 1
        normalized.append({
            "source_file": str(path.relative_to(BASE)), "source_row": row_no, "stream_id": sid,
            "stream_type_source": stype, "direction": direction, "process_boundary_role": boundary_status,
            "supply_temperature_source": ts_raw, "target_temperature_source": tt_raw,
            "temperature_source_unit": unit, "supply_temperature_C": round(ts_c, 8),
            "target_temperature_C": round(tt_c, 8), "heat_duty_source_value": q_raw,
            "heat_duty_standardized_kW": "" if qf == "heat_duty_source_value" else q_raw,
            "heat_duty_unit_status": source_unit_status, "reported_mCp_field": field_mcp or "",
            "reported_mCp_kW_K": "" if mcp is None else mcp,
            "mCp_derived_from_Q_dT_not_independent": "" if derived_mcp is None else round(derived_mcp, 8),
            "energy_balance_status": status, "calculated_Q_from_reported_mCp_kW": "" if calc_q is None else round(calc_q, 8),
            "relative_difference_percent": "" if rel is None else round(rel, 8),
            "phase_note": row.get("phase_note", "")
        })
        audit.append({
            "source_file": str(path.relative_to(BASE)), "source_row": row_no, "stream_id": sid,
            "direction": direction, "reported_mCp_field": field_mcp or "",
            "reported_mCp_kW_K": "" if mcp is None else mcp, "deltaT_source_unit": dt,
            "temperature_unit": unit, "source_Q": q_raw, "source_Q_field": qf,
            "Q_from_reported_mCp": "" if calc_q is None else round(calc_q, 8),
            "relative_difference_percent": "" if rel is None else round(rel, 8),
            "status": status
        })
    # Duplicate identities within a single source file are warnings, not silent row deletion.
    keys = [(r["direction"], r["stream_id"]) for r in normalized]
    for key, n in Counter(keys).items():
        if n > 1:
            flags.append({"file": str(path.relative_to(BASE)), "row": "", "stream_id": key[1],
                          "severity": "critical", "issue": f"duplicate stream identity {key[0]}/{key[1]} occurs {n} times"})
    return normalized, audit, flags, dict(counts)

def utility_profile(path: Path):
    rows = read_rows(path)
    result = []
    for row_no, row in enumerate(rows, start=2):
        cost_field = first_present(row, ["annual_cost_per_kW_year", "annual_cost_currency", "utility_specific_annual_cost"])
        cost = as_float(row.get(cost_field)) if cost_field else None
        q_field = first_present(row, ["heat_duty_kW", "heat_duty_source_value"])
        q = as_float(row.get(q_field)) if q_field else None
        utility_id = str(row.get("utility_id") or row.get("Designation") or "").strip()
        currency = str(row.get("currency") or row.get("annual_cost_currency") or "not_stated").strip()
        result.append({
            "source_file": str(path.relative_to(BASE)), "source_row": row_no,
            "utility_id": utility_id, "heat_duty_source_value": "" if q is None else q,
            "heat_duty_field": q_field or "", "annual_cost_source_value": "" if cost is None else cost,
            "annual_cost_field": cost_field or "", "currency_or_source_units": currency,
            "cost_outlier_flag": "review_unusually_high_source_cost" if cost is not None and cost > 10000 else ""
        })
    return result

def overlap_review(stream_tables):
    output = []
    for i, (path_a, rows_a) in enumerate(stream_tables):
        map_a = {(r["direction"], r["stream_id"]): r for r in rows_a}
        for path_b, rows_b in stream_tables[i+1:]:
            map_b = {(r["direction"], r["stream_id"]): r for r in rows_b}
            shared = sorted(set(map_a) & set(map_b))
            if not shared:
                continue
            same_temp = True
            ratios = []
            for key in shared:
                a, b = map_a[key], map_b[key]
                if abs(a["supply_temperature_C"]-b["supply_temperature_C"]) > 0.01 or abs(a["target_temperature_C"]-b["target_temperature_C"]) > 0.01:
                    same_temp = False
                    break
                qa, qb = a["heat_duty_source_value"], b["heat_duty_source_value"]
                if abs(qb) > 1e-12:
                    ratios.append(qa/qb)
            if not same_temp or not ratios:
                continue
            ratio = sum(ratios)/len(ratios)
            max_ratio_deviation = max(abs(x-ratio) for x in ratios)
            if len(map_a)==len(map_b)==len(shared) and max_ratio_deviation <= max(abs(ratio),1)*1e-6:
                relation = "same_streams_same_duties" if abs(ratio-1)<=1e-6 else "same_streams_scaled_duties"
            elif max_ratio_deviation <= max(abs(ratio),1)*1e-3:
                relation = "shared_topology_scaled_or_partial_variant"
            else:
                relation = "same_temperatures_but_duty_values_differ"
            output.append({
                "source_file_a":str(path_a.relative_to(BASE)),"source_file_b":str(path_b.relative_to(BASE)),
                "shared_streams":len(shared),"rows_a":len(map_a),"rows_b":len(map_b),
                "same_supply_target_temperatures":True,"mean_Q_ratio_a_over_b":round(ratio,8),
                "max_Q_ratio_deviation":round(max_ratio_deviation,8),"relationship":relation
            })
    return output

def write_csv(path, rows, fields=None):
    if fields is None:
        fields = list(rows[0]) if rows else ["status"]
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    case_dirs = sorted(p for p in BASE.glob("Case-*") if p.is_dir())
    derived_case9_names = {
        "streams-process-boundary-view.csv",
        "utility-related-boundary-rows.csv",
        "energy-balance-reconciliation-enhanced.csv"
    }
    stream_files = sorted(p for d in case_dirs for p in d.glob("streams*.csv")
                          if p.name not in derived_case9_names)
    if len(case_dirs) != 20:
        raise AssertionError(f"Expected 20 PINCHCO case folders, found {len(case_dirs)}")
    if len(stream_files) < 20:
        raise AssertionError(f"Expected at least 20 stream tables, found {len(stream_files)}")

    normalized_all, audit_all, flags_all, file_profiles, stream_tables = [], [], [], [], []
    for path in stream_files:
        normalized, audit, flags, counts = parse_stream_file(path)
        normalized_all.extend(normalized)
        audit_all.extend(audit)
        flags_all.extend(flags)
        stream_tables.append((path, normalized))
        checkable = [x for x in audit if x["status"] in ("pass_within_0.1_percent","pass_rounding_review","fail_energy_balance")]
        failed = [x for x in audit if x["status"] == "fail_energy_balance"]
        max_abs = max((abs(float(x["relative_difference_percent"])) for x in checkable), default=None)
        file_profiles.append({
            "source_file":str(path.relative_to(BASE)),"stream_rows":len(normalized),
            "hot_rows":counts.get("hot",0),"cold_rows":counts.get("cold",0),
            "utility_related_rows":counts.get("utility_related",0),
            "legacy_boundary_unresolved_rows":counts.get("legacy_case9_boundary_requires_enhanced_crosswalk",0),
            "reported_mCp_checks":len(checkable),"failed_energy_balance_checks":len(failed),
            "max_abs_relative_difference_percent":"" if max_abs is None else round(max_abs,8),
            "rows_without_independent_mCp_check":sum(x["status"]=="not_checkable_no_reported_mCp" for x in audit),
            "rows_excluded_as_phase_change":sum(x["status"]=="excluded_phase_change_or_isothermal" for x in audit)
        })

    utility_files = sorted(p for d in case_dirs for p in d.glob("utilities*.csv"))
    utility_all = [r for p in utility_files for r in utility_profile(p)]
    case9 = BASE / "Case-9-Castillo-11-stream"
    process_view = read_rows(case9 / "streams-process-boundary-view.csv")
    utility_view = read_rows(case9 / "utility-related-boundary-rows.csv")
    enhanced_balance = read_rows(case9 / "energy-balance-reconciliation-enhanced.csv")
    expected_process_ids = {"H1","H2","H3","H6","C1","C2","C3"}
    expected_utility_ids = {"H4","H5","C4","C5","CW"}
    process_ids = {r["stream_id"] for r in process_view}
    utility_ids = {r["stream_id"] for r in utility_view}
    if len(process_view) != 7 or process_ids != expected_process_ids:
        raise AssertionError("Case 9 process-boundary view must contain H1/H2/H3/H6/C1/C2/C3 only")
    if len(utility_view) != 5 or utility_ids != expected_utility_ids:
        raise AssertionError("Case 9 utility-boundary view must contain H4/H5/C4/C5/CW only")
    legacy_c4 = next(r for r in read_rows(case9 / "streams.csv") if r["stream_id"] == "C4")
    enhanced_c4 = next(r for r in utility_view if r["stream_id"] == "C4")
    if abs(float(legacy_c4["heat_duty_kW"]) - 54.87) > 1e-6 or abs(float(enhanced_c4["heat_duty_kW"]) - 493.21) > 1e-6:
        raise AssertionError("Case 9 legacy vs. corrected C4 values changed unexpectedly")
    case9_errors = []
    for r in enhanced_balance:
        qcalc = float(r["mCp_kW_K_reported"]) * abs(float(r["source_Tt_C"]) - float(r["source_Ts_C"]))
        qsource = float(r["source_Q_kW"])
        rel = abs(100 * (qcalc-qsource) / max(abs(qsource), 1e-12))
        case9_errors.append(rel)
    if len(enhanced_balance) != 12 or max(case9_errors) > 0.02:
        raise AssertionError("Case 9 enhanced mCp/Q reconciliation failed or exceeded 0.02%")
    case9_boundary_audit = {
        "process_stream_count":len(process_view),"process_stream_ids":sorted(process_ids),
        "utility_related_and_cooling_rows":len(utility_view),"utility_related_ids":sorted(utility_ids),
        "enhanced_mCp_Q_checks":len(enhanced_balance),
        "max_absolute_relative_difference_percent":round(max(case9_errors),8),
        "legacy_compact_C4_duty_kW":float(legacy_c4["heat_duty_kW"]),
        "enhanced_corrected_C4_duty_kW":float(enhanced_c4["heat_duty_kW"]),
        "status":"PASS; source versions retained separately"
    }
    all_case_csv = sorted(p for d in case_dirs for p in d.glob("*.csv"))
    derived_case_csv = [p for p in all_case_csv if p.name in derived_case9_names]
    source_csv = [p for p in all_case_csv if p.name not in derived_case9_names]
    integrity = [
        {"source_file":str(p.relative_to(BASE)),
         "file_role":"derived_case9_view" if p in derived_case_csv else "source_or_existing_case_table",
         "bytes":p.stat().st_size,"sha256":sha256(p)}
        for p in all_case_csv
    ]
    overlaps = overlap_review(stream_tables)

    # Explicit lineage findings across the PINCHCO archive and the separately archived OpenHENS cases.
    external_lineage = [
      {"source_a":"PINCHCO Case 9 compact streams.csv","source_b":"OpenHENS Eleven-stream-Castillo-et-al-1998-1.csv",
       "relationship":"same underlying 11-stream Castillo benchmark; different formats/transcription context",
       "handling":"one benchmark lineage, not independent datasets; Case 9 enhanced version adds process/utility boundary metadata and corrected C4 BFW duty"},
      {"source_a":"PINCHCO Case 16 Bjork-Pettersson 15-stream","source_b":"OpenHENS Fifteen-stream-Bjork-and-Petterson-2003-1.csv",
       "relationship":"same 15-stream literature benchmark topology and source values",
       "handling":"one benchmark lineage; do not count as two independent industrial datasets"},
      {"source_a":"PINCHCO Case 8 Shenoy 2H2C variants","source_b":"PINCHCO Case 21 Shenoy 4-stream",
       "relationship":"same four process streams; utility/shift and optimization context varies",
       "handling":"same benchmark family; preserve each source variant and settings separately"},
      {"source_a":"PINCHCO Case 13 Ahmad mid-size","source_b":"PINCHCO Case 19 Ahmad small",
       "relationship":"same five-stream temperature topology; heat duties scale approximately 10:1",
       "handling":"scale variants of a related literature problem, not independent plants"},
      {"source_a":"PINCHCO Case 20 Problem 1","source_b":"PINCHCO Case 22 Example 1 2018 literature variant",
       "relationship":"same six-stream values and source mCp; separate literature cross-reference",
       "handling":"one stream-data lineage; retain case-specific literature results and provenance"},
      {"source_a":"PINCHCO Case 15 9SP Aromatics","source_b":"PINCHCO Case 4 9SP Aromatics Table 4.1",
       "relationship":"same nine streams; Case 4 supplies the reported mCp crosswalk absent from Case 15 Table 15.1",
       "handling":"one 9SP dataset; mCp is source-reported cross-source, not independently derived"}
    ]

    direct_checks = [x for x in audit_all if x["status"] in ("pass_within_0.1_percent","pass_rounding_review","fail_energy_balance")]
    failed_checks = [x for x in direct_checks if x["status"] == "fail_energy_balance"]
    review_flags = [x for x in flags_all if x["severity"]=="review"]
    critical_flags = [x for x in flags_all if x["severity"]=="critical"]
    cost_outliers = [x for x in utility_all if x["cost_outlier_flag"]]

    write_csv(OUT/"stream-balance-audit-detail.csv", audit_all)
    write_csv(OUT/"normalized-streams-source-preserving.csv", normalized_all)
    write_csv(OUT/"case-stream-file-profile.csv", file_profiles)
    write_csv(OUT/"utility-source-profile.csv", utility_all)
    write_csv(OUT/"source-file-integrity.csv", integrity)
    write_csv(OUT/"within-archive-overlap-review.csv", overlaps)
    write_csv(OUT/"cross-archive-lineage-review.csv", external_lineage)
    write_csv(OUT/"data-quality-flags.csv", flags_all, ["file","row","stream_id","severity","issue"])

    unique_stream_signatures = {
      (r["direction"], round(r["supply_temperature_C"], 6), round(r["target_temperature_C"], 6),
       round(r["heat_duty_source_value"], 6))
      for r in normalized_all
    }
    summary = {
      "audit_version":AUDIT_VERSION,
      "case_folder_count":len(case_dirs),"stream_table_file_count":len(stream_files),
      "utility_table_file_count":len(utility_files),"raw_csv_file_count":len(source_csv),
      "derived_case_view_csv_count":len(derived_case_csv),
      "all_case_csv_files_hashed":len(all_case_csv),
      "case9_boundary_view_audit":case9_boundary_audit,
      "stream_rows_across_all_variants":len(normalized_all),
      "unique_direction_temperature_duty_signatures_within_PINCHCO":len(unique_stream_signatures),
      "source_row_balance_checks_include_repeated_variants":True,
      "hot_rows":sum(x["hot_rows"] for x in file_profiles),
      "cold_rows":sum(x["cold_rows"] for x in file_profiles),
      "independent_mCp_Q_checks":len(direct_checks),
      "failed_independent_mCp_Q_checks":len(failed_checks),
      "max_absolute_relative_difference_percent":round(max((abs(float(x["relative_difference_percent"])) for x in direct_checks),default=0),8),
      "uncheckable_rows_without_reported_mCp":sum(x["rows_without_independent_mCp_check"] for x in file_profiles),
      "phase_change_or_isothermal_rows_excluded":sum(x["rows_excluded_as_phase_change"] for x in file_profiles),
      "utility_rows_profiled":len(utility_all),
      "unusually_high_utility_cost_records":len(cost_outliers),
      "within_archive_overlap_pairs":len(overlaps),
      "cross_archive_lineage_findings":len(external_lineage),
      "review_flags":len(review_flags),"critical_flags":len(critical_flags),
      "temperature_normalization":"all _K source temperatures converted to degC; raw source temperatures retained in normalized output",
      "non_destructive":True
    }
    (OUT/"audit-summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")

    lines=[
      "# PINCHCO benchmark archive — independent audit",
      "",
      "## Coverage",
      "",
      f"- Case folders: {len(case_dirs)}",
      f"- Stream-table CSV files (including variants): {len(stream_files)}",
      f"- Utility-table CSV files (including variants): {len(utility_files)}",
      f"- Source/existing case CSV files: {len(source_csv)}",
      f"- Derived Case 9 boundary/reconciliation CSV views: {len(derived_case_csv)}",
      f"- All case CSVs hashed: {len(all_case_csv)}",
      f"- Stream rows across all stream-table variants: {len(normalized_all)} (do not sum as independent streams)",
      f"- Unique direction/temperature/duty signatures within PINCHCO: {len(unique_stream_signatures)} (exact source-value signature; not necessarily unique plant observations)",
      "",
      "## Independent mCp × |ΔT| checks",
      "",
      f"- Directly source-reported mCp/Q pairs checked across CSV records: {len(direct_checks)} (repeated variants are included; not an independent-plant count)",
      f"- Failed checks (>1% difference): {len(failed_checks)}",
      f"- Maximum absolute relative difference: {summary['max_absolute_relative_difference_percent']}%",
      f"- Rows without directly reported mCp: {summary['uncheckable_rows_without_reported_mCp']}",
      f"- Isothermal/phase-change rows excluded from sensible-heat checks: {summary['phase_change_or_isothermal_rows_excluded']}",
      "",
      "Only source-reported mCp is used for independent energy-balance checking. Fields explicitly named as derived are not treated as independent measurements. Derived mCp=Q/|ΔT| is provided separately for screening and is not counted as validation.",
      "",
      "## Case 9 process-boundary view verification",
      "",
      f"- Process-only rows: {case9_boundary_audit['process_stream_count']} ({', '.join(case9_boundary_audit['process_stream_ids'])})",
      f"- Utility-related / cooling rows: {case9_boundary_audit['utility_related_and_cooling_rows']} ({', '.join(case9_boundary_audit['utility_related_ids'])})",
      f"- Enhanced mCp/Q checks: {case9_boundary_audit['enhanced_mCp_Q_checks']}; maximum relative difference {case9_boundary_audit['max_absolute_relative_difference_percent']}%.",
      f"- Legacy compact C4: {case9_boundary_audit['legacy_compact_C4_duty_kW']} kW; enhanced corrected C4: {case9_boundary_audit['enhanced_corrected_C4_duty_kW']} kW. Both source versions remain preserved separately.",
      "",
      "## Important source and boundary warnings",
      "",
      "- Case 6 MAGNETS: source heat and U*f headers state MW-based units while narrative/utility loads are kW-scale. Source values are preserved; standardized kW use is not authorized until source units are resolved.",
      "- Case 9 Castillo: conventional 11-row benchmark includes BFW/steam rows treated as process streams in older networks. Enhanced transcription classifies H4/H5/C4/C5 as utility-related and CW as utility. It also contains corrected BFW C4 duty 493.21 kW, whereas the compact legacy table has 54.87 kW; never merge these versions silently.",
      "- Case 13 and Case 19 are mid-size/small scale variants with the same temperature topology and approximately 10:1 duties.",
      "- Case 8 and Case 21 share the same four process streams but use different utility/optimization contexts.",
      "- Case 15's mCp comes from a second PINCHCO source table (Case 4 Table 4.1), not Case 15 Table 15.1 itself.",
      "- Case 25 utility costs are exceptionally high and unexplained in the source; retain only for sensitivity analysis.",
      "- Case 26 Example 1 includes latent/isothermal streams; only two sensible streams are checked.",
      "- Missing mCp, utility duty, currency or source property is left blank; no inferred value replaces the source.",
      "",
      "## Utility-cost outliers",
      ""
    ]
    if cost_outliers:
        for x in cost_outliers:
            lines.append(f"- {x['source_file']} / {x['utility_id']}: {x['annual_cost_source_value']} ({x['currency_or_source_units']}); source value retained and flagged for economic sensitivity.")
    else:
        lines.append("- None detected by the simple screening threshold.")
    lines += [
      "",
      "## Dataset lineage / overlap",
      "",
      "See cross-archive-lineage-review.csv and within-archive-overlap-review.csv. Repeated benchmark variants are retained as source variants but must not be counted as independent industrial plants or independent stream datasets.",
      "",
      "## Data-quality flags",
      "",
      f"- Review flags: {len(review_flags)}",
      f"- Critical flags: {len(critical_flags)}"
    ]
    for x in flags_all:
        lines.append(f"- {x['severity'].upper()}: {x['file']} row {x['row']} stream {x['stream_id']}: {x['issue']}")
    lines += [
      "",
      "## Disposition",
      "",
      "PINCHCO files remain literature benchmark transcriptions, not plant historian datasets. The derived normalized view preserves original fields, records temperature conversions separately and does not infer missing mCp or utilities. Source PDFs are linked, not mirrored; numerical table reuse rights are not stated as a blanket open-data licence. Review individual source permissions before redistribution.",
      ""
    ]
    (OUT/"QA-REPORT.md").write_text("\n".join(lines),encoding="utf-8")

    print(f"PINCHCO audit complete: {len(case_dirs)} folders; {len(stream_files)} source stream tables; {len(source_csv)} source CSVs and {len(derived_case_csv)} derived views")
    print(f"Directly reported mCp/Q checks: {len(direct_checks)}; failed: {len(failed_checks)}; critical structural/direction flags: {len(critical_flags)}")
    if critical_flags or failed_checks:
        print("Review QA-REPORT.md and data-quality-flags.csv; raw source files remain unchanged.")

if __name__ == "__main__":
    main()
