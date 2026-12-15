#!/usr/bin/env python3
"""Non-destructive screening of canonical refinery/HEN stream records.

Flags structural/physical inconsistencies and robust within-case outliers.
Never edits or removes source observations. Outlier flags are review leads,
not proof of bad data. Requires only the Python standard library.
"""
import csv, math, statistics
from pathlib import Path

SRC=Path("datasets/normalized/core-streams-canonical-v1.csv")
OUT=Path("datasets/normalized/data-quality-flags.csv")
NUMERIC=("supply_temperature_C","target_temperature_C","heat_duty_kW",
         "heat_duty_signed_kW","cp_kW_per_K","U_or_UF_kW_m2_K","mass_flow_kg_s")

def number(v):
    try:
        x=float(v)
        return x if math.isfinite(x) else None
    except (TypeError,ValueError):
        return None

def main():
    if not SRC.exists():
        raise SystemExit(f"Missing input: {SRC}")
    with SRC.open(encoding="utf-8-sig",newline="") as f:
        rows=list(csv.DictReader(f))
    # Robust outlier screening is confined to the same dataset and variable.
    groups={}
    for i,r in enumerate(rows):
        for col in NUMERIC:
            x=number(r.get(col,""))
            if x is not None:
                groups.setdefault((r.get("dataset_id",""),col),[]).append((i,x))
    outlier=set()
    for key,vals in groups.items():
        if len(vals)<8: continue
        xs=[v for _,v in vals]
        med=statistics.median(xs)
        mad=statistics.median([abs(x-med) for x in xs])
        if mad>0:
            for i,x in vals:
                rz=0.67448975*(x-med)/mad
                if abs(rz)>3.5: outlier.add((i,key[1],rz))
        else:
            q1,q3=statistics.quantiles(xs,n=4,method="inclusive")[0],statistics.quantiles(xs,n=4,method="inclusive")[2]
            spread=q3-q1
            if spread>0:
                for i,x in vals:
                    if x<q1-3*spread or x>q3+3*spread: outlier.add((i,key[1],None))
    result=[]
    for i,r in enumerate(rows):
        flags=[]
        ts=number(r.get("supply_temperature_C","")); tt=number(r.get("target_temperature_C",""))
        q=number(r.get("heat_duty_kW","")); qs=number(r.get("heat_duty_signed_kW",""))
        cp=number(r.get("cp_kW_per_K","")); role=(r.get("stream_role","") or "").lower()
        if ts is None or tt is None: flags.append("MISSING_TEMPERATURE")
        if q is None: flags.append("MISSING_HEAT_DUTY")
        if cp is not None and cp<=0: flags.append("NONPOSITIVE_CP")
        if q is not None and q<0: flags.append("NEGATIVE_DUTY_MAGNITUDE")
        if qs is not None and "hot" in role and qs>0: flags.append("HOT_STREAM_SIGN_CONFLICT")
        if qs is not None and "cold" in role and qs<0: flags.append("COLD_STREAM_SIGN_CONFLICT")
        if ts is not None and tt is not None:
            if "hot" in role and ts<=tt: flags.append("HOT_STREAM_TEMPERATURE_DIRECTION")
            if "cold" in role and ts>=tt: flags.append("COLD_STREAM_TEMPERATURE_DIRECTION")
        if number(r.get("U_or_UF_kW_m2_K","")) is not None and number(r.get("U_or_UF_kW_m2_K",""))<=0:
            flags.append("NONPOSITIVE_U_OR_UF")
        if number(r.get("mass_flow_kg_s","")) is not None and number(r.get("mass_flow_kg_s",""))<=0:
            flags.append("NONPOSITIVE_MASS_FLOW")
        for oi,col,rz in outlier:
            if oi==i: flags.append("ROBUST_OUTLIER_CANDIDATE:"+col)
        result.append({
            "row_number_in_source":i+2,"dataset_id":r.get("dataset_id",""),
            "site":r.get("site",""),"stream_id":r.get("stream_id",""),
            "source_file":r.get("source_file",""),
            "flag_count":len(flags),"flags":";".join(flags),
            "review_status":"REVIEW_REQUIRED" if flags else "NO_AUTOMATED_FLAG",
            "source_values_modified":"no"
        })
    OUT.parent.mkdir(parents=True,exist_ok=True)
    with OUT.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(result[0]) if result else [])
        w.writeheader();w.writerows(result)
    counts={}
    for x in result:
        for flag in filter(None,x["flags"].split(";")):
            counts[flag]=counts.get(flag,0)+1
    print(f"Rows screened: {len(result)}")
    print(f"Rows requiring review: {sum(x['review_status']=='REVIEW_REQUIRED' for x in result)}")
    for k,v in sorted(counts.items()): print(f"{k}: {v}")
    print(f"Wrote {OUT}")

if __name__=="__main__": main()
