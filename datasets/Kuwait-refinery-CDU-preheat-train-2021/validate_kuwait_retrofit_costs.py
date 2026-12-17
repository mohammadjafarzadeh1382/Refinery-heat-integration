#!/usr/bin/env python3
"""Check published retrofit area/cost tables against the article transcription."""
from __future__ import annotations
import csv, json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
P = ROOT / "processed"
V = ROOT / "validation"

T3 = [
("T3-01","E1",216,290,75,18460),("T3-02","E4",515,1257,743,152060),
("T3-03","E5",515,317,None,None),("T3-04","E6",407,179,None,None),
("T3-05","E7",515,488,None,None),("T3-06","E8",407,408,None,None),
("T3-07","E9",519,561,42,11860),("T3-08","E10",519,470,None,None),
("T3-09","New Exchanger",None,1236,None,261383),
]
T4 = [
("T4-01","E1",216,338,122,27780),("T4-02","E5",515,1256,741,182565),
("T4-03","E7",515,647,132,29860),("T4-04","E8",407,458,51,13660),
("T4-05","E9",519,709,190,41460),("T4-06","New 1",None,1236,None,261383),
("T4-07","E0c",502,3768,3266,539445),("T4-08","E2",216,467,251,53660),
("T4-09","New 2",None,204,None,83065),("T4-10","E5",515,1256,741,182565),
("T4-11","E7",515,647,132,29860),("T4-12","E8",407,458,51,13660),
("T4-13","E9",519,709,190,41460),("T4-14","E1+",None,493,None,139414),
("T4-15","E1++",None,467,None,134677),
]

def read(path):
    with path.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def optional(row,key):
    raw=row.get(key,"")
    return None if raw is None or raw.strip()=="" else float(raw)

def check(filename, expected, table, stated_total):
    rows=read(P/filename)
    if len(rows)!=len(expected):
        raise AssertionError(f"{table}: expected {len(expected)} rows, got {len(rows)}")
    costs=0.0
    additions=0.0
    area_mismatches=[]
    for row,exp in zip(rows,expected,strict=True):
        rid,label,old_area,new_area,add_area,cost=exp
        if row["record_id"]!=rid or row["exchanger_label"]!=label:
            raise AssertionError(f"{table}: row mismatch {rid}")
        for field,expect in [
            ("existing_area_m2",old_area),("new_area_m2",new_area),
            ("additional_area_m2",add_area),("capital_cost_USD",cost)
        ]:
            actual=optional(row,field)
            if expect is None:
                if actual is not None: raise AssertionError(f"{table} {rid} {field} should be blank")
            elif actual is None or abs(actual-expect)>1e-8:
                raise AssertionError(f"{table} {rid} {field}: {actual} != {expect}")
        if row["source_table"]!=table: raise AssertionError(f"{table} provenance missing")
        if cost is not None: costs+=cost
        if add_area is not None: additions+=add_area
        if old_area is not None and new_area is not None and add_area is not None:
            derived=new_area-old_area
            if derived!=add_area:
                area_mismatches.append({
                    "record_id":rid,"exchanger":label,
                    "new_minus_existing_m2":derived,
                    "reported_additional_m2":add_area,
                    "difference_m2":add_area-derived
                })
    return {
        "row_count":len(rows),
        "row_cost_sum_USD":round(costs,2),
        "reported_total_USD":stated_total,
        "row_sum_minus_reported_total_USD":round(costs-stated_total,2),
        "sum_of_reported_additional_area_m2":round(additions,2),
        "area_subtraction_mismatches":area_mismatches
    }

