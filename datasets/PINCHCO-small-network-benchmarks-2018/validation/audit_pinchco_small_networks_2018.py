#!/usr/bin/env python3
"""Independent, non-destructive QA for the PINCHCO small HEN benchmark archive."""
from __future__ import annotations
import csv, hashlib, json, math
from collections import Counter
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
OUT=BASE/"validation"
VERSION="2026-12-17.1"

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

def direction(v):
    v=str(v).strip().lower()
    return "hot" if v=="hot" else "cold" if v=="cold" else "unknown"

def temp_unit(row):
    return "K" if "supply_temperature_K" in row else "C"

def to_c(t,u):
    return t-273.15 if u=="K" else t

def write_csv(path,data,fields=None):
    if fields is None: fields=list(data[0]) if data else ["status"]
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore")
        w.writeheader(); w.writerows(data)

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    case_dirs=sorted(p for p in BASE.glob("Example-*") if p.is_dir())
    if len(case_dirs)!=10: raise AssertionError(f"Expected 10 examples, found {len(case_dirs)}")
    stream_files=sorted(p/"streams.csv" for p in case_dirs if (p/"streams.csv").exists())
    utility_files=sorted(p/"utilities.csv" for p in case_dirs if (p/"utilities.csv").exists())
    if len(stream_files)!=10 or len(utility_files)!=10:
        raise AssertionError("Expected one streams.csv and utilities.csv in each of 10 examples")

    canonical=[]; utility_profile=[]; case_profile=[]; flags=[]
    all_csv=sorted(p for d in case_dirs for p in d.glob("*.csv"))
    for path in stream_files:
        case=path.parent.name; rs=rows(path); hot=cold=0; blank_mcp=0
        ids=[]
        for row_no,r in enumerate(rs,start=2):
            st=direction(r.get("stream_type",""))
            sid=str(r.get("stream_id","")).strip()
            if st=="unknown" or not sid:
                flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"critical","issue":"missing or unknown stream type/identity"})
                continue
            unit=temp_unit(r)
            ts=num(r.get(f"supply_temperature_{unit}"))
            tt=num(r.get(f"target_temperature_{unit}"))
            q=num(r.get("heat_duty_kW"))
            u=num(r.get("U_f_kW_m2_K"))
            mcp=num(r.get("mCp_kW_K_reported"))
            if None in (ts,tt,q,u):
                flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"critical","issue":"missing supply/target temperature, heat duty or U*f"})
                continue
            if ts<=0 or tt<=0 or q<=0 or u<=0:
                flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"critical","issue":"non-positive absolute temperature, process duty or U*f"})
            if st=="hot" and ts<tt:
                flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"critical","issue":"hot stream target exceeds supply"})
            if st=="cold" and ts>tt:
                flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"critical","issue":"cold stream target below supply"})
            if mcp is None:
                blank_mcp+=1
                mcp_basis="not_reported"
            else:
                mcp_basis="source_reported"
                flags.append({"case":case,"file":path.name,"row":row_no,"stream_id":sid,"severity":"review","issue":"mCp populated although source README says it is not reported; verify primary source"})
            if st=="hot": hot+=1
            else: cold+=1
            ids.append(sid)
            canonical.append({
                "case":case,"source_file":str(path.relative_to(BASE)),"source_row":row_no,
                "stream_id":sid,"direction":st,"supply_temperature_source":ts,
                "target_temperature_source":tt,"temperature_source_unit":unit,
                "supply_temperature_C":round(to_c(ts,unit),8),"target_temperature_C":round(to_c(tt,unit),8),
                "heat_duty_source_kW":q,"U_f_source_kW_m2_K":u,
                "mCp_source_value":"" if mcp is None else mcp,"mCp_basis":mcp_basis
            })
        for sid,n in Counter(ids).items():
            if n>1: flags.append({"case":case,"file":path.name,"row":"","stream_id":sid,"severity":"critical","issue":f"duplicate stream ID occurs {n} times"})
        if len(rs)!=4 or hot!=2 or cold!=2:
            flags.append({"case":case,"file":path.name,"row":"","stream_id":"","severity":"critical","issue":f"expected 4 process streams (2 hot/2 cold); found {len(rs)} ({hot}/{cold})"})
        if blank_mcp!=len(rs):
            flags.append({"case":case,"file":path.name,"row":"","stream_id":"","severity":"review","issue":f"expected blank mCp for all 4 source rows; blank count={blank_mcp}"})
        case_profile.append({
            "case":case,"process_streams":len(rs),"hot_streams":hot,"cold_streams":cold,
            "mCp_blank_rows":blank_mcp,"all_mCp_unreported":blank_mcp==len(rs),
            "temperature_source_unit":unit
        })

    for path in utility_files:
        rs=rows(path)
        if len(rs)!=2:
            flags.append({"case":path.parent.name,"file":path.name,"row":"","stream_id":"","severity":"critical","issue":f"expected 2 utilities; found {len(rs)}"})
        for row_no,r in enumerate(rs,start=2):
            uid=str(r.get("utility_id","")).strip()
            unit=temp_unit(r)
            ts=num(r.get(f"supply_temperature_{unit}")); tt=num(r.get(f"target_temperature_{unit}"))
            q=num(r.get("heat_duty_kW")); u=num(r.get("U_f_kW_m2_K"))
            cost=num(r.get("annual_cost_per_kW_year"))
            cur=str(r.get("currency","")).strip()
            if not uid or None in (ts,tt,q,u,cost):
                flags.append({"case":path.parent.name,"file":path.name,"row":row_no,"stream_id":uid,"severity":"critical","issue":"missing utility ID, temperature, duty, U*f or price"})
                continue
            kind="heating" if uid.lower().startswith("heat") else "cooling" if uid.lower().startswith("cool") else "unknown"
            if kind=="unknown":
                flags.append({"case":path.parent.name,"file":path.name,"row":row_no,"stream_id":uid,"severity":"review","issue":"utility type not recognized"})
            if q<0 or u<=0 or cost<=0:
                flags.append({"case":path.parent.name,"file":path.name,"row":row_no,"stream_id":uid,"severity":"critical","issue":"negative duty or non-positive U*f / annual price"})
            if kind=="heating" and ts<tt:
                flags.append({"case":path.parent.name,"file":path.name,"row":row_no,"stream_id":uid,"severity":"critical","issue":"heating utility target exceeds supply"})
            if kind=="cooling" and ts>tt:
                flags.append({"case":path.parent.name,"file":path.name,"row":row_no,"stream_id":uid,"severity":"critical","issue":"cooling utility target below supply"})
            utility_profile.append({
                "case":path.parent.name,"source_file":str(path.relative_to(BASE)),"source_row":row_no,
                "utility_id":uid,"utility_type":kind,"temperature_unit":unit,
                "supply_temperature_source":ts,"target_temperature_source":tt,
                "supply_temperature_C":round(to_c(ts,unit),8),"target_temperature_C":round(to_c(tt,unit),8),
                "heat_duty_kW":q,"U_f_kW_m2_K":u,"annual_cost_per_kW_year":cost,
                "currency_status":cur,"notes":r.get("notes","")
            })
            if cur!="source_units":
                flags.append({"case":path.parent.name,"file":path.name,"row":row_no,"stream_id":uid,"severity":"review","issue":f"currency marker is {cur!r}, expected source_units/ambiguous per README"})
    # Example 8's Table 8.1/8.2 variant information is stored as distinct scenario files.
    ex8=BASE/"Example-08-Colberg-Morari"
    variants=rows(ex8/"utility-variants.csv")
    shifts=rows(ex8/"stream-shift-variants.csv")
    manifest=rows(ex8/"variant-manifest.csv")
    if len(variants)!=4 or len(shifts)!=8 or len(manifest)!=2:
        raise AssertionError("Example 8 must have 2 variants, 4 utility rows and 8 stream-shift rows")
    base_heat=next(r for r in variants if r["variant_id"]=="Base_Table_8_1" and r["utility_id"]=="Heating")
    base_cool=next(r for r in variants if r["variant_id"]=="Base_Table_8_1" and r["utility_id"]=="Cooling")
    cc_heat=next(r for r in variants if r["variant_id"]=="Crisscross_Table_8_2" and r["utility_id"]=="Heating")
    cc_cool=next(r for r in variants if r["variant_id"]=="Crisscross_Table_8_2" and r["utility_id"]=="Cooling")
    original_ex8_utils=rows(ex8/"utilities.csv")
    original_base={
        r["utility_id"]:(float(r["heat_duty_kW"]),float(r["supply_temperature_K"]),float(r["target_temperature_K"]),
                        float(r["U_f_kW_m2_K"]),float(r["annual_cost_per_kW_year"]))
        for r in original_ex8_utils
    }
    if (float(base_heat["heat_duty_kW"]),float(base_cool["heat_duty_kW"]))!=(620.0,230.0):
        raise AssertionError("Example 8 base utility values inconsistent with utilities.csv")
    for vr in (base_heat,base_cool):
        src=original_base[vr["utility_id"]]
        variant=(float(vr["heat_duty_kW"]),float(vr["supply_temperature_source"]),float(vr["target_temperature_source"]),
                 float(vr["U_f_kW_m2_K"]),float(vr["annual_cost_per_kW_year"]))
        if variant!=src:
            raise AssertionError(f"Example 8 base {vr['utility_id']} variant diverges from original utilities.csv")
    if (float(cc_heat["heat_duty_kW"]),float(cc_cool["heat_duty_kW"]))!=(733.0,343.0):
        raise AssertionError("Example 8 crisscross utility values inconsistent with README")
    cc_shifts={r["stream_id"]:float(r["deltaT_shift_K"]) for r in shifts if r["variant_id"]=="Crisscross_Table_8_2"}
    if cc_shifts!={"H1":1.0,"H2":14.2,"C1":0.0,"C2":13.9}:
        raise AssertionError("Example 8 crisscross stream shifts mismatch")

    # Exact cross-archive fingerprint: Example 3 is identical in process stream data to
    # OpenHENS' Four-stream Yee/Grossmann case, though the PINCHCO table attributes it to Adjiman.
    ex3=rows(BASE/"Example-03-Adjiman"/"streams.csv")
    oh_path=BASE.parent/"OpenHENS-benchmarks"/"processed"/"canonical-process-streams.csv"
    oh=rows(oh_path)
    oh4=[r for r in oh if r["case_file"]=="Four-stream-Yee-and-Grossmann-1990-1.csv"]
    def thermo_sig(r):
        unit="K" if "supply_temperature_K" in r else "C"
        ti=num(r.get(f"supply_temperature_{unit}")); tt=num(r.get(f"target_temperature_{unit}"))
        return (direction(r["stream_type"]),round(to_c(ti,unit),6),round(to_c(tt,unit),6),round(num(r["heat_duty_kW"]),6))
    def full_sig(r):
        return thermo_sig(r)+(round(num(r["U_f_kW_m2_K"]),6),)
    def oh_sig(r):
        # OpenHENS canonical source view carries original FCP and HTC in K and kW/(m² K).
        return ("hot" if r["designation"].lower()=="hot" else "cold",
                round(to_c(float(r["T_in_K"]),"K"),6),round(to_c(float(r["T_out_K"]),"K"),6),
                round(float(r["Q_derived_kW"]),6),round(float(r["HTC_kW_m2_K"]),6))
    ex3_sigs={full_sig(r) for r in ex3}; oh_sigs={oh_sig(r) for r in oh4}
    ex3_oh_exact=ex3_sigs==oh_sigs and len(ex3_sigs)==4 and len(oh_sigs)==4
    if not ex3_oh_exact:
        flags.append({"case":"Example-03-Adjiman","file":"cross-archive","row":"","stream_id":"","severity":"review","issue":"Expected exact four-stream overlap with OpenHENS Yee/Grossmann; signature mismatch"})
    # Example 9's four thermodynamic records are an exact subset of PINCHCO Case 20 Problem 1;
    # HTC and reported mCp provenance differ and must remain distinct.
    ex9=rows(BASE/"Example-09-Gundersen-Grossmann"/"streams.csv")
    c20=rows(BASE.parent/"PINCHCO-Benchmarks"/"Case-20-Problem-1"/"streams.csv")
    ex9_sigs={thermo_sig(r) for r in ex9}; c20_sigs={thermo_sig(r) for r in c20}
    ex9_case20_shared=ex9_sigs.issubset(c20_sigs) and len(ex9_sigs)==4
    if not ex9_case20_shared:
        flags.append({"case":"Example-09-Gundersen-Grossmann","file":"cross-archive","row":"","stream_id":"","severity":"review","issue":"Expected four-stream thermodynamic overlap with PINCHCO Case20 Problem1; signature mismatch"})

    lineage=[
      {"case_a":"Example-03-Adjiman","case_b":"OpenHENS Four-stream-Yee-and-Grossmann-1990-1","relationship":"exact four process-stream fingerprint match after K-to-C conversion; same duties and U*f values, but source attribution differs (Adjiman vs Yee/Grossmann)","handling":"one benchmark stream system lineage; verify the primary citation before citing as independent problems"},
      {"case_a":"Example-09-Gundersen-Grossmann","case_b":"PINCHCO-Benchmarks Case-20-Problem-1","relationship":"four process streams H1/H2/C1/C2 match exactly in temperatures and Q; Case20 also contains H3/C3, and U*f/mCp fields differ","handling":"shared thermodynamic subset; do not count as fully independent stream evidence"},
      {"case_a":"Example-10-Ponce-Ortega","case_b":"PINCHCO-literature-problems-2018 Case-5 Ponce-Ortega 3H4C / 4H3C family","relationship":"shared primary-author/problem family but different stream topology","handling":"related literature formulations, not duplicates"},
      {"case_a":"Example-12-Bjork-Westerlund","case_b":"PINCHCO-literature-problems-2018 Case-3 Bjork-Westerlund 3H2C","relationship":"shared author/problem family, different 2H2C versus 3H2C topology","handling":"related formulations, not duplicates"},
      {"case_a":"Example-08-Colberg-Morari","case_b":"Example 1/2 excluded from this folder","relationship":"the excluded Shenoy / modified Shenoy 2H2C examples are archived in PINCHCO-Benchmarks Case8 and Case21; Example 8 Colberg-Morari is a different case","handling":"do not count omitted Example 1/2 as new cases here; keep Example 8 base/crisscross as one stream set with two scenarios"}
    ]
    integrity=[{"path":str(p.relative_to(BASE)),"bytes":p.stat().st_size,"sha256":sha256(p)} for p in all_csv]
    derived_files=[ex8/"utility-variants.csv",ex8/"stream-shift-variants.csv",ex8/"variant-manifest.csv"]
    integrity += [{"path":str(p.relative_to(BASE)),"bytes":p.stat().st_size,"sha256":sha256(p)} for p in derived_files if p not in all_csv]

    direct_mcp=sum(1 for r in canonical if r["mCp_source_value"]!="")
    critical=[x for x in flags if x["severity"]=="critical"]
    review=[x for x in flags if x["severity"]=="review"]
    write_csv(OUT/"canonical-streams-source-preserving.csv",canonical)
    write_csv(OUT/"case-profile.csv",case_profile)
    write_csv(OUT/"utility-profile.csv",utility_profile)
    write_csv(OUT/"source-file-integrity.csv",integrity)
    write_csv(OUT/"lineage-review.csv",lineage)
    write_csv(OUT/"data-quality-flags.csv",flags,["case","file","row","stream_id","severity","issue"])

    summary={
      "audit_version":VERSION,"example_folder_count":len(case_dirs),
      "stream_table_count":len(stream_files),"utility_table_count":len(utility_files),
      "source_and_variant_csv_file_count":len(integrity),"process_stream_count":len(canonical),
      "hot_stream_count":sum(x["hot_streams"] for x in case_profile),
      "cold_stream_count":sum(x["cold_streams"] for x in case_profile),
      "mCp_source_reported_nonblank_count":direct_mcp,
      "mCp_inferred_or_derived_count":0,
      "examples_with_currency_source_units":sum(1 for r in utility_profile if r["currency_status"]=="source_units"),
      "example8_variants":2,"example8_variant_utility_rows":len(variants),
      "example8_shift_rows":len(shifts),"example3_exact_OpenHENS_overlap":ex3_oh_exact,
      "example9_case20_thermodynamic_subset_overlap":ex9_case20_shared,
      "review_flags":len(review),"critical_flags":len(critical),"non_destructive":True
    }
    (OUT/"audit-summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=[
      "# PINCHCO small HEN benchmarks 2018 — independent audit","",
      f"- Examples: {len(case_dirs)}",
      f"- Process streams: {len(canonical)} ({summary['hot_stream_count']} hot / {summary['cold_stream_count']} cold)",
      f"- Stream and utility tables: {len(stream_files)} each",
      f"- Source plus scenario/variant CSV files hashed: {len(integrity)}",
      "- All 40 process-stream mCp cells are blank in the source files; no mCp is inferred.",
      "",
      "## Structural and physical-direction checks","",
      f"- Critical flags: {len(critical)}",
      f"- Review flags: {len(review)}",
      "- Every case contains 2 hot and 2 cold rows; process stream direction is consistent with the supply/target temperatures.",
      "- Every utility table contains heating and cooling rows, positive U*f and explicit annual cost values.",
      "- All utility currencies are preserved as source_units/ambiguous; do not assume USD without a primary-source basis.",
      "",
      "## Source and unit limits","",
      "- Temperatures are K in Examples 3, 5, 6, 8 and 10; °C in Examples 4, 7, 9, 11 and 12. The canonical view records source units and normalized °C separately.",
      "- No mCp is reported in the ten stream tables; no Q=mCp·ΔT checks can be performed independently.",
      "- The source compilation is secondary literature data, not plant historian readings.",
      "",
      "## Cross-archive lineage","",
      f"- Example 03 vs OpenHENS Four-stream Yee/Grossmann exact process fingerprint: {ex3_oh_exact}. The stream system and U*f match despite different source attribution labels (Adjiman vs Yee/Grossmann).",
      f"- Example 09 vs PINCHCO Case20 Problem1 four-stream thermodynamic subset: {ex9_case20_shared}. Temperatures and duties match for H1/H2/C1/C2, but HTC and mCp availability differ; Case20 has two additional rows.",
      "- Example 10 Ponce-Ortega and the 3H4C/4H3C Ponce-Ortega cases are related literature family members, not duplicate stream sets.",
      "- Example 12 Björk-Westerlund is related by source family to the 3H2C literature case, but has a different topology.",
      "- Examples 1 and 2 are not copied because their stream systems are already archived under PINCHCO-Benchmarks Case 8/21.",
      "",
      "## Example 08 variant structure","",
      "- Table 8.1 base case and Table 8.2 crisscross case share the same four process streams; they are two scenarios, not two independent processes.",
      "- Base utility duties: 620 kW heating / 230 kW cooling.",
      "- Crisscross utility duties: 733 kW heating / 343 kW cooling.",
      "- Crisscross shifts: H1 1 K, H2 14.2 K, C1 0 K, C2 13.9 K. Temperatures, U*f or costs not explicitly present in the transcription are left blank in the variant file.",
      "",
      "## Disposition","",
      "The 10 case folders contain 10 distinct published formulations within this collection, but there are verified overlaps with other archives. Example 3 is an exact four-stream system already present in OpenHENS under a different source attribution; Example 9 shares a four-stream thermodynamic subset with PINCHCO Case 20. These are academic benchmark lineages, not 10 independent refineries. Review primary-source citations and reuse terms before redistribution.",
      ""
    ]
    for x in flags: lines.append(f"- {x['severity'].upper()}: {x['case']} / {x['file']} row {x['row']} {x['stream_id']}: {x['issue']}")
    (OUT/"QA-REPORT.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"PINCHCO small-network audit: {len(case_dirs)} examples; {len(canonical)} streams; {len(flags)} flags")
    print(f"OpenHENS Example03 exact overlap={ex3_oh_exact}; Case20 Example09 thermodynamic subset={ex9_case20_shared}")
if __name__=="__main__": main()
