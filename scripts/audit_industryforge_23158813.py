#!/usr/bin/env python3
"""Audit IndustryForge 2023 archive, Parquet schemas and refinery context rows."""
from __future__ import annotations
import csv, hashlib, json, math, re, zipfile
from collections import defaultdict, Counter
from pathlib import Path
import pyarrow as pa
import pyarrow.parquet as pq

ROOT = Path("datasets/open-data-2022-plus")
RAW = ROOT / "raw/23158813"
ZIP_PATH = RAW / "industryforge_2023_20261003-1738.zip"
OUT = ROOT / "validation/23158813"

def write_csv(path, rows, fields=None):
    rows = list(rows)
    fields = fields or (list(rows[0]) if rows else [])
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def checksum_entries(path):
    out = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        digest, name = line.split(None, 1)
        out[name.strip().lstrip("*")] = digest.lower()
    return out

def safe_sum(rows, col):
    values = []
    for r in rows:
        v = r.get(col)
        if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(float(v)):
            values.append(float(v))
    return (sum(values) if values else "", len(values))

def sanitize_json(value):
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if isinstance(value, dict):
        return {str(k):sanitize_json(v) for k,v in value.items()}
    if isinstance(value, (list, tuple)):
        return [sanitize_json(v) for v in value]
    return value

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    expected = checksum_entries(RAW / "CHECKSUMS.sha256")
    archive_bytes = ZIP_PATH.read_bytes()
    checks = []
    package_names = ["README.md", "LICENSE.txt", "data_dictionary.md", "sources.csv"]
    for name in package_names:
        data = (RAW / name).read_bytes()
        checks.append({"path":name,"expected_sha256":expected[name],"observed_sha256":sha256(data),
                       "status":"PASS" if sha256(data)==expected[name] else "FAIL"})
    archive_name = ZIP_PATH.name
    checks.append({"path":archive_name,"expected_sha256":expected[archive_name],"observed_sha256":sha256(archive_bytes),
                   "status":"PASS" if sha256(archive_bytes)==expected[archive_name] else "FAIL"})

    with zipfile.ZipFile(ZIP_PATH) as zf:
        names = [n for n in zf.namelist() if not n.endswith("/")]
        for name in names:
            data = zf.read(name)
            exp = expected.get(name)
            checks.append({"path":name,"expected_sha256":exp or "MISSING_FROM_CHECKSUM_FILE",
                           "observed_sha256":sha256(data),
                           "status":"PASS" if exp and sha256(data)==exp else "FAIL"})
        missing = sorted(set(expected) - set(package_names) - {archive_name} - set(names))
        extra = sorted(set(names) - set(expected))
        assert not missing, f"checksum-listed archive members missing: {missing}"
        assert not extra, f"archive members absent from checksum file: {extra}"

        base = "industryforge_2023_20261003-1738/"
        manifest = json.loads(zf.read(base+"manifest.json"))
        qa = json.loads(zf.read(base+"qa_report.json"))
        parquet_rows = []
        facilities_table = None
        for name in names:
            if not name.lower().endswith(".parquet"):
                continue
            data = zf.read(name)
            pf = pq.ParquetFile(pa.BufferReader(data))
            meta = pf.metadata
            parquet_rows.append({
                "member":name,
                "rows":meta.num_rows,
                "row_groups":meta.num_row_groups,
                "columns":len(pf.schema_arrow.names),
                "schema_names":"|".join(pf.schema_arrow.names),
                "schema_types":"|".join(str(f.type) for f in pf.schema_arrow),
                "metadata_keys":"|".join(sorted(k.decode("utf-8","replace") if isinstance(k,bytes) else str(k) for k in (meta.metadata or {}).keys()))
            })
            if name == base+"industry/facilities.parquet":
                facilities_table = pq.read_table(pa.BufferReader(data))
        assert facilities_table is not None, "industry/facilities.parquet not found"

    rows = facilities_table.to_pylist()
    columns = facilities_table.schema.names
    sector_counts = Counter(str(r.get("sector") or "NA") for r in rows)
    route_counts = Counter(str(r.get("route") or "NA") for r in rows)
    refinery_rows = [r for r in rows if str(r.get("sector") or "").strip().lower() in {"refinery","petroleum_refining"} or
                     str(r.get("route") or "").strip().lower()=="refinery"]
    refinery_by_country = defaultdict(list)
    for r in refinery_rows:
        refinery_by_country[str(r.get("country") or "NA")].append(r)

    numeric_candidates = [
        "production_t_per_yr","capacity_t_per_yr","heat_demand_mwh_per_yr",
        "electricity_direct_mwh","verified_emissions_t_co2","reported_emissions_t_co2",
        "co2_verified_t","co2_process_t","co2_combustion_t"
    ]
    aggregate = []
    for country, group in sorted(refinery_by_country.items()):
        rec = {"country":country,"facility_product_rows":len(group),
               "unique_facility_ids":len({r.get("facility_id") for r in group if r.get("facility_id")})}
        for col in numeric_candidates:
            if col in columns:
                total, n = safe_sum(group, col)
                rec[col+"_sum_nonnull"] = total
                rec[col+"_nonnull_count"] = n
        if "production_t_per_yr" in columns and "heat_demand_mwh_per_yr" in columns:
            prod, _ = safe_sum(group,"production_t_per_yr")
            heat, _ = safe_sum(group,"heat_demand_mwh_per_yr")
            rec["derived_heat_intensity_mwh_per_t"] = heat/prod if isinstance(prod,(int,float)) and prod>0 and isinstance(heat,(int,float)) else ""
        aggregate.append(rec)

    # Audit whether the refinery heat-demand column contains independent
    # plant-level variation or is generated from a fixed production intensity.
    heat_intensity_audit = []
    ratios_by_country = defaultdict(list)
    for r in refinery_rows:
        prod = r.get("production_t_per_yr")
        heat = r.get("heat_demand_mwh_per_yr")
        if (isinstance(prod, (int, float)) and math.isfinite(float(prod)) and prod > 0
                and isinstance(heat, (int, float)) and math.isfinite(float(heat))):
            ratios_by_country[str(r.get("country") or "NA")].append(float(heat) / float(prod))
    all_heat_ratios = [v for vals in ratios_by_country.values() for v in vals]
    for country, vals in sorted(ratios_by_country.items()):
        ordered = sorted(vals)
        heat_intensity_audit.append({
            "country": country,
            "refinery_rows_with_production_and_heat": len(vals),
            "heat_intensity_min_mwh_per_t": min(vals),
            "heat_intensity_median_mwh_per_t": ordered[len(ordered)//2] if len(ordered)%2 else (ordered[len(ordered)//2-1]+ordered[len(ordered)//2])/2,
            "heat_intensity_max_mwh_per_t": max(vals),
            "rows_matching_0_6_within_1e-9": sum(1 for v in vals if abs(v-0.6) <= 1e-9),
            "distinct_values_rounded_9dp": len({round(v,9) for v in vals}),
            "interpretation": "MODELLED_FIXED_INTENSITY; NOT_INDEPENDENT_MEASUREMENT" if all(abs(v-0.6)<=1e-9 for v in vals) else "VARIABLE_INTENSITY_REQUIRES_SOURCE_REVIEW"
        })
    heat_ratio_match_count = sum(1 for v in all_heat_ratios if abs(v-0.6) <= 1e-9)
    heat_ratio_unique = len({round(v,9) for v in all_heat_ratios})

    rights_sensitive = 0
    for r in refinery_rows:
        tags = " ".join(str(r.get(k) or "") for k in ("coord_source","coord_feed","merge_sources","production_source"))
        if "concawe" in tags.lower():
            rights_sensitive += 1

    assert len(parquet_rows) == 23, f"expected 23 Parquet files, got {len(parquet_rows)}"
    assert len(checks) == 30, f"expected 30 checksum checks, got {len(checks)}"
    assert all(x["status"] == "PASS" for x in checks), "one or more package/archive checksums failed"
    qa_checks = qa.get("checks", []) if isinstance(qa, dict) else []
    if isinstance(qa_checks, dict):
        qa_statuses = Counter(str(v).lower() for v in qa_checks.values())
    elif isinstance(qa_checks, list):
        qa_statuses = Counter(str(x.get("status","unknown")).lower() for x in qa_checks if isinstance(x,dict))
    else:
        qa_statuses = Counter()
    readme = (RAW/"README.md").read_text(encoding="utf-8-sig")
    dictionary = (RAW/"data_dictionary.md").read_text(encoding="utf-8-sig")
    readme_build = re.search(r"(2023_[0-9-]+)", readme)
    dict_build = re.search(r"results/dataset/(\d{4}_[0-9-]+)/", dictionary)
    readme_rows = re.search(r"([0-9][0-9, ]+) installations", readme)
    dict_rows = re.search(r"([0-9][0-9, ]+) rows in the canonical build", dictionary)
    dict_columns = re.search(r"([0-9]+) columns, [0-9][0-9, ]+ rows in the canonical build", dictionary)
    doc_mismatch = bool(dict_build and readme_build and dict_build.group(1) != readme_build.group(1))
    assert manifest.get("version") == "2023_20261003-1738"
    assert len(rows) == 4488 and len({r.get("facility_id") for r in rows if r.get("facility_id")}) == 4488
    assert len(refinery_rows) == 117 and len(refinery_by_country) == 24
    assert rights_sensitive == 93
    assert dict_build and dict_build.group(1) == "2023_20260815-0517"
    assert dict_rows and dict_rows.group(1).strip() == "4 645"
    assert dict_columns and dict_columns.group(1) == "82"
    assert readme_rows and readme_rows.group(1).strip() == "4 488"
    assert qa_statuses.get("pass",0) == 75 and qa_statuses.get("warn",0) == 16 and qa_statuses.get("n/a",0) == 5

    write_csv(OUT/"CHECKSUM-VALIDATION.csv",checks,["path","expected_sha256","observed_sha256","status"])
    write_csv(OUT/"PARQUET-INVENTORY.csv",parquet_rows,["member","rows","row_groups","columns","schema_names","schema_types","metadata_keys"])
    write_csv(OUT/"REFINERY-AGGREGATE-SUMMARY.csv",aggregate)
    write_csv(OUT/"REFINERY-HEAT-INTENSITY-AUDIT.csv",heat_intensity_audit)
    provenance_rows = []
    provenance_columns = ["data_basis","subprocess_basis","quantity_confidence","production_derivation",
        "energy_calibration_basis","coord_source","coord_feed","id_feed","merge_sources","production_source","merge_events","emissions_basis","co2_basis"]
    for col in provenance_columns:
        if col in columns:
            counts = Counter(str(r.get(col) or "NA") for r in refinery_rows)
            for value, count in sorted(counts.items()):
                provenance_rows.append({"field":col,"value":value,"rows":count})
    write_csv(OUT/"REFINERY-PROVENANCE-SUMMARY.csv",provenance_rows,["field","value","rows"])
    anchor_coverage = manifest.get("anchor_coverage",[])
    if isinstance(anchor_coverage,list):
        refinery_anchor = [x for x in anchor_coverage if str(x.get("sector","")).lower()=="refinery"]
    elif isinstance(anchor_coverage,dict):
        refinery_anchor = {k:v for k,v in anchor_coverage.items() if "refin" in str(k).lower()}
    else:
        refinery_anchor = []
    (OUT/"REFINERY-ANCHOR-COVERAGE.json").write_text(json.dumps(sanitize_json(refinery_anchor),ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    concawe_counts = {
        "any_lineage_field":sum(1 for r in refinery_rows if any("concawe" in str(r.get(k) or "").lower() for k in ("coord_source","coord_feed","id_feed","merge_sources","production_source","merge_events"))),
        "id_feed":sum(1 for r in refinery_rows if "concawe" in str(r.get("id_feed") or "").lower()),
        "coord_feed":sum(1 for r in refinery_rows if "concawe" in str(r.get("coord_feed") or "").lower()),
        "coord_source":sum(1 for r in refinery_rows if "concawe" in str(r.get("coord_source") or "").lower()),
        "merge_sources":sum(1 for r in refinery_rows if "concawe" in str(r.get("merge_sources") or "").lower()),
        "production_source":sum(1 for r in refinery_rows if "concawe" in str(r.get("production_source") or "").lower()),
        "merge_events":sum(1 for r in refinery_rows if "concawe" in str(r.get("merge_events") or "").lower())
    }
    aggregate_totals = {}
    for col in numeric_candidates:
        if col in columns:
            total, n = safe_sum(refinery_rows,col)
            aggregate_totals[col] = {"sum_nonnull":total,"nonnull_count":n}
    production_total = aggregate_totals.get("production_t_per_yr",{}).get("sum_nonnull",0)
    heat_total = aggregate_totals.get("heat_demand_mwh_per_yr",{}).get("sum_nonnull",0)
    anchor_row = refinery_anchor[0] if isinstance(refinery_anchor,list) and refinery_anchor else {}
    anchor_mt = anchor_row.get("reported_mt")
    production_mt = production_total/1_000_000 if isinstance(production_total,(int,float)) else None
    if isinstance(anchor_mt,(int,float)) and production_mt is not None and anchor_mt:
        aggregate_totals["production_anchor_reconciliation"] = {
            "plant_master_production_mt":production_mt,
            "reported_national_anchor_mt":anchor_mt,
            "difference_mt":production_mt-anchor_mt,
            "difference_percent":(production_mt-anchor_mt)/anchor_mt*100,
            "interpretation":"scope/reconciliation check only; not independent validation"
        }
    if isinstance(production_total,(int,float)) and production_total>0 and isinstance(heat_total,(int,float)):
        aggregate_totals["derived_heat_intensity_mwh_per_t"] = heat_total/production_total
    (OUT/"REFINERY-AGGREGATE-TOTALS.json").write_text(json.dumps(sanitize_json(aggregate_totals),ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    qa_summary = {
        "archive_version_directory":base.rstrip("/"),
        "manifest_keys":sorted(manifest.keys()),
        "manifest":sanitize_json(manifest),
        "qa_report_top_level_keys":sorted(qa.keys()) if isinstance(qa,dict) else [],
        "qa_status_counts":dict(qa_statuses),
        "checksum_file_entries":len(expected),
        "checksum_checks":len(checks),
        "checksum_failures":sum(1 for x in checks if x["status"]!="PASS"),
        "parquet_files":len(parquet_rows),
        "facilities_rows_actual":len(rows),
        "facilities_columns":columns,
        "unique_facility_ids":len({r.get("facility_id") for r in rows if r.get("facility_id")}),
        "sector_counts":dict(sector_counts),
        "route_counts":dict(route_counts),
        "refinery_sector_or_route_rows":len(refinery_rows),
        "refinery_unique_facility_ids":len({r.get("facility_id") for r in refinery_rows if r.get("facility_id")}),
        "refinery_country_count":len(refinery_by_country),
        "heat_intensity_audit":heat_intensity_audit,
        "heat_intensity_rows_with_production_and_heat":len(all_heat_ratios),
        "heat_intensity_rows_matching_0_6":heat_ratio_match_count,
        "heat_intensity_unique_values_rounded_9dp":heat_ratio_unique,
        "heat_intensity_interpretation":"fixed 0.6 MWh/t recipe/model assumption; not independent plant heat measurement" if all_heat_ratios and heat_ratio_match_count == len(all_heat_ratios) and heat_ratio_unique == 1 else "variable or mixed values; review source lineage",
        "refinery_aggregate_totals":sanitize_json(aggregate_totals),
        "refinery_rows_with_any_concawe_lineage_tag":rights_sensitive,
        "concawe_field_counts":concawe_counts,
        "readme_claimed_installations":readme_rows.group(1) if readme_rows else "",
        "dictionary_claimed_rows":dict_rows.group(1).strip() if dict_rows else "",
        "dictionary_claimed_columns":dict_columns.group(1) if dict_columns else "",
        "actual_facilities_columns_count":len(columns),
        "readme_build_id":readme_build.group(1) if readme_build else "",
        "dictionary_build_id":dict_build.group(1) if dict_build else "",
        "documentation_build_id_mismatch":doc_mismatch,
        "out_of_scope_rows":next((x["rows"] for x in parquet_rows if x["member"].endswith("industry/out_of_scope.parquet")),None),
        "carrier_layer_files":sum(1 for x in parquet_rows if "/carriers/" in x["member"]),
        "status":"PASS_WITH_DOCUMENTATION_AND_RIGHTS_REVIEW" if not any(x["status"]!="PASS" for x in checks) else "FAIL_CHECKSUM"
    }
    (OUT/"validation-summary.json").write_text(json.dumps(qa_summary,ensure_ascii=False,indent=2,allow_nan=False)+"\n",encoding="utf-8")

    qa_report = [
        "# IndustryForge 2023 archive and refinery-context audit",
        "",
        "## Source and version",
        "- Zenodo record 23158813; immutable archive version 2023_20261003-1738; CC BY 4.0 with third-party notices.",
        "- This is annual plant-level energy/production/CO2 context, not exchanger-level process data or historian time series.",
        "",
        "## Integrity",
        f"- Checksum entries verified: {len(checks)}; failures: {qa_summary['checksum_failures']}.",
        f"- Parquet files profiled: {len(parquet_rows)}; facility master rows: {len(rows)}; unique facility IDs: {qa_summary['unique_facility_ids']}.",
        f"- Embedded QA status counts: {dict(qa_statuses)}.",
        "",
        "## Documentation discrepancy",
        f"- README build ID: {qa_summary['readme_build_id']}; data-dictionary build ID: {qa_summary['dictionary_build_id']}.",
        f"- README installation count claim: {qa_summary['readme_claimed_installations']}; dictionary row-count claim: {qa_summary['dictionary_claimed_rows']}; dictionary column-count claim: {qa_summary['dictionary_claimed_columns']}.",
        f"- Actual facility master: {len(rows)} rows, {len(columns)} columns. Build-ID mismatch: {doc_mismatch}; the dictionary refers to an earlier build directory and stale row/column counts, so the Parquet schema is authoritative for this archive.",
        "",
        "## Refinery relevance",
        f"- Facility-master rows classified as refinery by sector or route: {len(refinery_rows)}.",
        f"- Unique refinery facility IDs: {qa_summary['refinery_unique_facility_ids']}; countries represented: {qa_summary['refinery_country_count']}.",
        f"- Refinery rows with any Concawe lineage tag: {rights_sensitive}; direct Concawe id_feed/coord_feed/coord_source counts are {concawe_counts['id_feed']}/{concawe_counts['coord_feed']}/{concawe_counts['coord_source']}. No facility names, IDs or coordinates are exported. Provenance distributions, anchor coverage and aggregate totals are separately recorded.",
        f"- Plant-master production total: {production_mt:.2f} Mt/y versus reported national refinery anchor {anchor_mt:.2f} Mt/y; difference {((production_mt-anchor_mt)/anchor_mt*100):.3f}% (scope/reconciliation check only).",
        f"- Annual refinery heat demand: {heat_total/1e6:.2f} TWh/y; direct electricity: {aggregate_totals.get('electricity_direct_mwh',{}).get('sum_nonnull',0)/1e6:.2f} TWh/y; ETS-verified CO2: {aggregate_totals.get('verified_emissions_t_co2',{}).get('sum_nonnull',0)/1e6:.2f} Mt/y.",
        f"- Derived aggregate heat intensity: {aggregate_totals.get('derived_heat_intensity_mwh_per_t',0):.3f} MWh/t; this is an annual screening ratio, not exchanger duty or measured process intensity.",
        "- The plant master is bottom-up pre-anchoring energy data. Carrier files are a separate anchored layer; do not sum them into the master.",
        "- Useful heat and hydrogen are not fuel carriers to add into totals; accounting_basis must be filtered before summing.",
        "- The aggregate production-to-anchor comparison is a scope/reconciliation check, not independent validation; annual heat intensity is a derived screening ratio, not a unit-operation parameter.",
        "",
        "## Critical heat-intensity lineage finding",
        f"- Refinery rows with both production and heat demand: {len(all_heat_ratios)}; rows matching 0.600 MWh/t within 1e-9: {heat_ratio_match_count}; distinct ratios rounded to 9 decimals: {heat_ratio_unique}.",
        "- If all rows match 0.600 MWh/t, treat heat demand as a fixed model recipe (production × 0.6), not an independently measured plant-level heat-demand observation. It must not be used as empirical refinery heat-intensity variability or independent model validation.",
        "- Country-level details are in REFINERY-HEAT-INTENSITY-AUDIT.csv.",
        "",
        "## Scientific-use boundary",
        "- Suitable for annual refinery energy-demand, production and emissions context, country-level comparison and heat-integration screening.",
        "- Not suitable for reconstructing exchanger duty, stream temperatures, flow rates, fouling resistance, cleaning cycles or transient operation.",
        "- No plant-level identity or coordinates are redistributed in the refinery aggregate summary because the licence notice says Concawe-derived refinery identity fields remain pending permission.",
        "",
        "## Disposition",
        "- Archive checksum and Parquet structure audit is reproducible.",
        "- Use only the exact 2023_20261003-1738 manifest and its Parquet schemas for this version.",
        "- Resolve the stale data-dictionary build reference and confirm Concawe permissions before any plant-level refinery identity use."
    ]
    (OUT/"QA-REPORT.md").write_text("\n".join(qa_report)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in qa_summary.items() if k not in {"manifest","facilities_columns","sector_counts","route_counts"}},ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