def main():
    V.mkdir(parents=True,exist_ok=True)
    limited=check("limited-retrofit-area-cost.csv",T3,"Table 3",443763)
    extensive=check("extensive-retrofit-area-cost.csv",T4,"Table 4",1774598)
    if limited["row_cost_sum_USD"]!=443763:
        raise AssertionError("Table 3 row costs do not sum to the paper-reported total")
    if extensive["row_cost_sum_USD"]!=1774514:
        raise AssertionError("Table 4 row-cost sum changed from the preserved transcription")
    if extensive["row_sum_minus_reported_total_USD"]!=-84:
        raise AssertionError("Table 4 source discrepancy changed")
    if len(limited["area_subtraction_mismatches"])!=2:
        raise AssertionError("Expected two Table 3 area subtraction discrepancies")

    summary={
        "status":"PASS_WITH_SOURCE_ARITHMETIC_DISCREPANCIES_RETAINED",
        "generated_at_utc":datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "limited_retrofit_Table3":limited,
        "extensive_retrofit_Table4":extensive,
        "interpretation":[
            "All area and cost entries were checked against the source tables and preserved exactly.",
            "Table 3 row costs sum exactly to the paper-reported 443,763 USD.",
            "Table 3 E1 and E4 additional areas exceed the simple new-minus-existing calculations by 1 m2 each; rounded source entries remain unchanged.",
            "Table 4 row costs sum to 1,774,514 USD, which is 84 USD below the 1,774,598 USD total stated in the paper text. The discrepancy is retained, not silently corrected.",
            "Repeated Table 4 rows for E5, E7, E8 and E9 are preserved in source order; they are not deduplicated."
        ]
    }
    (V/"retrofit-cost-summary.json").write_text(json.dumps(summary,indent=2)+"\n",encoding="utf-8")
    lines=[
        "# Kuwait CDU retrofit area and cost reconciliation","",
        f"- Status: {summary['status']}",
        "- Source: Alhajri et al. (2021), Tables 3 and 4; article DOI 10.1016/j.csite.2021.101030.",
        "",
        "## Limited-modification case — Table 3",
        f"- Rows: {limited['row_count']}",
        f"- Sum of listed row costs: USD {limited['row_cost_sum_USD']:,.0f}",
        f"- Paper-reported total: USD {limited['reported_total_USD']:,.0f}",
        f"- Sum of listed additional-area values: {limited['sum_of_reported_additional_area_m2']:.0f} m²",
        "",
        "| Record | Exchanger | New − existing area (m²) | Reported additional area (m²) | Difference (m²) |",
        "|---|---|---:|---:|---:|",
    ]
    for item in limited["area_subtraction_mismatches"]:
        lines.append(f"| {item['record_id']} | {item['exchanger']} | {item['new_minus_existing_m2']} | {item['reported_additional_m2']} | {item['difference_m2']} |")
    lines += [
        "",
        "The E1 and E4 additional-area entries differ by 1 m² from subtraction of the rounded new and existing areas. The original printed values are retained.",
        "",
        "## Extensive-modification case — Table 4",
        f"- Rows preserved in source order: {extensive['row_count']}",
        f"- Sum of listed row costs: USD {extensive['row_cost_sum_USD']:,.0f}",
        f"- Paper-reported total in section 3.5: USD {extensive['reported_total_USD']:,.0f}",
        f"- Row sum minus reported total: USD {extensive['row_sum_minus_reported_total_USD']:,.0f}",
        f"- Sum of listed additional-area values: {extensive['sum_of_reported_additional_area_m2']:.0f} m²",
        "",
        "The repeated E5, E7, E8 and E9 entries are preserved exactly as printed. The row-cost sum is USD 84 lower than the total stated in the text. No row or total is altered to force agreement.",
        "",
        "## Reproducibility",
        "",
        "Run: python datasets/Kuwait-refinery-CDU-preheat-train-2021/validate_kuwait_retrofit_costs.py",
        "Machine summary: validation/retrofit-cost-summary.json",
        ""
    ]
    (V/"RETROFIT-COST-RECONCILIATION.md").write_text("\n".join(lines),encoding="utf-8")
    print("Kuwait retrofit cost reconciliation: PASS WITH SOURCE DISCREPANCIES")
    print("Table 3 costs: 443,763 USD; Table 4 row costs: 1,774,514 USD vs text total 1,774,598 USD (delta -84 USD).")

if __name__=="__main__": main()
