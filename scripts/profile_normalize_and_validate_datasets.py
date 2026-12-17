#!/usr/bin/env python3
from __future__ import annotations
import csv, gzip, io, json, math, zipfile, hashlib
from itertools import chain
from pathlib import Path
from collections import Counter
from datetime import datetime
from openpyxl import load_workbook

ROOT=Path(".")
OUT=ROOT/"datasets/processed/quality-and-normalization"
OUT.mkdir(parents=True,exist_ok=True)
SOURCES=[
("fouling_experimental","datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_TS_temperatures_long-term.xlsx"),
("fouling_experimental","datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_TS_pressure drop_short-term.xlsx"),
("heat_pump_experimental","datasets/open-data-2022-plus/raw/14258572/Experimental data.xlsx"),
("heat_exchanger_experimental","datasets/open-data-2022-plus/raw/6405324/Tri-Partite Gas Cooler Dataset.xlsx"),
("refinery_context","datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx"),
("fouling_experimental","datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_TS_pressure drop_long-term.xlsx"),
("fouling_experimental","datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_SS_pressure drop_long-term.xlsx"),
("fouling_experimental","datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_SS_temperatures_long-term.xlsx"),
("fouling_experimental","datasets/open-data-2022-plus/raw/18755474/2024_10_Raw_data_SS_pressure drop_short-term.xlsx"),
("fouling_experimental","datasets/open-data-2022-plus/raw/18755474/2025_11_Raw_data_Sensitivity analysis.xlsx"),
("refinery_context","datasets/open-data-2022-plus/raw/14059681/The plant-level_ process unit-based carbon emission data for global refineries.xlsx"),
("refinery_context","datasets/open-data-2022-plus/raw/14059681/The future economic costs and learning rates of technologies from 2021 to 2070.xlsx"),
("refinery_context","datasets/open-data-2022-plus/raw/14059681/Real-world examples.xlsx"),
("refinery_context","datasets/open-data-2022-plus/raw/14059681/Figure 5.xlsx"),
("refinery_context","datasets/open-data-2022-plus/raw/14059681/Figure 4.xlsx"),
("refinery_context","datasets/open-data-2022-plus/raw/14059681/Figure 3.xlsx"),
("refinery_context","datasets/open-data-2022-plus/raw/14059681/Figure 2.xlsx"),
("refinery_real","datasets/normalized/core-streams-canonical-v1.csv")]
ZIP_SOURCES=[
("process_dynamic_experimental","datasets/open-data-2022-plus/raw/15862451/CoBra20241125.zip"),
("process_dynamic_experimental","datasets/open-data-2022-plus/raw/15862451/CoBra20250217.zip"),
("process_dynamic_experimental","datasets/open-data-2022-plus/raw/15862451/CoBra20250218.zip"),
("refinery_context","datasets/open-data-2022-plus/raw/23158813/industryforge_2023_20261003-1738.zip")]

def write_csv(path,rows):
 rows=list(rows); fields=list(rows[0]) if rows else []
 with path.open("w",newline="",encoding="utf-8-sig") as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore"); w.writeheader(); w.writerows(rows)
def write_csv_gz(path,rows):
 rows=list(rows); fields=list(rows[0]) if rows else []
 with gzip.open(path,"wt",newline="",encoding="utf-8-sig",compresslevel=9) as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore"); w.writeheader(); w.writerows(rows)
def clean(v):
 if v is None:return ""
 if isinstance(v,datetime):return v.isoformat()
 if isinstance(v,float) and not math.isfinite(v):return ""
 return str(v).strip()
