#!/usr/bin/env python3
"""Independent, non-destructive QA for PINCHCO Literature Problems (2018) cases."""
from __future__ import annotations
import csv, hashlib, json, math
from collections import Counter
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
OUT=BASE/"validation"
VERSION="2026-12-17.3"

def rows(path):
    with path.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def num(v):
    if v is None or str(v).strip()=="":
        return None
    x=float(v)
    if not math.isfinite(x): raise ValueError(f"non-finite numeric: {v}")
    return x

def pick(row, keys):
    return next((k for k in keys if k in row),None)

def direction(row):
    x=str(row.get("stream_type","")).strip().lower()
    return "hot" if x=="hot" else "cold" if x=="cold" else "non_process"

def to_c(t,unit):
    return t-273.15 if unit=="K" else t

def write_csv(path, data, fields=None):
    if fields is None:
        fields=list(data[0]) if data else ["status"]
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore")
        w.writeheader(); w.writerows(data)

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    case_dirs=sorted(p for p in BASE.glob("Case-*") if p.is_dir())
    if len(case_dirs)!=7:
        raise AssertionError(f"Expected 7 case folders, found {len(case_dirs)}")
    stream_files=sorted(p/"streams.csv" for p in case_dirs if (p/"streams.csv").exists())
    utility_files=sorted(p/"utilities.csv" for p in case_dirs if (p/"utilities.csv").exists())
    result_files=sorted(p/"case-results.csv" for p in case_dirs if (p/"case-results.csv").exists())
    scenario_files=sorted(p/"heat-pump-scenario.csv" for p in case_dirs if (p/"heat-pump-scenario.csv").exists())
    if len(stream_files)!=7 or len(utility_files)!=7:
        raise AssertionError("Expected one streams.csv and utilities.csv for each case")

    canonical=[]; balance=[]; flags=[]; profiles=[]; utility_rows=[]
    all_case_csv=sorted(p for d in case_dirs for p in d.glob("*.csv"))
    for path in stream_files:
        case=path.parent.name
        source=rows(path); direct=0; derived_count=0; near_iso=0; duty_converted=0
        hot=0; cold=0; checked_direct=[]; derived_errors=[]
        for row_no,r in enumerate(source,start=2):
            st=direction(r)
            if st=="non_process":
                continue
            sid=r.get("stream_id","").strip()
            sf=pick(r,["supply_temperature_C","supply_temperature_K"])
            tf=pick(r,["target_temperature_C","target_temperature_K"])
            if not sid or not sf or not tf:
                flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"critical","issue":"missing stream ID or temperature field"})
                continue
            unit="K" if sf.endswith("_K") else "C"
            try:
                ts=num(r[sf]); tt=num(r[tf])
                q_field=pick(r,["heat_duty_MJ_per_h","heat_duty_kW"])
                if q_field is None and "heat_duty_kW_calculated" in r:
                    q_field="heat_duty_kW_calculated"
                q_source=num(r.get(q_field)) if q_field else None
                if q_field=="heat_duty_MJ_per_h":
                    q_kw=q_source/3.6 if q_source is not None else None
                    duty_converted+=1
                else:
                    q_kw=q_source
            except Exception as e:
                flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"critical","issue":str(e)})
                continue
            if ts is None or tt is None or q_kw is None:
                flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"critical","issue":"missing stream temperature or heat duty"})
                continue
            dt=abs(tt-ts)
            if st=="hot": hot+=1
            else: cold+=1
            if st=="hot" and ts < tt-1e-9:
                flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"critical","issue":"hot target exceeds supply"})
            if st=="cold" and ts > tt+1e-9:
                flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"critical","issue":"cold target below supply"})
            if dt<=0.2: near_iso+=1

            reported_field=pick(r,["mCp_kW_K_reported","mCp_kW_K"])
            derived_field=pick(r,["mCp_kW_K_derived_from_Q_dT"])
            reported=num(r.get(reported_field)) if reported_field else None
            derived_mcp_value=num(r.get(derived_field)) if derived_field else None
            if derived_mcp_value is not None: derived_count+=1
            calculated_q=None; rel=None; derived_rel=None; status="not_checkable_no_source_mCp"
            source_basis="none"
            if reported is not None:
                source_basis="directly_reported"
                if dt<=0.2:
                    status="excluded_near_isothermal"
                else:
                    calculated_q=reported*dt
                    rel=100*(calculated_q-q_kw)/max(abs(q_kw),1e-12)
                    if abs(rel)<=0.1: status="pass_within_0.1_percent"
                    elif abs(rel)<=1.0:
                        status="pass_rounding_review"
                        flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"review","issue":f"reported mCp×|ΔT| differs from Q by {rel:.4f}%"})
                    else:
                        status="fail_energy_balance"
                        flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"critical","issue":f"reported mCp×|ΔT| differs from Q by {rel:.4f}%"})
                    direct+=1
            elif derived_mcp_value is not None:
                source_basis="derived_not_independent"
                if dt<=0.2:
                    status="near_isothermal_no_sensible_mCp_check"
                else:
                    derived_q=derived_mcp_value*dt
                    derived_rel=100*(derived_q-q_kw)/max(abs(q_kw),1e-12)
                    status="derived_value_reproduces_Q" if abs(derived_rel)<=0.1 else "derived_value_inconsistent_with_Q"
                    if status=="derived_value_inconsistent_with_Q":
                        derived_errors.append(abs(derived_rel))
                        flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"review","issue":f"stored derived mCp differs from Q/|ΔT| by {derived_rel:.4f}%"})
            elif dt<=0.2:
                status="excluded_near_isothermal"

            # Keep source/stored mCp distinct from a fresh Q/|ΔT| calculation.
            recomputed_mcp=q_kw/dt if dt>0.2 else None
            # Case 4 preserves source MJ/h and U source units alongside explicitly converted columns.
            q_standard=q_kw
            q_source_unit="MJ_per_h" if q_field=="heat_duty_MJ_per_h" else "kW"
            u_source_field=pick(r,["U_f_MJ_per_h_m2_K","U_f_source_unit"])
            if u_source_field is None and "U_f_kW_m2_K" in r:
                u_source_field="U_f_kW_m2_K"
            u_value=num(r.get(u_source_field)) if u_source_field else None
            u_kW=None
            if u_source_field=="U_f_source_unit" and "U_f_kW_m2_K_calculated" in r:
                u_kW=num(r["U_f_kW_m2_K_calculated"])
            elif u_source_field=="U_f_MJ_per_h_m2_K":
                u_kW=u_value/3.6 if u_value is not None else None
            elif u_source_field=="U_f_kW_m2_K":
                u_kW=u_value
            elif u_source_field=="U_f_source_unit" and "U_f_MJ_per_h_m2_K_calculated" in r:
                u_kW=num(r["U_f_MJ_per_h_m2_K_calculated"])
            # Independently verify published convenience conversions without replacing source values.
            if q_field=="heat_duty_MJ_per_h" and "heat_duty_kW_calculated" in r:
                q_conversion_check=num(r["heat_duty_kW_calculated"])
                q_conversion_error=abs(100*(q_kw-q_conversion_check)/max(abs(q_kw),1e-12))
                if q_conversion_error>0.01:
                    flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"review","issue":f"MJ/h-to-kW conversion column differs from source/3.6 by {q_conversion_error:.5f}%"})
            if u_source_field=="U_f_MJ_per_h_m2_K" and "U_f_kW_m2_K_calculated" in r:
                u_conversion_check=num(r["U_f_kW_m2_K_calculated"])
                expected_u=u_value/3.6 if u_value is not None else None
                u_conversion_error=abs(100*(u_kW-u_conversion_check)/max(abs(expected_u or 0),1e-12))
                if expected_u is not None and u_conversion_error>0.01:
                    flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"review","issue":f"MJ/(h·m²·K)-to-kW/(m²·K) conversion column differs from source/3.6 by {u_conversion_error:.5f}%"})
            canonical.append({
                "case":case,"source_file":str(path.relative_to(BASE)),"source_row":row_no,
                "stream_id":sid,"direction":st,"supply_temperature_source":ts,"target_temperature_source":tt,
                "temperature_source_unit":unit,"supply_temperature_C":round(to_c(ts,unit),8),
                "target_temperature_C":round(to_c(tt,unit),8),"deltaT_source_unit":dt,
                "heat_duty_source_value":q_source,"heat_duty_source_unit":q_source_unit,
                "heat_duty_kW_standardized":q_standard,"mCp_source_field":reported_field or derived_field or "",
                "mCp_source_value":reported if reported is not None else derived_mcp_value if derived_mcp_value is not None else "",
                "mCp_recomputed_from_Q_deltaT_kW_K":"" if recomputed_mcp is None else round(recomputed_mcp,8),
                "stored_derived_mCp_difference_percent":"" if source_basis!="derived_not_independent" or derived_rel is None else round(derived_rel,8),
                "mCp_basis":source_basis,"energy_balance_status":status,
                "calculated_Q_from_reported_mCp_kW":"" if calculated_q is None else round(calculated_q,8),
                "relative_difference_percent":"" if rel is None else round(rel,8),
                "U_source_field":u_source_field or "","U_source_value":"" if u_value is None else u_value,
                "U_kW_m2_K_standardized":"" if u_kW is None else u_kW
            })
            balance.append({
                "case":case,"stream_id":sid,"direction":st,"source_temperature_unit":unit,
                "source_deltaT":dt,"source_Q":q_source,"source_Q_unit":q_source_unit,
                "standardized_Q_kW":q_standard,"mCp_field":reported_field or derived_field or "",
                "mCp_value":reported if reported is not None else derived_mcp_value if derived_mcp_value is not None else "",
                "mCp_recomputed_Q_over_deltaT":"" if recomputed_mcp is None else round(recomputed_mcp,8),
                "stored_derived_mCp_difference_percent":"" if source_basis!="derived_not_independent" or derived_rel is None else round(derived_rel,8),
                "mCp_basis":source_basis,"Q_from_direct_reported_mCp_kW":"" if calculated_q is None else round(calculated_q,8),
                "relative_difference_percent":"" if rel is None else round(rel,8),"status":status
            })
        # Detect repeated/duplicate IDs within each source table.
        ids=[r["stream_id"] for r in canonical if r["case"]==case]
        for sid,n in Counter(ids).items():
            if n>1: flags.append({"case":case,"file":path.name,"row":"","stream_id":sid,"severity":"critical","issue":f"duplicate stream ID occurs {n} times"})
        profiles.append({
            "case":case,"stream_rows":hot+cold,"hot_streams":hot,"cold_streams":cold,
            "direct_reported_mCp_Q_checks":direct,"near_isothermal_rows":near_iso,
            "stored_derived_mCp_rows":derived_count,"MJ_per_h_to_kW_conversions":duty_converted,
            "derived_mCp_inconsistencies":len(derived_errors),
            "max_derived_mCp_discrepancy_percent":round(max(derived_errors),8) if derived_errors else ""
        })

    for path in utility_files:
        for row_no,r in enumerate(rows(path),start=2):
            cost_field=pick(r,["annual_cost_per_kW_year"])
            cost=num(r.get(cost_field)) if cost_field else None
            q_field=pick(r,["heat_duty_MJ_per_h","heat_duty_kW","heat_duty_source_value"])
            q=num(r.get(q_field)) if q_field else None
            q_kw=q/3.6 if q is not None and q_field=="heat_duty_MJ_per_h" else q
            u_field=pick(r,["U_f_MJ_per_h_m2_K","U_f_source_unit","U_f_kW_m2_K"])
            u=num(r.get(u_field)) if u_field else None
            u_unit=str(r.get("U_f_source_unit_text",""))
            u_kw=u/3.6 if u is not None and "MJ/" in u_unit else u
            utility_rows.append({
                "case":path.parent.name,"source_file":str(path.relative_to(BASE)),"source_row":row_no,
                "utility_id":r.get("utility_id",""),"supply_temperature":r.get("supply_temperature_C") or r.get("supply_temperature_K") or "",
                "target_temperature":r.get("target_temperature_C") or r.get("target_temperature_K") or "",
                "heat_duty_source_value":"" if q is None else q,"heat_duty_source_field":q_field or "",
                "heat_duty_kW_standardized":"" if q_kw is None else q_kw,
                "U_source_field":u_field or "","U_source_value":"" if u is None else u,
                "U_kW_m2_K_standardized":"" if u_kw is None else u_kw,"U_source_unit_text":u_unit,
                "annual_cost_source_value":"" if cost is None else cost,
                "currency":r.get("currency",""),"notes":r.get("notes","")
            })
    file_inventory=[{"path":str(p.relative_to(BASE)),"size_bytes":p.stat().st_size,"sha256":sha256(p)} for p in all_case_csv]
    scenario_records=[]
    for path in scenario_files:
        for row_no,r in enumerate(rows(path),start=2):
            scenario_records.append({"case":path.parent.name,"source_file":str(path.relative_to(BASE)),"source_row":row_no,**r})

    direct_checks=[r for r in balance if r["mCp_basis"]=="directly_reported" and r["status"].startswith("pass")]
    failures=[r for r in balance if r["status"]=="fail_energy_balance"]
    derived_inconsistency=[x for x in flags if "stored derived mCp" in x["issue"]]
    critical=[x for x in flags if x["severity"]=="critical"]
    review=[x for x in flags if x["severity"]=="review"]
    write_csv(OUT/"canonical-streams-source-preserving.csv",canonical)
    write_csv(OUT/"stream-balance-audit.csv",balance)
    write_csv(OUT/"case-profile.csv",profiles)
    write_csv(OUT/"utility-profile.csv",utility_rows)
    write_csv(OUT/"source-file-integrity.csv",file_inventory)
    write_csv(OUT/"heat-pump-scenario-profile.csv",scenario_records)
    write_csv(OUT/"data-quality-flags.csv",flags,["case","file","row","stream_id","severity","issue"])

    lineage=[
      {"case_a":"Case-2-Gundersen-Large-3H2C","case_b":"PINCHCO-Benchmarks Case 13 Ahmad mid-size / Case 19 Ahmad small","relationship":"same related 3H2C Ahmad/Jegede family; large-size literature variant with some input differences","handling":"related problem family, not a duplicate or separate plant"},
      {"case_a":"Case-3-Bjork-Westerlund-3H2C","case_b":"none confirmed in current archive","relationship":"Bjork/Westerlund 3H2C global optimization problem","handling":"distinct academic benchmark; not refinery data"},
      {"case_a":"Case-4-Barbaro-Bagajewicz-3H4C","case_b":"none confirmed in current archive","relationship":"Bagajewicz/Rodera/Savelski 3H4C source problem; source duty and U in MJ/h units","handling":"retain raw units and converted columns separately"},
      {"case_a":"Case-5-Ziyatdinov 5.2 3H4C","case_b":"Case-5-Ziyatdinov 5.3 4H3C","relationship":"same source authors/problem collection but distinct stream topologies and heat-pump scenario","handling":"do not merge streams or targets"},
      {"case_a":"Case-5-Ziyatdinov 5.4 4H4C","case_b":"Case-5 Ziyatdinov 5.2/5.3","relationship":"distinct 4H4C problem and distinct EMAT scenarios","handling":"keep separate"},
      {"case_a":"Case-7-Ciric-Floudas-4H3C","case_b":"PINCHCO-Benchmarks Case 7 Ciric-Floudas 6-stream 3H3C","relationship":"same author family but different stream count/topology; not duplicate","handling":"retain separate benchmarks"}
    ]
    write_csv(OUT/"lineage-review.csv",lineage)

    summary={
      "audit_version":VERSION,"case_folder_count":len(case_dirs),"stream_table_count":len(stream_files),
      "utility_table_count":len(utility_files),"case_result_table_count":len(result_files),
      "heat_pump_scenario_files":len(scenario_files),"csv_input_file_count":len(all_case_csv),
      "stream_row_count":len(canonical),"hot_streams":sum(x["hot_streams"] for x in profiles),
      "cold_streams":sum(x["cold_streams"] for x in profiles),
      "direct_reported_mCp_Q_checks":len(direct_checks),"failed_direct_mCp_Q_checks":len(failures),
      "max_direct_mCp_Q_relative_difference_percent":round(max((abs(float(x["relative_difference_percent"])) for x in direct_checks),default=0),8),
      "derived_mCp_rows_screened":sum(x["stored_derived_mCp_rows"] for x in profiles),
      "derived_mCp_inconsistencies":len(derived_inconsistency),
      "near_isothermal_rows":sum(x["near_isothermal_rows"] for x in profiles),
      "source_unit_conversions_MJ_per_h_to_kW":sum(x["MJ_per_h_to_kW_conversions"] for x in profiles),
      "review_flags":len(review),"critical_flags":len(critical),
      "non_destructive":True
    }
    (OUT/"audit-summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=[
      "# PINCHCO Literature Problems 2018 — independent audit","",
      f"- Case folders: {len(case_dirs)}",
      f"- Stream tables: {len(stream_files)}; process streams: {len(canonical)} ({summary['hot_streams']} hot / {summary['cold_streams']} cold)",
      f"- Utility tables: {len(utility_files)}; result tables: {len(result_files)}; heat-pump scenarios: {len(scenario_files)}",
      f"- CSV inputs hashed: {len(all_case_csv)}",
      "",
      "## Independent mCp and unit checks","",
      f"- Direct source-reported mCp × |ΔT| checks: {len(direct_checks)}",
      f"- Failed direct mCp checks: {len(failures)}",
      f"- Maximum direct balance difference: {summary['max_direct_mCp_Q_relative_difference_percent']}%",
      f"- Stored derived mCp values screened (not independent): {summary['derived_mCp_rows_screened']}",
      f"- Derived mCp values inconsistent with Q/|ΔT|: {len(derived_inconsistency)}",
      f"- Near-isothermal rows: {summary['near_isothermal_rows']}",
      f"- Case 4 MJ/h values normalized to kW: {summary['source_unit_conversions_MJ_per_h_to_kW']} stream rows",
      "",
      "## Case-specific findings","",
      "- Case 2 large 3H2C: mCp is derived, not source-reported. Two stored values (H2 and C2) do not reproduce the displayed Q/|ΔT| to 0.1%; they are retained and flagged, not corrected. The 376°C hot utility is above the maximum process-stream supply temperature (343°C); its utility type remains unclear.",
      "- Case 3 Björk-Westerlund: all five directly reported mCp values are independently balance-consistent. Utility duties are not reported in Table 3.1; do not fill blanks from network results.",
      "- Case 4 Barbaro-Bagajewicz: source duty and U*f are MJ/h-based. The explicit conversion factor is 3.6 to kW; stream and utility source values remain separate from standardized kW values. The cooling utility duty is zero as transcribed.",
      "- Case 2 stored derived mCp values remain unchanged; a separate Q/|ΔT| recomputation column is provided for audit and correction review.",
      "",
      "- Case 5.2 and 5.3 Ziyatdinov: several ΔT=0.1 K services are near-isothermal/latent; no sensible mCp should be inferred. Heat-pump case is stored separately and not recomputed without full source assumptions.",
      "- Case 5.4 Ziyatdinov: stored derived mCp reproduces Q/|ΔT|; it is a derived field, not independent source validation. Table 5.5 and 5.6 target scenarios are distinct; do not mix the 10 K and 4 K EMAT data.",
      "- Case 7 Ciric-Floudas 4H3C: mCp is blank in the source; no mCp inference is used. It is not the 3H3C six-stream Case 7 in PINCHCO-Benchmarks.",
      "",
      "## Lineage","",
      "See lineage-review.csv. Cases 5.2/5.3 are related source-family cases with distinct topologies; Case 5.4 is another separate problem. Case 2 is a large member of the Ahmad/Jegede 3H2C family related to the PINCHCO Cases 13 and 19 but is not an exact duplicate.",
      "",
      "## Quality flags","",
      f"- Review flags: {len(review)}",
      f"- Critical flags: {len(critical)}"
    ]
    for x in flags: lines.append(f"- {x['severity'].upper()}: {x['case']} / {x['file']} row {x['row']} {x['stream_id']}: {x['issue']}")
    lines += ["","## Disposition","","This is a secondary literature benchmark compilation, not a collection of plant historian measurements. Preserve source values and units; derived mCp is not independent validation; near-isothermal services require phase-change treatment. Verify original primary publications before sensitive calibration or redistribution. No source CSVs were modified.",""]
    (OUT/"QA-REPORT.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"PINCHCO 2018 audit complete: {len(case_dirs)} cases; {len(canonical)} stream rows; {len(flags)} flags")
    print(f"Direct mCp checks={len(direct_checks)}; failures={len(failures)}; derived mCp discrepancies={len(derived_inconsistency)}")
if __name__=="__main__": main()
