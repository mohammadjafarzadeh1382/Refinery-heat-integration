#!/usr/bin/env python3
"""Compare Figure 4 workbook structure and content between Zenodo v3 and v11."""
import csv, json, statistics
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path("datasets/open-data-2022-plus")
V3 = ROOT / "raw/14059681/Figure 4.xlsx"
V11 = ROOT / "raw/18142145/Figure 4.xlsx"
OUT = ROOT / "validation/18142145/version-diff-figure4"

def norm(v):
    if isinstance(v, (datetime, date)):
        return v.isoformat()
    if isinstance(v, float):
        return round(v, 12)
    return v

def nonempty_rows(ws):
    out=[]
    for idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
        values=[norm(v) for v in row]
        if any(v is not None and v != "" for v in values):
            out.append((idx, values))
    return out

def sig(values):
    return json.dumps(values,ensure_ascii=False,sort_keys=True,default=str,separators=(",",":"))

def write_csv(path, rows, fields):
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def short(v, limit=70):
    s="" if v is None else str(v)
    return s if len(s)<=limit else s[:limit-3]+"..."

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    wb3=load_workbook(V3,read_only=True,data_only=False)
    wb11=load_workbook(V11,read_only=True,data_only=False)
    sheets=sorted(set(wb3.sheetnames)|set(wb11.sheetnames),key=lambda x:(int(x.split()[-1][0]) if x.startswith("Figure 4") and x.split()[-1][0].isdigit() else 99,x))
    summaries=[]
    details=[]
    samples=[]
    figure4a_changes=Counter()
    figure4a_deltas=[]
    distribution_rows=[]
    for name in sheets:
        if name not in wb3.sheetnames or name not in wb11.sheetnames:
            summaries.append({"sheet":name,"present_v3":name in wb3.sheetnames,"present_v11":name in wb11.sheetnames})
            continue
        a=nonempty_rows(wb3[name])
        b=nonempty_rows(wb11[name])
        ca=Counter(sig(x[1]) for x in a)
        cb=Counter(sig(x[1]) for x in b)
        added=sum((cb-ca).values())
        removed=sum((ca-cb).values())
        max_cols=max(wb3[name].max_column or 0,wb11[name].max_column or 0)
        max_rows=max(wb3[name].max_row or 0,wb11[name].max_row or 0)
        changed_cells=0
        added_cells=0
        removed_cells=0
        a_by_row={idx:vals for idx,vals in a}
        b_by_row={idx:vals for idx,vals in b}
        for ri in set(a_by_row)|set(b_by_row):
            va_row=a_by_row.get(ri,[])
            vb_row=b_by_row.get(ri,[])
            for ci in range(max(len(va_row),len(vb_row))):
                va=va_row[ci] if ci<len(va_row) else None
                vb=vb_row[ci] if ci<len(vb_row) else None
                if va != vb:
                    changed_cells += 1
                    va_empty=va is None or va==""
                    vb_empty=vb is None or vb==""
                    if va_empty and not vb_empty: added_cells += 1
                    elif not va_empty and vb_empty: removed_cells += 1
        formulas3=sum(1 for _,vals in a for v in vals if isinstance(v,str) and v.startswith("="))
        formulas11=sum(1 for _,vals in b for v in vals if isinstance(v,str) and v.startswith("="))
        summaries.append({
            "sheet":name,
            "v3_nonempty_rows":len(a),"v11_nonempty_rows":len(b),
            "v3_nonempty_cells":sum(sum(v is not None and v!="" for v in vals) for _,vals in a),
            "v11_nonempty_cells":sum(sum(v is not None and v!="" for v in vals) for _,vals in b),
            "v3_max_row":wb3[name].max_row,"v11_max_row":wb11[name].max_row,
            "v3_max_column":wb3[name].max_column,"v11_max_column":wb11[name].max_column,
            "v3_unique_nonempty_rows":len(ca),"v11_unique_nonempty_rows":len(cb),
            "rows_added_by_signature":added,"rows_removed_by_signature":removed,
            "coordinate_changed_cells":changed_cells,"cells_added_at_same_coordinate":added_cells,
            "cells_removed_at_same_coordinate":removed_cells,
            "v3_formula_cells":formulas3,"v11_formula_cells":formulas11
        })
        if name=="Figure 4a":
            header=a[0][1] if a else []
            def keyed(rows):
                out={}
                for _,vals in rows[1:]:
                    if vals and vals[0] is not None:
                        out[str(vals[0])]=vals
                return out
            ka,kb=keyed(a),keyed(b)
            for rid in sorted(set(ka)&set(kb)):
                va,vb=ka[rid],kb[rid]
                for i in range(max(len(va),len(vb))):
                    x=va[i] if i<len(va) else None
                    y=vb[i] if i<len(vb) else None
                    if x!=y:
                        field=str(header[i]) if i<len(header) else f"column_{i+1}"
                        figure4a_changes[field]+=1
                        if field=="Cumulative CO2 emissions (Mt)" and isinstance(x,(int,float)) and isinstance(y,(int,float)):
                            figure4a_deltas.append({"v3":float(x),"v11":float(y),"delta":float(y)-float(x),
                                                    "absolute_delta":abs(float(y)-float(x)),
                                                    "relative_delta_percent":((float(y)-float(x))/float(x)*100) if x else None})
            details.append({"sheet":"Figure 4a","comparison":"refinery_id_keyed","v3_ids":len(ka),"v11_ids":len(kb),
                            "shared_ids":len(set(ka)&set(kb)),"v3_only_ids":len(set(ka)-set(kb)),"v11_only_ids":len(set(kb)-set(ka))})
        if name in {"Figure 4d","Figure 4g","Figure 4j","Figure 4m"}:
            for col_index in range(3):
                values_by_version={}
                for version,data in [("v3",a),("v11",b)]:
                    vals=[float(row[col_index]) for _,row in data[2:] if len(row)>col_index and isinstance(row[col_index],(int,float))]
                    values_by_version[version]=vals
                    if vals:
                        ordered=sorted(vals)
                        def quantile(q):
                            pos=(len(ordered)-1)*q
                            lo=int(pos);hi=min(lo+1,len(ordered)-1);frac=pos-lo
                            return ordered[lo]*(1-frac)+ordered[hi]*frac
                        distribution_rows.append({"sheet":name,"version":version,"column_index":col_index+1,
                            "header":str(data[1][1][col_index]) if len(data)>1 and len(data[1][1])>col_index else "",
                            "n":len(vals),"unique_values":len(set(vals)),"min":min(vals),"p05":quantile(0.05),
                            "median":statistics.median(vals),"mean":statistics.mean(vals),"p95":quantile(0.95),
                            "max":max(vals),"stdev":statistics.stdev(vals) if len(vals)>1 else 0})
                v3set=set(values_by_version["v3"]);v11set=set(values_by_version["v11"])
                details.append({"sheet":name,"comparison":"column_value_overlap","column_index":col_index+1,
                    "v3_unique_values":len(v3set),"v11_unique_values":len(v11set),
                    "shared_unique_values":len(v3set&v11set),"v3_only_unique_values":len(v3set-v11set),
                    "v11_only_unique_values":len(v11set-v3set)})
            for version, data in [("v3",a),("v11",b)]:
                samples.append(f"## {name} — {version}\n")
                samples.append(f"Non-empty rows: {len(data)}; first source row: {data[0][0] if data else 'n/a'}; last source row: {data[-1][0] if data else 'n/a'}.\n")
                for source_row, vals in data[:12]:
                    samples.append(f"- row {source_row}: " + " | ".join(short(v) for v in vals[:8]))
                if len(data)>12:
                    samples.append("- ...")
                    for source_row, vals in data[-5:]:
                        samples.append(f"- row {source_row}: " + " | ".join(short(v) for v in vals[:8]))
                samples.append("")
    write_csv(OUT/"FIGURE4-VERSION-SHEET-SUMMARY.csv",summaries,list(summaries[0]))
    write_csv(OUT/"FIGURE4A-CHANGED-FIELDS.csv",[{"field":k,"changed_refinery_cells":v} for k,v in sorted(figure4a_changes.items())],["field","changed_refinery_cells"])
    write_csv(OUT/"FIGURE4-VERSION-DETAILS.csv",details,["sheet","comparison","v3_ids","v11_ids","shared_ids","v3_only_ids","v11_only_ids","column_index","v3_unique_values","v11_unique_values","shared_unique_values","v3_only_unique_values","v11_only_unique_values"])
    write_csv(OUT/"FIGURE4-COST-VARIATION-DISTRIBUTION.csv",distribution_rows,["sheet","version","column_index","header","n","unique_values","min","p05","median","mean","p95","max","stdev"])
    if figure4a_deltas:
        absd=[x["absolute_delta"] for x in figure4a_deltas]
        reld=[x["relative_delta_percent"] for x in figure4a_deltas if x["relative_delta_percent"] is not None]
        change_summary={"changed_refinery_values":len(figure4a_deltas),"absolute_delta_min":min(absd),
            "absolute_delta_median":statistics.median(absd),"absolute_delta_mean":statistics.mean(absd),
            "absolute_delta_max":max(absd),"relative_delta_percent_median":statistics.median(reld),
            "relative_delta_percent_min":min(reld),"relative_delta_percent_max":max(reld)}
    else:
        change_summary={"changed_refinery_values":0}
    (OUT/"FIGURE4A-CUMULATIVE-CO2-CHANGE-SUMMARY.json").write_text(json.dumps(change_summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (OUT/"FIGURE4-SHEET-SAMPLES.md").write_text("\n".join(samples)+"\n",encoding="utf-8")
    target={x["sheet"]:x for x in summaries}
    summary={
        "v3_file":str(V3),"v11_file":str(V11),
        "sheet_count_v3":len(wb3.sheetnames),"sheet_count_v11":len(wb11.sheetnames),
        "figure4d_v3_nonempty_rows":target.get("Figure 4d",{}).get("v3_nonempty_rows"),
        "figure4d_v11_nonempty_rows":target.get("Figure 4d",{}).get("v11_nonempty_rows"),
        "figure4g_v3_nonempty_rows":target.get("Figure 4g",{}).get("v3_nonempty_rows"),
        "figure4g_v11_nonempty_rows":target.get("Figure 4g",{}).get("v11_nonempty_rows"),
        "figure4j_v3_nonempty_rows":target.get("Figure 4j",{}).get("v3_nonempty_rows"),
        "figure4j_v11_nonempty_rows":target.get("Figure 4j",{}).get("v11_nonempty_rows"),
        "figure4m_v3_nonempty_rows":target.get("Figure 4m",{}).get("v3_nonempty_rows"),
        "figure4m_v11_nonempty_rows":target.get("Figure 4m",{}).get("v11_nonempty_rows"),
        "figure4a_changed_fields":dict(figure4a_changes),
        "sheet_summary":summaries
    }
    (OUT/"validation-summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    report=[
        "# Figure 4 v3/v11 workbook version-difference audit",
        "",
        "This audit compares the preserved Zenodo v3 workbook (14059681) with v11 (18142145). Source files are unchanged.",
        "",
        "## Large-sheet changes",
    ]
    for name in ["Figure 4d","Figure 4g","Figure 4j","Figure 4m"]:
        x=target[name]
        report.append(f"- {name}: v3 {x['v3_nonempty_rows']} nonempty rows; v11 {x['v11_nonempty_rows']} nonempty rows; coordinate changes {x['coordinate_changed_cells']}; signature rows added {x['rows_added_by_signature']}; removed {x['rows_removed_by_signature']}.")
    report += [
        "",
        "## Figure 4a refinery-ID comparison",
        f"- Matched refinery IDs: {details[0]['shared_ids'] if details else 0}; v3-only IDs: {details[0]['v3_only_ids'] if details else 0}; v11-only IDs: {details[0]['v11_only_ids'] if details else 0}.",
        "- Changed field counts are in FIGURE4A-CHANGED-FIELDS.csv; absolute/relative cumulative-CO2 deltas are in FIGURE4A-CUMULATIVE-CO2-CHANGE-SUMMARY.json.",
        "- Numeric distribution comparisons for the four 14,055-to-356-row sheets are in FIGURE4-COST-VARIATION-DISTRIBUTION.csv; value overlap is in FIGURE4-VERSION-DETAILS.csv.",
        "",
        "## Interpretation boundary",
        "- A row-count collapse is not automatically a deletion or correction. Compare sheet headers, units, row signatures and source figure meaning before treating v3 and v11 as interchangeable.",
        "- Preserve both versions. Do not overwrite v3 values with v11 or concatenate the two versions.",
        "- The four large sheets must be reconciled against the paper's figures/supplementary methods before selecting a version for scenario analysis.",
        "",
        "## Reproducibility",
        "- Detailed per-sheet dimensions and cell changes: FIGURE4-VERSION-SHEET-SUMMARY.csv.",
        "- First/last row samples for the four large sheets: FIGURE4-SHEET-SAMPLES.md.",
        "- The comparison is deterministic and uses workbook cell values without recalculating formulas."
    ]
    (OUT/"QA-REPORT.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    wb3.close();wb11.close()
    print(json.dumps({k:v for k,v in summary.items() if k!="sheet_summary"},ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
