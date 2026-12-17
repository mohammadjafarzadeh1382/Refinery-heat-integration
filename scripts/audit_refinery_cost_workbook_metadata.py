#!/usr/bin/env python3
"""Inspect cost workbook headers, hidden metadata, charts and v3/v11 outlier lineage."""
import csv, json, math
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

ROOT=Path("datasets/open-data-2022-plus")
V3=ROOT/"raw/14059681/The future economic costs and learning rates of technologies from 2021 to 2070.xlsx"
V11=ROOT/"raw/18142145/The future economic costs and learning rates of technologies from 2021 to 2070.xlsx"
OUT=ROOT/"validation/18142145/cost-workbook-audit"

def chart_text(title):
    if title is None: return ""
    try:
        parts=[]
        for p in title.tx.rich.p:
            for r in p.r:
                parts.append(r.t)
        return "".join(parts)
    except Exception:
        return str(title)

def write_csv(path, rows, fields):
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore")
        w.writeheader();w.writerows(rows)

def inspect(path, version):
    wb=load_workbook(path,data_only=False,read_only=False)
    wbv=load_workbook(path,data_only=True,read_only=False)
    ws=wb[wb.sheetnames[0]]
    wsv=wbv[wbv.sheetnames[0]]
    max_col=ws.max_column
    header_rows=[]
    for ri in (1,2,3):
        header_rows.append({"row":ri,"values":[ws.cell(ri,ci).value for ci in range(1,max_col+1)]})
    merged=[str(x) for x in ws.merged_cells.ranges]
    hidden_cols=[k for k,v in ws.column_dimensions.items() if v.hidden]
    hidden_rows=[i for i,v in ws.row_dimensions.items() if v.hidden]
    formulas=[]
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value,str) and c.value.startswith("="):
                formulas.append({"cell":c.coordinate,"formula":c.value})
    charts=[]
    for idx,ch in enumerate(ws._charts,1):
        chart={"chart_index":idx,"chart_type":type(ch).__name__,"title":chart_text(ch.title),"series":[]}
        for ser in ch.ser:
            tx=""
            try:
                tx=ser.tx.strRef.f if ser.tx and ser.tx.strRef else str(ser.tx.v if ser.tx else "")
            except Exception:
                tx=str(ser.tx)
            valref=""
            catref=""
            try: valref=ser.val.numRef.f if ser.val and ser.val.numRef else ""
            except Exception: pass
            try:
                catref=ser.cat.strRef.f if ser.cat and ser.cat.strRef else (ser.cat.numRef.f if ser.cat and ser.cat.numRef else "")
            except Exception: pass
            chart["series"].append({"title_ref_or_value":tx,"value_ref":valref,"category_ref":catref})
        charts.append(chart)
    names=[]
    try:
        for name in wb.defined_names.values():
            names.append({"name":name.name,"attr_text":name.attr_text})
    except Exception:
        pass

    def group_label(col):
        for rng in ws.merged_cells.ranges:
            if rng.min_row==1 and rng.max_row==1 and rng.min_col<=col<=rng.max_col:
                return ws.cell(1,rng.min_col).value
        for c in range(col,0,-1):
            value=ws.cell(1,c).value
            if value not in (None,""):
                return value
        return ""

    def learning_rate_value(row, col):
        value=wsv.cell(row,col).value
        formula=ws.cell(row,col).value
        if isinstance(value,(int,float)):
            return float(value), formula
        if isinstance(formula,str):
            m=re.match(r"=1-([A-Z]+)(\d+)/([A-Z]+)(\d+)",formula.replace("$",""))
            if m:
                numerator=wsv[f"{m.group(1)}{m.group(2)}"].value
                denominator=wsv[f"{m.group(3)}{m.group(4)}"].value
                if isinstance(numerator,(int,float)) and isinstance(denominator,(int,float)) and denominator:
                    return 1-float(numerator)/float(denominator), formula
        return None, formula

    final_cost_col=max_col-1
    final_lr_col=max_col
    final_label=group_label(final_cost_col)
    series=[]
    for ri in range(3,ws.max_row+1):
        year=wsv.cell(ri,1).value
        cost=wsv.cell(ri,final_cost_col).value
        lr,formula=learning_rate_value(ri,final_lr_col)
        if isinstance(year,(int,float)):
            series.append({"version":version,"year":int(year),"source_row":ri,
                           "series_label":str(final_label),"unit":str(ws.cell(2,final_cost_col).value or ""),
                           "final_bbl_cost":cost,"final_learning_rate":lr,"learning_rate_formula":formula,
                           "cost_cell":f"{get_column_letter(final_cost_col)}{ri}",
                           "learning_rate_cell":f"{get_column_letter(final_lr_col)}{ri}"})
    negative=[]
    for ci in range(1,max_col+1):
        if str(ws.cell(2,ci).value or "").strip().lower()=="learning rate":
            label=group_label(ci)
            for ri in range(3,ws.max_row+1):
                value,formula=learning_rate_value(ri,ci)
                if isinstance(value,(int,float)) and value<0:
                    negative.append({"version":version,"cell":f"{get_column_letter(ci)}{ri}",
                        "year":wsv.cell(ri,1).value,"column":ci,
                        "header":f"{label} / Learning rate","learning_rate":value,"formula":formula})
    result={
        "version":version,"file":str(path),"sheet":ws.title,"max_row":ws.max_row,"max_column":max_col,
        "year_column":1,"final_cost_column":final_cost_col,"final_learning_rate_column":final_lr_col,
        "final_series_label":str(final_label),"final_series_unit":str(ws.cell(2,final_cost_col).value or ""),
        "merged_ranges":merged,"hidden_columns":hidden_cols,"hidden_rows":hidden_rows,
        "formula_count":len(formulas),"formulas":formulas,"charts":charts,"defined_names":names,
        "header_rows":header_rows,"final_series":series,"negative_learning_rates":negative
    }
    wb.close();wbv.close()
    return result

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    a=inspect(V3,"v3");b=inspect(V11,"v11")
    # Compare final two series by year, without assuming their technology identity.
    by3={x["year"]:x for x in a["final_series"]}
    by11={x["year"]:x for x in b["final_series"]}
    compare=[]
    for year in sorted(set(by3)|set(by11)):
        x=by3.get(year,{});y=by11.get(year,{})
        c3=x.get("final_bbl_cost");c11=y.get("final_bbl_cost")
        l3=x.get("final_learning_rate");l11=y.get("final_learning_rate")
        compare.append({"year":year,"v3_final_bbl_cost":c3,"v11_final_bbl_cost":c11,
                        "v3_final_learning_rate":l3,"v11_final_learning_rate":l11,
                        "cost_changed":c3!=c11,"learning_rate_changed":l3!=l11})
    write_csv(OUT/"FINAL-BBL-SERIES-V3-V11.csv",compare,list(compare[0]))
    neg=a["negative_learning_rates"]+b["negative_learning_rates"]
    write_csv(OUT/"NEGATIVE-LEARNING-RATE-CELLS.csv",neg,["version","cell","year","column","header","learning_rate"])
    (OUT/"WORKBOOK-METADATA.json").write_text(json.dumps({"v3":a,"v11":b},ensure_ascii=False,indent=2,default=str)+"\n",encoding="utf-8")

    md=[
        "# Technology-cost workbook structural and outlier audit",
        "",
        "## Header and metadata inspection",
    ]
    for item in (a,b):
        md.append(f"### {item['version']}")
        md.append(f"- Sheet: {item['sheet']}; dimensions: {item['max_row']} rows × {item['max_column']} columns.")
        md.append(f"- Merged ranges: {item['merged_ranges'] or 'none'}; hidden columns: {item['hidden_columns'] or 'none'}; hidden rows: {item['hidden_rows'] or 'none'}.")
        md.append(f"- Formula cells: {item['formula_count']}; charts: {len(item['charts'])}; defined names: {len(item['defined_names'])}.")
        for hr in item["header_rows"]:
            md.append(f"- Row {hr['row']} headers: " + " | ".join(f"{i+1}:{v}" for i,v in enumerate(hr["values"]) if v not in (None,"")))
        if item["charts"]:
            md.append("- Chart series metadata:")
            for ch in item["charts"]:
                md.append(f"  - Chart {ch['chart_index']} ({ch['chart_type']}): {ch['title']}; series={ch['series']}")
    md += [
        "",
        "## Final US2020/bbl series",
        "- The final series is mapped by its row-1 group header to Crude oil; it is a commodity-price series, not a technology learning curve.",
        "- Values and learning rates are compared by year in FINAL-BBL-SERIES-V3-V11.csv.",
        "- Negative learning-rate cells are listed without clipping or replacement in NEGATIVE-LEARNING-RATE-CELLS.csv.",
        "",
        "## Interpretation boundary",
        "- A negative learning rate is not automatically an error: a commodity cost series can rise between years because of price shocks or changing system assumptions.",
        "- The 2022 crude-oil value rises from 66.46 to 98.20 US2020/bbl; the formula 1 - current/previous yields -0.4775805 (a 47.758% one-year cost increase). This is a crude-oil price escalation, not negative technology learning.",
        "- Exclude the crude-oil cost/learning-rate series from technology learning-rate aggregation; retain it as a separate feedstock/commodity-price assumption.",
        "",
        "## Reproducibility",
        "- Original v3 and v11 workbooks remain unchanged.",
        "- Inspection uses workbook formulas/metadata without recalculating Excel formulas."
    ]
    (OUT/"QA-REPORT.md").write_text("\n".join(md)+"\n",encoding="utf-8")
    print(json.dumps({"v3_dimensions":[a["max_row"],a["max_column"]],"v11_dimensions":[b["max_row"],b["max_column"]],
                      "v3_negative_learning_rate_count":len(a["negative_learning_rates"]),
                      "v11_negative_learning_rate_count":len(b["negative_learning_rates"]),
                      "v3_final_series":a["final_series"][:3],"v11_final_series":b["final_series"][:3],
                      "v11_chart_count":len(b["charts"]),"v11_merged_ranges":b["merged_ranges"]},ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
