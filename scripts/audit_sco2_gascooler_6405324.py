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
            tokens={str(v).strip() for v in rows[header_idx+1] if nonempty(v)}
            known={"°C","K","bar","kPa","Pa","%","W","kW","kg/s","kg/h","kg·h-1","kg·m-3","m3/h","L/min","rpm","s","min","m/s","m","mm","-"}
            if tokens and tokens.issubset(known):unit_idx=header_idx+1
        data_start=unit_idx+1 if unit_idx is not None else header_idx+1
        max_col=max(len(r) for r in rows)
        active=[j for j in range(max_col) if any(j<len(r) and nonempty(r[j]) for r in rows)]
        last=max(active) if active else -1
        headers=[]
        seen=Counter()
        for j in range(last+1):
            h=str(header[j]).strip() if j<len(header) and nonempty(header[j]) else f"column_{j+1}"
            seen[h]+=1;headers.append(h if seen[h]==1 else f"{h}_{seen[h]}")
        units=[str(rows[unit_idx][j]).strip() if unit_idx is not None and j<len(rows[unit_idx]) and nonempty(rows[unit_idx][j]) else "" for j in range(last+1)]
        data=[r for r in rows[data_start:] if any(nonempty(v) for v in r)]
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
        exports.append({"sheet":ws.title,"csv":outpath.name,"data_rows":len(data)})
        profiles.append({"sheet":ws.title,"max_row":ws.max_row,"max_column":ws.max_column,"nonempty_rows":len(nonempty_rows),"header_row_1based":header_idx+1,"unit_row_1based":unit_idx+1 if unit_idx is not None else None,"data_rows":len(data),"effective_columns":len(active),"headers":headers,"units":units,"duplicate_full_rows":duplicates,"formula_cells":formulas,"columns":stats,"preview":[[clean(v) for v in r[:min(last+1,20)]] for r in rows[:6]]})
    wbv.close();wbf.close()
    total_rows=sum(x.get("data_rows",0) for x in profiles)
    summary={"status":"PROFILED","zenodo_record":"6405324","article_doi":"10.1016/j.ijheatmasstransfer.2021.121641","raw_file_bytes":RAW.stat().st_size,"sheet_count":len(profiles),"data_rows_across_sheets":total_rows,"duplicate_full_rows":sum(x.get("duplicate_full_rows",0) for x in profiles),"sheets":profiles,"exports":exports,"raw_file_modified":False,"boundary":"Steady-state supercritical-CO2 brazed-plate heat-exchanger gas-cooler benchmark; not refinery process data."}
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