def classify(n):
 s=str(n).lower()
 for label,keys in [
 ("temperature",["temp","temperature","tin","tout"]),
 ("pressure",["press","pressure","delta_p"," dp"]),
 ("mass_flow",["mass flow","mass_flow","mdot"]),
 ("volume_flow",["volume flow","volumetric","m3/h","l/min"]),
 ("heat_duty_or_power",["heat","duty","power","capacity"]),
 ("energy",["energy","kwh","mwh"]),
 ("time",["time","date","timestamp","datetime"]),
 ("speed_or_frequency",["speed","rpm","hz","frequency"]),
 ("valve_or_control",["valve","position","opening","control"]),
 ("thermophysical_property",["density","viscos","conduct","enthalpy","cp","heat capacity"])]:
  if any(k in s for k in keys):return label
 return "unclassified"
def unit_hint(n):
 s=str(n).lower()
 for u in ["°c","degc","°f","bar","kpa","mpa","pa","kg/s","kg/h","m3/h","l/min","kw","mw","kwh","rpm","hz","%"]:
  if u in s:return u
 return "not_stated_in_header"
def parse_xlsx(data,label,file_name,inv,cols,obs,qa,sample_limit=None):
 try: wb=load_workbook(io.BytesIO(data),read_only=True,data_only=True)
 except Exception as e:
  qa.append({"dataset_class":label,"file":file_name,"sheet":"","status":"workbook_read_error","details":str(e)}); return
 for ws in wb.worksheets:
  it=ws.iter_rows(values_only=True); preview=[]
  for _ in range(8):
   try:preview.append(next(it))
   except StopIteration:break
  hi=next((i for i,r in enumerate(preview) if any(v is not None and str(v).strip() for v in r)),0)
  hdr=[clean(v) or "column_"+str(i+1) for i,v in enumerate(preview[hi])] if preview else []
  seen=Counter(); headers=[]
  for h in hdr:
   seen[h]+=1; headers.append(h if seen[h]==1 else h+"__"+str(seen[h]))
  data_rows=chain(preview[hi+1:],it); n=0; numeric=0; nonempty=0; missing=0; sampled=0
  for ri,row in enumerate(data_rows,start=hi+2):
   vals=list(row)
   if not any(v is not None and str(v).strip() for v in vals):continue
   n+=1
   for ci,v in enumerate(vals):
    if ci>=len(headers):continue
    if v is None or str(v).strip()=="":missing+=1; continue
    nonempty+=1
    if isinstance(v,(int,float)) and not isinstance(v,bool):numeric+=1
    if sample_limit is None or sampled < sample_limit:
     obs.append({"dataset_class":label,"source_file":file_name,"sheet":ws.title,"source_row":ri,
       "source_column":headers[ci],"variable_class":classify(headers[ci]),"unit_from_header":unit_hint(headers[ci]),
       "raw_value":clean(v),"normalization_status":"raw_value_preserved_unit_unverified"})
     sampled+=1
  inv.append({"dataset_class":label,"source_file":file_name,"sheet":ws.title,"max_row_reported":ws.max_row,
   "max_column_reported":ws.max_column,"header_row_detected":hi+1,"data_rows_nonempty":n,
   "columns_detected":len(headers),"numeric_cells":numeric,"nonempty_cells":nonempty,
   "missing_cells_in_nonempty_rows":missing,"sampled_cells_retained":sampled,"sampling_limit":sample_limit if sample_limit is not None else "all","coverage_complete":(sample_limit is None or sampled==nonempty),"read_status":"read"})
  for h in headers:cols.append({"dataset_class":label,"source_file":file_name,"sheet":ws.title,
   "column_name":h,"variable_class":classify(h),"unit_from_header":unit_hint(h)})
  qa.append({"dataset_class":label,"file":file_name,"sheet":ws.title,"status":"profiled",
   "details":f"{n} nonempty rows; {len(headers)} columns; numeric cells={numeric}; sampled cells retained={sampled}; sampling limit={sample_limit if sample_limit is not None else 'all'}"})
 wb.close()
