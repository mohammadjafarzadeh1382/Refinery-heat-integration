#!/usr/bin/env python3
"""Profile and export the supercritical-CO2 tripartite gas-cooler workbook."""
from __future__ import annotations
import csv,json,statistics,re
from collections import Counter
from pathlib import Path
from openpyxl import load_workbook

ROOT=Path("datasets/open-data-2022-plus")
RAW=ROOT/"raw/6405324/Tri-Partite Gas Cooler Dataset.xlsx"
OUT=ROOT/"validation/6405324"

def clean(v):
    if v is None:return ""
    if isinstance(v,(str,int,float,bool)):return v
    return str(v)

def nonempty(v):
    return v is not None and str(v).strip()!=""

def main():
    if not RAW.is_file():raise SystemExit(f"Missing raw workbook {RAW}")
    OUT.mkdir(parents=True,exist_ok=True)
    wbv=load_workbook(RAW,read_only=True,data_only=True)
    wbf=load_workbook(RAW,read_only=True,data_only=False)
    profiles=[];exports=[];all_rows=[]
    for ws in wbv.worksheets:
        rows=list(ws.iter_rows(values_only=True))
        nonempty_rows=[i for i,r in enumerate(rows) if any(nonempty(v) for v in r)]
        header_idx=next((i for i in nonempty_rows[:20] if sum(isinstance(v,str) and nonempty(v) for v in rows[i])>=5),None)
        if header_idx is None:
            profiles.append({"sheet":ws.title,"data_rows":0,"max_row":ws.max_row,"max_column":ws.max_column,"headers":[]})
            continue
        header=rows[header_idx]
        unit_idx=None
        if header_idx+1<len(rows):
            unit_values=[str(v).strip() for v in rows[header_idx+1] if nonempty(v)]
            known={"℃","°C","K","bar","kPa","MPa","Pa","%","W","kW","kg/s","kg/h","kg·h-1","kg·m-3","m3/h","L/min","rpm","s","min","m/s","m","mm"}
            hits=sum(1 for v in unit_values if v in known)
            if len(unit_values)>=8 and hits>=5 and hits/len(unit_values)>=0.6:unit_idx=header_idx+1
        data_start=unit_idx+1 if unit_idx is not None else header_idx+1
        last=max((j for j,v in enumerate(header) if nonempty(v)),default=-1)
        active=[j for j in range(last+1) if any(j<len(r) and nonempty(r[j]) for r in rows)]
        headers=[]
        seen=Counter()
        for j in range(last+1):
            h=str(header[j]).strip() if j<len(header) and nonempty(header[j]) else f"column_{j+1}"
            seen[h]+=1;headers.append(h if seen[h]==1 else f"{h}_{seen[h]}")
        units=[str(rows[unit_idx][j]).strip() if unit_idx is not None and j<len(rows[unit_idx]) and nonempty(rows[unit_idx][j]) else "" for j in range(last+1)]
        data=[r for r in rows[data_start:] if any(nonempty(v) for v in r[:last+1])]
        footnotes=[]
        for ri,r in enumerate(rows[data_start:],start=data_start+1):
            for j in range(last+1,len(r)):
                if nonempty(r[j]):
                    footnotes.append({"source_row_1based":ri,"column_index_1based":j+1,"text":str(r[j]).strip()})
        stats=[]
        for j,h in enumerate(headers):
            vals=[r[j] for r in data if j<len(r) and r[j] is not None]
            nums=[float(v) for v in vals if isinstance(v,(int,float)) and not isinstance(v,bool)]
            markers=dict(Counter(str(v) for v in vals if isinstance(v,str) and not re.fullmatch(r"[-+]?\d*\.?\d+",v.strip())))
            stats.append({"column":h,"unit":units[j],"nonempty_count":len(vals),"numeric_count":len(nums),"nonnumeric_markers":markers,"min":min(nums) if nums else None,"max":max(nums) if nums else None,"mean":statistics.fmean(nums) if nums else None})
        wsf=wbf[ws.title]
        formulas=sum(1 for row in wsf.iter_rows() for c in row if isinstance(c.value,str) and c.value.startswith("="))
        keys=[tuple(clean(v) for v in r[:last+1]) for r in data]
        duplicates=len(keys)-len(set(keys))
        outpath=OUT/(re.sub(r"[^A-Za-z0-9_-]+","_",ws.title.strip())+".csv")
        with outpath.open("w",newline="",encoding="utf-8-sig") as f:
            writer=csv.writer(f);writer.writerow(["source_row_1based"]+headers)
            if unit_idx is not None:writer.writerow(["UNITS"]+units)
            for k,r in enumerate(rows[data_start:],start=data_start+1):
                if any(nonempty(v) for v in r):
                    writer.writerow([k]+[clean(r[j]) if j<len(r) else "" for j in range(last+1)])
                    all_rows.append({"sheet":ws.title,"source_row_1based":k,"values":[clean(r[j]) if j<len(r) else "" for j in range(last+1)]})
        group_counts={}
        for field in ("HX no.","Mode","pass type"):
            idx=next((j for j,h in enumerate(headers) if h.strip().lower()==field.lower()),None)
            if idx is not None:
                group_counts[field]=dict(Counter(str(r[idx]).strip() for r in data if idx<len(r) and nonempty(r[idx])))
        exports.append({"sheet":ws.title,"csv":outpath.name,"data_rows":len(data)})
        profiles.append({"sheet":ws.title,"max_row":ws.max_row,"max_column":ws.max_column,"nonempty_rows":len(nonempty_rows),"header_row_1based":header_idx+1,"unit_row_1based":unit_idx+1 if unit_idx is not None else None,"data_rows":len(data),"effective_columns":len(active),"headers":headers,"units":units,"duplicate_full_rows":duplicates,"formula_cells":formulas,"columns":stats,"group_counts":group_counts,"footnotes":footnotes,"preview":[[clean(v) for v in r[:min(last+1,20)]] for r in rows[:6]]})
    wbv.close();wbf.close()
    total_rows=sum(x.get("data_rows",0) for x in profiles)
    # Derive pressure and temperature differences from paired inlet/outlet source columns; retain all raw fields.
    normalized=[]
    wb_derived=load_workbook(RAW,read_only=True,data_only=True)
    for p in profiles:
        if not p.get("headers"):continue
        ws=wb_derived[p["sheet"]]
        rows=list(ws.iter_rows(values_only=True))
        hrow=p["header_row_1based"]-1
        header=rows[hrow]
        unit_row=p.get("unit_row_1based")
        start=(unit_row if unit_row is not None else hrow+1)
        headers=[str(v).strip() if nonempty(v) else f"column_{j+1}" for j,v in enumerate(header[:len(p["headers"])])]
        idx={h.lower():j for j,h in enumerate(headers)}
        for ri,r in enumerate(rows[start:],start=start+1):
            if not any(nonempty(v) for v in r[:len(headers)]):continue
            def num(key):
                j=idx.get(key.lower())
                if j is None or j>=len(r):return None
                return float(r[j]) if isinstance(r[j],(int,float)) and not isinstance(r[j],bool) else None
            co2dp=(num("CO2 inlet pressure")-num("CO2 outlet pressure")) if num("CO2 inlet pressure") is not None and num("CO2 outlet pressure") is not None else None
            waterdp=(num("water inlet pressure")-num("water outlet pressure")) if num("water inlet pressure") is not None and num("water outlet pressure") is not None else None
            c2dt=(num("CO2 inlet temperature")-num("CO2 outlet temperature")) if num("CO2 inlet temperature") is not None and num("CO2 outlet temperature") is not None else None
            wdt=(num("water outlet temperature")-num("water inlet temperature")) if num("water outlet temperature") is not None and num("water inlet temperature") is not None else None
            normalized.append({"source_sheet":p["sheet"],"source_row_1based":ri,"No":num("No."),"HX_no":r[idx["hx no."]] if "hx no." in idx else "","Mode":r[idx["mode"]] if "mode" in idx else "","pass_type":r[idx["pass type"]] if "pass type" in idx else "","CO2_pressure_drop_MPa_derived":co2dp,"water_pressure_drop_MPa_derived":waterdp,"CO2_temperature_drop_C_derived":c2dt,"water_temperature_rise_C_derived":wdt})
    wb_derived.close()
    with (OUT/"derived-deltas.csv").open("w",newline="",encoding="utf-8-sig") as f:
        writer=csv.DictWriter(f,fieldnames=list(normalized[0].keys()))
        writer.writeheader();writer.writerows(normalized)
    all_group_counts=profiles[0].get("group_counts",{}) if profiles else {}
    all_footnotes=[x for p in profiles for x in p.get("footnotes",[])]
    if total_rows!=302 or all_group_counts.get("HX no.")!={"HX1":105,"HX3":105,"HX2":92} or all_group_counts.get("Mode")!={"DHW":106,"SH":35,"DHW+SH":161} or all_group_counts.get("pass type")!={"twopass":86,"onepass":216}:
        raise AssertionError(f"Unexpected sCO2 workbook inventory: rows={total_rows}, groups={all_group_counts}")
    summary={"status":"PASS_WITH_MODE_AND_METADATA_FLAGS","zenodo_record":"6405324","article_doi":"10.1016/j.ijheatmasstransfer.2021.121641","raw_file_bytes":RAW.stat().st_size,"sheet_count":len(profiles),"data_rows_across_sheets":total_rows,"duplicate_full_rows":sum(x.get("duplicate_full_rows",0) for x in profiles),"group_counts":all_group_counts,"footnotes":all_footnotes,"derived_delta_rows":len(normalized),"sheets":profiles,"exports":exports+[{"sheet":"derived","csv":"derived-deltas.csv","data_rows":len(normalized)}],"raw_file_modified":False,"boundary":"Steady-state supercritical-CO2 brazed-plate heat-exchanger gas-cooler benchmark; not refinery process data."}
    (OUT/"validation-summary.json").write_text(json.dumps({"status":summary["status"],"data_rows":total_rows,"expected_data_rows":302,"group_counts":all_group_counts,"duplicate_full_rows":summary["duplicate_full_rows"],"footnotes":all_footnotes,"derived_delta_rows":len(normalized)},indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (OUT/"workbook-profile.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=["# Zenodo 6405324 — supercritical CO2 tripartite gas-cooler workbook profile","",
           "- Zenodo: https://zenodo.org/records/6405324",
           "- Associated article: https://doi.org/10.1016/j.ijheatmasstransfer.2021.121641",
           "- Workbook unchanged; each sheet exported with source row numbers.",
           f"- Sheets: {len(profiles)}; data rows: {total_rows}; duplicate full rows: {summary['duplicate_full_rows']}.",""]
    for p in profiles:
        lines.append(f"## {p['sheet']}")
        lines.append(f"- Rows: {p.get('data_rows',0)}; effective columns: {p.get('effective_columns',0)}; duplicate rows: {p.get('duplicate_full_rows',0)}; formulas: {p.get('formula_cells',0)}.")
        if p.get("headers"):lines.append("- Variables: "+", ".join(f"{h} [{u or 'unit embedded/unstated'}]" for h,u in zip(p["headers"],p["units"])))
        lines.append("")
    lines += ["## Scientific boundary","",
      "This dataset is an experimental supercritical-CO2 gas-cooler benchmark for heat-transfer and pressure-drop analysis in brazed-plate heat exchangers. It is not a refinery stream dataset or fouling time series. Use the associated article's test configuration, sensor definitions and uncertainty before deriving heat-transfer coefficients or comparing correlations.",""]
    (OUT/"WORKBOOK-PROFILE.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"Profiled {len(profiles)} sheets and {total_rows} data rows; raw workbook unchanged.")

if __name__=="__main__":main()
