#!/usr/bin/env python3
"""Profile and export the CC BY-NC Zenodo 14258572 heat-pump experiment workbook."""
from __future__ import annotations
import csv, json, statistics, re
from collections import Counter
from datetime import date, datetime, time
from pathlib import Path
from openpyxl import load_workbook

ROOT=Path("datasets/open-data-2022-plus")
RAW=ROOT/"raw/14258572/Experimental data.xlsx"
OUT=ROOT/"validation/14258572"

def clean(v):
    if isinstance(v,(datetime,date,time)): return v.isoformat()
    if isinstance(v,(str,int,float,bool)) or v is None: return v
    return str(v)

def nonempty(v):
    return v is not None and str(v).strip()!=""

def main():
    if not RAW.is_file(): raise SystemExit(f"Missing raw workbook: {RAW}")
    OUT.mkdir(parents=True,exist_ok=True)
    wbv=load_workbook(RAW,read_only=True,data_only=True)
    wbf=load_workbook(RAW,read_only=True,data_only=False)
    profiles=[]
    exported=[]
    matrix_rows=[]
    matrix_headers=None
    for ws in wbv.worksheets:
        rows=list(ws.iter_rows(values_only=True))
        nonempty_rows=[i for i,r in enumerate(rows) if any(nonempty(v) for v in r)]
        header_idx=next((i for i in nonempty_rows[:20] if sum(isinstance(v,str) and nonempty(v) for v in rows[i])>=8),None)
        if header_idx is None:
            header_idx=next((i for i in nonempty_rows if sum(isinstance(v,str) and nonempty(v) for v in rows[i])>=2),None)
        if header_idx is None:
            profiles.append({"sheet":ws.title,"nonempty_rows":len(nonempty_rows),"max_row":ws.max_row,"max_column":ws.max_column,"headers":[]})
            continue
        header=rows[header_idx]
        unit_idx=None
        if header_idx+1<len(rows):
            cand=rows[header_idx+1]
            vals={str(v).strip() for v in cand if nonempty(v)}
            known_units={"°C","K","bar","kPa","Pa","%","W","kW","m3/h","L/min","rpm","kg","g","Hz","m/s","kg/h","kg·h-1","kg·m-3","rev·min-1","mbar"}
            if vals and vals.issubset(known_units):
                unit_idx=header_idx+1
        data_start=unit_idx+1 if unit_idx is not None else header_idx+1
        max_col=max(len(r) for r in rows)
        effective=[j for j in range(max_col) if any(j<len(r) and nonempty(r[j]) for r in rows)]
        last=max(effective) if effective else -1
        headers=[str(header[j]).strip() if j<len(header) and nonempty(header[j]) else f"column_{j+1}" for j in range(last+1)]
        units=[str(rows[unit_idx][j]).strip() if unit_idx is not None and j<len(rows[unit_idx]) and nonempty(rows[unit_idx][j]) else "" for j in range(last+1)]
        data=[r for r in rows[data_start:] if any(nonempty(v) for v in r)]
        col_stats=[]
        for j,h in enumerate(headers):
            vals=[r[j] for r in data if j<len(r) and r[j] is not None]
            nums=[float(v) for v in vals if isinstance(v,(int,float)) and not isinstance(v,bool)]
            markers=dict(Counter(str(v) for v in vals if isinstance(v,str) and not re.fullmatch(r"[-+]?\d*\.?\d+",v.strip())))
            col_stats.append({"column":h,"unit":units[j],"nonempty_count":len(vals),"numeric_count":len(nums),"nonnumeric_markers":markers,"min":min(nums) if nums else None,"max":max(nums) if nums else None,"mean":statistics.fmean(nums) if nums else None})
        wsf=wbf[ws.title]
        formulas=sum(1 for row in wsf.iter_rows() for c in row if isinstance(c.value,str) and c.value.startswith("="))
        keys=[tuple(clean(v) for v in r[:last+1]) for r in data]
        duplicates=len(keys)-len(set(keys))
        # Export each source sheet unchanged in structure; additionally create a transparent charge-filled matrix.
        outpath=OUT/(re.sub(r"[^A-Za-z0-9_-]+","_",ws.title.strip())+".csv")
        charge_idx=next((j for j,h in enumerate(headers) if "charge" in h.lower()),None)
        if matrix_headers is None:
            matrix_headers=headers
        filled_charge=None
        charge_levels=set()
        with outpath.open("w",newline="",encoding="utf-8-sig") as f:
            writer=csv.writer(f)
            writer.writerow(["source_row_1based"]+headers)
            if unit_idx is not None: writer.writerow(["UNITS"]+units)
            for k,r in enumerate(rows[data_start:],start=data_start+1):
                if not any(nonempty(v) for v in r):
                    continue
                raw_charge=r[charge_idx] if charge_idx is not None and charge_idx<len(r) else None
                if isinstance(raw_charge,(int,float)) and not isinstance(raw_charge,bool):
                    filled_charge=float(raw_charge)
                    charge_levels.add(filled_charge)
                    fill_method="source_value"
                elif charge_idx is not None and filled_charge is not None:
                    fill_method="within_sheet_charge_block_forward_fill"
                else:
                    fill_method="not_available"
                values=[clean(r[j]) if j<len(r) else "" for j in range(last+1)]
                writer.writerow([k]+values)
                matrix_rows.append([ws.title,k,clean(raw_charge),filled_charge if filled_charge is not None else "",fill_method]+values)
        exported.append({"sheet":ws.title,"csv":outpath.name,"data_rows":len(data),"units_row":unit_idx+1 if unit_idx is not None else None,"unique_charge_levels":len(charge_levels)})
        profiles.append({
            "sheet":ws.title,"max_row_including_formatting":ws.max_row,"max_column_including_formatting":ws.max_column,
            "nonempty_rows":len(nonempty_rows),"header_row_1based":header_idx+1,
            "units_row_1based":unit_idx+1 if unit_idx is not None else None,
            "data_rows":len(data),"effective_columns":len(effective),"headers":headers,"units":units,
            "duplicate_full_rows":duplicates,"formula_cells":formulas,"columns":col_stats,
            "preview":[[clean(v) for v in r[:min(last+1,20)]] for r in rows[:6]]
        })
    wbv.close();wbf.close()
    total_rows=sum(x.get("data_rows",0) for x in profiles)
    with (OUT/"normalized-test-matrix.csv").open("w",newline="",encoding="utf-8-sig") as f:
        writer=csv.writer(f)
        writer.writerow(["source_sheet","source_row_1based","charge_raw_kg","charge_filled_kg","charge_fill_method"]+(matrix_headers or []))
        writer.writerows(matrix_rows)
    marker_counts={}
    for p in profiles:
        for c in p.get("columns",[]):
            if c.get("nonnumeric_markers"):
                marker_counts.setdefault(c["column"],Counter()).update(c["nonnumeric_markers"])
    missing_markers={k:dict(v) for k,v in marker_counts.items()}
    expected_rows={"B0W35":96,"B0W45":79}
    observed_rows={p["sheet"]:p.get("data_rows",0) for p in profiles}
    observed_charges={x["sheet"]:x.get("unique_charge_levels",0) for x in exported}
    duplicate_rows=sum(p.get("duplicate_full_rows",0) for p in profiles)
    if total_rows!=175 or observed_rows!=expected_rows or observed_charges!={"B0W35":8,"B0W45":8} or duplicate_rows!=0 or missing_markers.get("T06 [°C]",{}).get("-")!=175:
        raise AssertionError(f"Heat-pump workbook QA mismatch: rows={observed_rows}, charge_levels={observed_charges}, duplicates={duplicate_rows}, missing_markers={missing_markers}")
    summary={
        "status":"PASS_WITH_SOURCE_COUNT_REVIEW_FLAG",
        "zenodo_record":"14258572",
        "zenodo_doi":"10.5281/zenodo.14258572",
        "article_doi":"10.1080/23744731.2024.2312798",
        "license":"CC BY-NC 4.0 — non-commercial use only",
        "raw_workbook_bytes":RAW.stat().st_size,
        "sheet_count":len(profiles),
        "data_rows_across_sheets":total_rows,
        "article_reported_test_conditions":175,
        "observed_charge_levels_by_sheet":observed_charges,
        "duplicate_full_rows":duplicate_rows,
        "zenodo_description_experiment_count":75,
        "observed_sheet_rows":observed_rows,
        "nonnumeric_markers_by_column":missing_markers,
        "normalized_matrix_rows":len(matrix_rows),
        "sheets":profiles,
        "exports":exported+[{"sheet":"combined","csv":"normalized-test-matrix.csv","data_rows":len(matrix_rows),"charge_forward_fill":"within each sheet only; raw charge column preserved"}],
        "raw_file_modified":False,
        "boundary":"Experimental brine-to-water heat-pump data, not refinery process or fouling data."
    }
    (OUT/"workbook-profile.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (OUT/"validation-summary.json").write_text(json.dumps({"status":"PASS_WITH_SOURCE_DESCRIPTION_DISCREPANCY","expected_sheet_rows":expected_rows,"observed_sheet_rows":observed_rows,"observed_charge_levels_by_sheet":observed_charges,"total_rows":total_rows,"duplicate_full_rows":duplicate_rows,"missing_markers":missing_markers,"zenodo_description_count":75,"article_test_condition_count":175},indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=[
        "# Zenodo 14258572 — variable-capacity heat-pump workbook profile","",
        "- Zenodo: https://zenodo.org/records/14258572",
        "- Peer-reviewed article: https://doi.org/10.1080/23744731.2024.2312798",
        "- License: CC BY-NC 4.0; non-commercial use only.",
        "- Zenodo describes 75 experiments; the article's experimental procedure reports 175 test conditions. The workbook contains 175 rows (B0W35: 96; B0W45: 79), matching the article's test-condition count; the 75-versus-175 wording remains a source-description discrepancy.",
        f"- Workbook sheets: {len(profiles)}; nonempty data rows across sheets: {total_rows}.",
        "- Raw workbook unchanged; each sheet exported to CSV with source row numbers. A combined matrix also provides an explicitly derived within-sheet forward-fill of grouped refrigerant charge while preserving the original blank charge cells.",
        "",
        "## Sheet inventory",""
    ]
    for p in profiles:
        lines.append(f"### {p['sheet']}")
        lines.append(f"- Data rows: {p.get('data_rows',0)}; effective columns: {p.get('effective_columns',0)}; duplicate full rows: {p.get('duplicate_full_rows',0)}; formula cells: {p.get('formula_cells',0)}.")
        if p.get("headers"):
            lines.append("- Columns: "+", ".join(f"{h} [{u or 'unit not stated'}]" for h,u in zip(p["headers"],p["units"])))
        lines.append("")
    lines += [
        "## Scientific scope","",
        "The associated paper studies a brine-to-water heat pump using R410A, a variable-speed scroll compressor and an electronic expansion valve. Test conditions include B0W35 and B0W45 water-temperature levels, refrigerant charge variation, compressor speed and part-load capacity. The dataset records temperatures, gauge pressures, volumetric flow rates, compressor electric power and atmospheric pressure.",
        "",
        "This is useful for heat-pump thermodynamic and measurement-pipeline testing, not refinery HEN or fouling validation. The non-commercial license must be respected. Sensor positions are in Figure 1 and sensor types/accuracies in Table 2 of the article.",
        ""
    ]
    (OUT/"WORKBOOK-PROFILE.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"Profiled {len(profiles)} sheets and {total_rows} data rows; raw workbook unchanged.")

if __name__=="__main__":
    main()