def parse_csv_bytes(data,label,name,inv,cols,obs,qa,sample_limit=None):
 text=data.decode("utf-8-sig",errors="replace")
 sample=text[:8192]
 try:
  dialect=csv.Sniffer().sniff(sample,delimiters=",;\t|")
 except csv.Error:
  counts={d:sample.count(d) for d in [",",";","\t","|"]}
  delimiter=max(counts,key=counts.get)
  dialect=csv.excel(); dialect.delimiter=delimiter
 rd=csv.DictReader(io.StringIO(text),dialect=dialect); fields=rd.fieldnames or []
 for k in fields:
  cols.append({"dataset_class":label,"source_file":name,"sheet":"CSV","column_name":k,
   "variable_class":classify(k),"unit_from_header":unit_hint(k)})
 n=0; sampled=0; numeric=0; nonempty=0; missing=0
 for i,row in enumerate(rd,start=2):
  if not any(v is not None and str(v).strip() for v in row.values()):continue
  n+=1
  for k in fields:
   v=row.get(k)
   if v is None or str(v).strip()=="":
    missing+=1
    continue
   nonempty+=1
   try:
    float(str(v).strip().replace(",","."))
    numeric+=1
   except (ValueError,TypeError):
    pass
   if sample_limit is None or sampled < sample_limit:
    obs.append({"dataset_class":label,"source_file":name,"sheet":"CSV","source_row":i,
     "source_column":k,"variable_class":classify(k),"unit_from_header":unit_hint(k),
     "raw_value":clean(v),"normalization_status":"raw_value_preserved_unit_unverified"})
    sampled+=1
 inv.append({"dataset_class":label,"source_file":name,"sheet":"CSV","max_row_reported":n+1,
  "max_column_reported":len(fields),"header_row_detected":1,"data_rows_nonempty":n,
  "columns_detected":len(fields),"numeric_cells":numeric,"nonempty_cells":nonempty,
  "missing_cells_in_nonempty_rows":missing,"sampled_cells_retained":sampled,"sampling_limit":sample_limit if sample_limit is not None else "all","coverage_complete":(sample_limit is None or sampled==nonempty),"read_status":"read"})
 qa.append({"dataset_class":label,"file":name,"sheet":"CSV","status":"profiled",
  "details":"{} rows; {} columns; numeric cells={}; nonempty cells={}; missing cells={}; sample cells retained={}".format(n,len(fields),numeric,nonempty,missing,sampled)})

