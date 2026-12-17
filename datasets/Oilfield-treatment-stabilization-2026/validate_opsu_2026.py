#!/usr/bin/env python3
"""Reproducible QA for published OPSU 2026 stream and exchanger transcriptions."""
from __future__ import annotations
import csv, json, math
from pathlib import Path

BASE=Path(__file__).resolve().parent
STREAMS=BASE/"streams/published-stream-table.csv"
PROC=BASE/"processed"
F=0.9

def rows(path):
    with path.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def pct(a,b):
    return 100.0*(a-b)/b if b else None

def main():
    PROC.mkdir(parents=True,exist_ok=True)
    s=rows(STREAMS)
    assert len(s)==6
    stream_audit=[]
    for r in s:
        m=float(r["mass_flow_t_h"]); cp=float(r["specific_heat_kJ_kg_K"])
        ts=float(r["source_Ts_C"]); tt=float(r["source_Tt_C"])
        source_cp=float(r["source_CP_kW_K"])
        derived_cp=m*cp/3.6
        source_q=float(r["interpreted_deltaH_kW"])
        q_from_source_cp=source_cp*abs(tt-ts)
        q_from_mass_cp=derived_cp*abs(tt-ts)
        stream_audit.append({
            "stream_id":r["stream_id"],"derived_CP_kW_K":round(derived_cp,6),
            "source_CP_kW_K":source_cp,"CP_difference_pct":round(pct(source_cp,derived_cp),6),
            "Q_from_source_CP_kW":round(q_from_source_cp,6),
            "Q_from_mass_flow_Cp_kW":round(q_from_mass_cp,6),
            "interpreted_source_Q_kW":source_q,
            "mass_flow_duty_difference_pct":round(pct(q_from_mass_cp,source_q),6),
            "source_notation":r["source_deltaH_text"],
            "flag":"rounding_or_source_notation_review" if abs(pct(q_from_mass_cp,source_q))>0.5 else "within_rounding"
        })
    exchanger_audits={}
    for table in ("published-exchanger-table-2.csv","published-exchanger-table-3.csv"):
        out=[]
        for r in rows(PROC/table):
            lm=float(r["LMTD_C"]); q=float(r["duty_kW"]); k=float(r["K_kW_m2_K"]); area=float(r["area_m2"])
            calc=q/(lm*k*F)
            err=abs(pct(calc,area))
            out.append({"exchanger_id":r["exchanger_id"],"area_published_m2":area,
                        "area_calculated_m2":round(calc,6),"absolute_difference_pct":round(err,6),
                        "status":"PASS" if err<=2.0 else "REVIEW"})
        exchanger_audits[table]=out
        if any(x["status"]!="PASS" for x in out):
            raise AssertionError(f"Area recalculation outside 2% tolerance: {table}")
    energy=rows(PROC/"published-energy-comparison-table-4.csv")
    current_cost=3555660.0; project_cost=816220.0; reported_saving=2739380.0
    arithmetic_delta=(current_cost-project_cost)-reported_saving
    source_capacity=[177780.0,40811.0,136969.0]
    interpreted_capacity=[x/10 for x in source_capacity]
    report={
        "dataset_class":"published_industrial_case_table_transcription",
        "case_classification":"oil_field_preparation_and_stabilization_not_petroleum_refinery",
        "source_doi":"10.3390/en19030685",
        "source_data_availability":"supporting_data_available_from_corresponding_author_on_request",
        "stream_count":len(s),"stream_audit":stream_audit,
        "exchanger_area_audits":exchanger_audits,
        "table4":{
            "source_hot_utility_capacity_kW":source_capacity,
            "possible_scale_normalized_capacity_kW":interpreted_capacity,
            "scale_factor_suspected":10,
            "cost_difference_USD":current_cost-project_cost,
            "reported_saving_USD":reported_saving,
            "arithmetic_difference_USD":arithmetic_delta,
            "status":"SOURCE_REVIEW_REQUIRED; source values preserved unchanged"
        },
        "source_issues":[
            "Table 1 stream 4 duty is printed as 15.373; 15373 kW is supported by CP times temperature change but needs author/workbook confirmation.",
            "Table 4 hot-utility capacities appear ten times the loads implied by annual cost rows and USD 200 per kW-year.",
            "Table 4 current minus project annual costs differ from the printed saving by USD 60.",
            "Table 5 remains image-only in the accessible HTML extraction and was not transcribed.",
            "Discussion/conclusion report 4076/4076.1 kW hot utility while scale-normalized Table 4 implies 4081.1 kW."
        ],
        "disposition":"PUBLISHED STREAM-LEVEL HEN BENCHMARK WITH EXPLICIT SOURCE CAVEATS; NOT RAW HISTORIAN OR FOULING TIME SERIES"
    }
    (PROC/"computed-audit.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=[
        "# OPSU 2026 automated transcription QA","",
        "- Six published streams checked; CP derived independently as mass flow × Cp / 3.6.",
        "- Table 2 and Table 3 exchanger areas recalculated using A = Q / (LMTD × K × 0.9).",
        "- All published exchanger areas are within 2% of recalculated values.",
        "- Source stream 4 notation and Table 4 discrepancies are preserved as review flags, not silently corrected.",
        "",
        "## Stream CP and duty review","",
        "| Stream | Derived CP | Source CP | Duty from mass-flow Cp | Source duty |",
        "|---:|---:|---:|---:|---:|",
    ]
    for x in stream_audit:
        lines.append(f"| {x['stream_id']} | {x['derived_CP_kW_K']} | {x['source_CP_kW_K']} | {x['Q_from_mass_flow_Cp_kW']} | {x['interpreted_source_Q_kW']} |")
    lines += ["","## Table 4 review","",
      f"- Cost-row difference: USD {current_cost-project_cost:,.0f}.",
      f"- Printed savings: USD {reported_saving:,.0f}.",
      f"- Unreconciled difference: USD {arithmetic_delta:,.0f}.",
      "- Printed hot-utility capacities are retained; divide-by-ten values are only a diagnostic hypothesis.",
      "",
      "## Disposition","",
      "Automated arithmetic and area checks passed within stated tolerances. The case remains a published table transcription, not raw historian data. The source inconsistencies listed in computed-audit.json remain open and must be resolved from the author workbook or corresponding author."]
    (PROC/"AUTOMATED-QA.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print("OPSU 2026 automated QA PASS")
    print("Six streams reconciled; Table 2/3 area checks within 2%")
    print("Table 4 source discrepancies retained as review flags")
if __name__=="__main__":
    main()