def main():
 inv=[]; cols=[]; obs=[]; qa=[]
 for label,path in SOURCES:
  p=ROOT/path
  if not p.exists():qa.append({"dataset_class":label,"file":path,"sheet":"","status":"missing_source","details":"Path not found"});continue
  if p.suffix.lower()==".xlsx":parse_xlsx(p.read_bytes(),label,path,inv,cols,obs,qa,sample_limit=5000)
  elif p.suffix.lower()==".csv":
   with p.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f))
   for i,row in enumerate(rows,start=2):
    for k,v in row.items():
     if v is not None and str(v).strip():
      obs.append({"dataset_class":label,"source_file":path,"sheet":"CSV","source_row":i,"source_column":k,
       "variable_class":classify(k),"unit_from_header":unit_hint(k),"raw_value":clean(v),
       "normalization_status":"canonical_source_value_preserved"})
   inv.append({"dataset_class":label,"source_file":path,"sheet":"CSV","max_row_reported":len(rows)+1,
    "max_column_reported":len(rows[0]) if rows else 0,"header_row_detected":1,"data_rows_nonempty":len(rows),
    "columns_detected":len(rows[0]) if rows else 0,"numeric_cells":"","nonempty_cells":"",
    "missing_cells_in_nonempty_rows":"","sampled_cells_retained":sum(1 for row in rows for value in row.values() if value is not None and str(value).strip()),"sampling_limit":"all","coverage_complete":True,"read_status":"read"})
   qa.append({"dataset_class":label,"file":path,"sheet":"CSV","status":"profiled","details":f"{len(rows)} rows"})
 for label,zpath in ZIP_SOURCES:
  zp=ROOT/zpath
  if not zp.exists():qa.append({"dataset_class":label,"file":zpath,"sheet":"","status":"missing_source","details":"ZIP not found"});continue
  with zipfile.ZipFile(zp) as zf:
   for name in zf.namelist():
    if name.endswith("/"):continue
    try:
     data=zf.read(name); full=zpath+"::"+name; low=name.lower()
     if low.endswith((".xlsx",".xlsm")):parse_xlsx(data,label,full,inv,cols,obs,qa,sample_limit=200)
     elif low.endswith(".csv"):parse_csv_bytes(data,label,full,inv,cols,obs,qa)
     else:qa.append({"dataset_class":label,"file":full,"sheet":"","status":"non_tabular_member","details":f"{len(data)} bytes; preserved in source ZIP"})
    except Exception as e:qa.append({"dataset_class":"process_dynamic_experimental","file":full,"sheet":"","status":"member_read_error","details":str(e)})
 write_csv(OUT/"source-sheet-inventory.csv",inv);write_csv(OUT/"column-dictionary.csv",cols)
 sampling_audit=[]
 for x in inv:
  lim=x.get("sampling_limit","all")
  try: total_cells=int(x.get("nonempty_cells") or 0)
  except (TypeError,ValueError): total_cells=0
  try: retained=int(x.get("sampled_cells_retained") or 0)
  except (TypeError,ValueError): retained=0
  omitted=max(0,total_cells-retained)
  sampling_audit.append({"dataset_class":x["dataset_class"],"source_file":x["source_file"],"sheet":x["sheet"],
   "nonempty_cells_profiled":total_cells if total_cells else "not_reported","sampling_limit":lim,
   "cells_retained_in_staging":retained if retained else "not_reported",
   "omitted_cells_lower_bound":omitted if total_cells else "not_calculable",
   "coverage_complete":x.get("coverage_complete",False)})
 write_csv(OUT/"sampling-coverage-audit.csv",sampling_audit)
 xlsx_rows=[x for x in inv if str(x.get("source_file","")).lower().endswith((".xlsx",".xlsm"))]
 partial_xlsx=[x for x in xlsx_rows if x.get("coverage_complete") is False]
 omitted_lower_bound=sum(max(0,int(x.get("nonempty_cells") or 0)-int(x.get("sampled_cells_retained") or 0)) for x in partial_xlsx)
 coverage_report=["# Staging sampling coverage report","",
  f"- Workbook sheets profiled: {len(xlsx_rows)}",
  f"- Workbook sheets with bounded/incomplete cell extraction: {len(partial_xlsx)}",
  f"- Omitted nonempty cells lower bound across incomplete sheets: {omitted_lower_bound:,}",
  "- Workbook sampling is deterministic row-major extraction, not random sampling.",
  "- The long-form staging table is a source-cell staging artifact, not a row-level process-observation dataset.",
  "- CSV sources are extracted in full; workbook sheets over their configured cap are incomplete in this staging layer.",
  "- Use dataset-specific normalized exports when available; do not train on this bounded staging table as if it were complete.","",
  "| Dataset class | Source file | Sheet | Profiled nonempty cells | Retained cells | Omitted lower bound |",
  "|---|---|---|---:|---:|---:|"]
 for x in partial_xlsx:
  omitted=max(0,int(x.get("nonempty_cells") or 0)-int(x.get("sampled_cells_retained") or 0))
  coverage_report.append(f"| {x['dataset_class']} | {x['source_file']} | {x['sheet']} | {int(x.get('nonempty_cells') or 0)} | {int(x.get('sampled_cells_retained') or 0)} | {omitted} |")
 (OUT/"STAGING-SAMPLING-COVERAGE-REPORT.md").write_text("\n".join(coverage_report)+"\n",encoding="utf-8")
 shard_size=1000000
 fields=list(obs[0]) if obs else []
 shard_manifest=[]
 for start in range(0,len(obs),shard_size):
  shard=obs[start:start+shard_size]
  shard_path=OUT/("normalized-observations-long-part-%03d.csv.gz"%(start//shard_size+1))
  with gzip.open(shard_path,"wt",newline="",encoding="utf-8-sig",compresslevel=9) as f:
   w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore");w.writeheader();w.writerows(shard)
  digest=hashlib.sha256(shard_path.read_bytes()).hexdigest()
  shard_manifest.append({"file":shard_path.name,"first_observation_index":start+1,
   "last_observation_index":start+len(shard),"data_rows":len(shard),
   "compressed_bytes":shard_path.stat().st_size,"sha256":digest})
 manifest={"format":"gzip-compressed UTF-8 CSV shards","encoding":"utf-8-sig",
  "shard_size_target":shard_size,"total_data_rows":len(obs),
  "record_semantics":"one nonempty source-cell value per long-form row; not a process observation count",
  "sampling_policy":{"xlsx_sources":"first 5,000 nonempty cells per sheet, row-major traversal","xlsx_members_inside_cobra_zip":"first 200 nonempty cells per sheet, row-major traversal","csv_sources":"all nonempty cells","selection_is_random":False,"sampling_is_lossless":False},
  "columns":fields,"shards":shard_manifest,
  "reconstruction":"Concatenate decompressed shard CSVs, keeping the header from the first shard only."}
 (OUT/"normalized-observations-manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 write_csv(OUT/"source-qa-log.csv",qa)
 audit=[]; src=ROOT/"datasets/normalized/core-streams-canonical-v1.csv"
 if src.exists():
  with src.open(encoding="utf-8-sig",newline="") as f:
   for r in csv.DictReader(f):
    phase=(r.get("phase_or_service") or "").lower()
    cp_basis=(r.get("cp_basis") or "").lower()
    excluded=(phase=="phase_change_or_isothermal" or phase=="condensing_multicomponent" or
      cp_basis in {"source_simulation_condensation_representation","derived_from_source_energy_balance"})
    try:
     ts=float(r["supply_temperature_C"]);tt=float(r["target_temperature_C"]);q=float(r["heat_duty_kW"]);cp=float(r["cp_kW_per_K"])
     if excluded:
      calc=None;err=None
      status="not_testable"
      interpretation="Excluded from constant-Cp sensible-heat check by source-specific phase/enthalpy provenance; source values retained."
     else:
      calc=cp*abs(tt-ts);err=abs(calc-q)/max(abs(q),1e-12)*100
      if cp_basis=="source_simulation_segment_cp" and err>1:
       status="review"
       interpretation="Simulation-derived condensing-stream segment; retain as a source-specific review flag, not a measured-data failure."
      else:
       status="pass" if err<=1 else ("review" if err<=5 else "fail")
       interpretation=("Material source-table discrepancy; preserve source values and consult dataset-specific source review." if err>5 else
       "Source-table discrepancy; preserve source values and review precision/basis." if err>1 else
       "Within 1% arithmetic screening tolerance; not independent measurement validation.")
     audit.append({"dataset_id":r["dataset_id"],"site":r["site"],"stream_id":r["stream_id"],
      "source_heat_duty_kW":q,"cp_kW_per_K":cp,"supply_C":ts,"target_C":tt,
      "recomputed_cp_deltaT_kW":round(calc,6) if calc is not None else "","relative_error_percent":round(err,6) if err is not None else "",
      "audit_status":status,"source_file":r["source_file"],"cp_basis":cp_basis,
      "phase_or_service":phase,"interpretation":interpretation})
    except Exception:audit.append({"dataset_id":r.get("dataset_id",""),"site":r.get("site",""),
      "stream_id":r.get("stream_id",""),"audit_status":"not_testable","source_file":r.get("source_file",""),
      "interpretation":"Missing or non-numeric inputs prevent the arithmetic screen."})
 write_csv(OUT/"refinery-stream-energy-balance-audit.csv",audit)
 summary=[]
 for label in sorted(set(x["dataset_class"] for x in inv)):
  ss=[x for x in inv if x["dataset_class"]==label]
  summary.append({"dataset_class":label,"sheets_or_tables":len(ss),
   "nonempty_data_rows":sum(int(x.get("data_rows_nonempty") or 0) for x in ss),
   "columns_across_sheets":sum(int(x.get("columns_detected") or 0) for x in ss)})
 write_csv(OUT/"dataset-summary.csv",summary)
 st=Counter(x["audit_status"] for x in audit)
 report=["# Data profiling, normalization staging and QA report","",
 "Generated from the raw files present in this repository.","",
 "## Scope and limitations","",
 "- The long-form staging table stores one nonempty source-cell value per row with file, sheet, row and column provenance; its row count is not a count of process observations.",
 "- XLSX extraction is bounded: at most 5,000 nonempty cells per sheet for listed workbook sources and 200 cells per sheet for XLSX members inside CoBra ZIP archives; CSV sources are exported in full. Selection is deterministic row-major sampling, not random sampling.",
 "- The source-sheet inventory and sampling-coverage audit report which workbook sheets are incomplete; sampled staging rows must not be used as a complete source transcription.",
 "- Units are recorded only when explicitly stated in column headers; no unit conversion is guessed.",
 "- DLR ZIP tabular members are profiled; non-tabular members remain preserved in the original ZIP and are logged.",
 "- Non-refinery heat-pump, CO2 and DLR data remain separate from refinery operating data.",
 "- The EU28 workbook is industrial waste-heat context, not refinery stream data.",
 "- This is a reproducible staging normalization, not yet a physically harmonized engineering dataset.","",
 "## Source profile","","| Dataset class | Sheets/tables | Nonempty rows | Columns |","|---|---:|---:|---:|"]
 for x in summary:report.append(f"| {x['dataset_class']} | {x['sheets_or_tables']} | {x['nonempty_data_rows']} | {x['columns_across_sheets']} |")
 report += ["","## Existing refinery stream energy-balance audit","",
 f"- Rows audited: {len(audit)}",f"- Pass (≤1%): {st.get('pass',0)}",
 f"- Review (1–5%): {st.get('review',0)}",f"- Fail (>5%): {st.get('fail',0)}",
 f"- Not testable: {st.get('not_testable',0)}","",
 "The source-reported duty is never overwritten. Discrepancies are recorded alongside independently recomputed Cp·ΔT values.","",
 "## Outputs","",
 "- source-sheet-inventory.csv: workbook/sheet/table dimensions, total nonempty cells and retained-cell coverage metadata.",
 "- sampling-coverage-audit.csv and STAGING-SAMPLING-COVERAGE-REPORT.md: explicit sheet-level sampling coverage and omitted-cell lower bounds.",
 "- column-dictionary.csv: original column names, conservative variable classes and header-based unit hints.",
 "- normalized-observations-long-part-*.csv.gz: gzip-compressed, one-million-row shards of source row/column/value records with provenance; concatenate after decompression if needed.",
 "- source-qa-log.csv: parsing errors, missing sources and file notes.",
 "- refinery-stream-energy-balance-audit.csv: independent Cp·ΔT checks.",
 "- dataset-summary.csv: source-class coverage.","",
 "## Remaining engineering work","",
 "Before model fitting, manually verify unit systems, timestamps, sensor corrections, outliers, fluid identity and boundary conditions. Do not combine data across different physical systems without explicit conversion and domain labels."]
 (OUT/"REPORT.md").write_text("\n".join(report)+"\n",encoding="utf-8")
 print(json.dumps({"sheets":len(inv),"columns":len(cols),"long_observations":len(obs),"qa_rows":len(qa),
  "refinery_balance_rows":len(audit),"audit_statuses":dict(st)},ensure_ascii=False))
if __name__=="__main__":main()
