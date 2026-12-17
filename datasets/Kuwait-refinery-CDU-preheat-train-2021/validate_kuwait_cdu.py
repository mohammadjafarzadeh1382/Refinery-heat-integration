#!/usr/bin/env python3
"""Source-transcription and derived-field QA for the Kuwait CDU HEN case.

Checks the transcribed Table A1, A2, A3 and Table 1 values against the
published paper. This is not raw historian or independent measurement QA.
"""
from __future__ import annotations
import csv, json, math
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
P = ROOT / "processed"
V = ROOT / "validation"

STREAMS = [
("H1","hot","process",101,40,40.77,.66836),
("H2","hot","process",349,82,94.46,.35378),
("H3","hot","process",145,62,38.54,.46434),
("H4","hot","process",167,40,3.88,.03055),
("H5","hot","process",320,221,13.19,.13323),
("H6","hot","process",305,60,8.68,.03543),
("H7","hot","process",241,182,15.47,.26220),
("H8","hot","process",226,60,21.24,.12795),
("C1-HEN1","cold","HEN1",27,128,58.60,.58020),
("C1-HEN2","cold","HEN2",123,226,75.07,.72883),
("C1-HEN3","cold","HEN3",226,265,26.94,.69077),
("C1-Furnace","cold","fired_furnace",265,365,93.06,.93060),
]
PREVIOUS_CP = {
"H1":.66836,"H2":.35378,"H3":.46434,"H4":.03055,"H5":.13323,"H6":.03543,
"H7":.26220,"H8":.12810,"C1-HEN1":.57921,"C1-HEN2":.72883,
"C1-HEN3":.69077,"C1-Furnace":.93060
}
EXCHANGERS = [
("E0",502,27,96,145,61,19.27,1),("E0c",502,27,96,145,61,19.27,2),
("E3",216,96,102,167,112,1.81,1),("E1",216,102,120,308,165,5.45,1),
("E2",216,96,117,179,131,6.34,2),("E4",515,120,128,173,150,2.78,1),
("E4c",515,117,128,173,148,3.65,2),("E5",515,123,161,241,173,11.90,1),
("E5c",515,123,161,241,173,11.90,2),("E6",407,161,170,226,179,3.29,1),
("E6c",407,161,170,226,179,3.29,2),("E7",515,170,193,241,182,7.74,1),
("E7c",515,170,193,241,182,7.74,2),("E8",407,193,211,320,221,5.60,1),
("E8c",407,193,211,320,221,5.60,2),("E9",519,211,226,283,241,8.02,1),
("E9c",519,211,226,283,241,8.02,2),("E10",519,226,265,349,283,13.47,1),
("E10c",519,226,265,349,283,13.47,2),
]
TARGETS = [(12.5,68.07,50.66,26.8),(20,75.41,58,19),(25,78.98,61.57,15.1),(30,81.87,64.45,12)]
TBP = [(0,-12),(2,27),(5,85),(10,183),(15,243),(20,301),(30,416),(40,527),
(50,644),(60,770),(70,889),(80,1033),(90,1166),(95,1233),(98,1273),(100,1300)]

def read(name):
    with (P/name).open(encoding="utf-8-sig",newline="") as f: return list(csv.DictReader(f))
def val(r,k):
    x=float(r[k])
    if not math.isfinite(x): raise AssertionError(f"Nonfinite {k}")
    return x
def eq(a,b,label,tol=1e-8):
    if not math.isclose(a,b,rel_tol=0,abs_tol=tol):
        raise AssertionError(f"{label}: {a} != {b}")

def main():
    V.mkdir(parents=True,exist_ok=True)
    srows=read("streams.csv")
    if len(srows)!=12: raise AssertionError("Expected 12 Table A3 rows")
    roles=Counter(r["side"] for r in srows)
    if roles!=Counter({"hot":8,"cold":4}): raise AssertionError(f"Wrong stream roles: {roles}")
    hot_sum=cold_sum=0.0
    cp_audit=[]
    for r,e in zip(srows,STREAMS,strict=True):
        sid,side,stage,ts,tt,q,cp=e
        if (r["stream_id"],r["side"],r["stage"])!=(sid,side,stage): raise AssertionError(f"ID/role/stage mismatch {sid}")
        for field,expect in [("source_temperature_C",ts),("target_temperature_C",tt),("enthalpy_change_MW",q)]:
            eq(val(r,field),expect,f"{sid} {field}")
        if r["source_table"]!="Table A3" or r["heat_capacity_flow_status"]!="derived_from_enthalpy_deltaT":
            raise AssertionError(f"Bad provenance fields for {sid}")
        calculated=abs(q)/abs(tt-ts)
        archived=val(r,"heat_capacity_flow_MW_per_K_derived")
        eq(archived,cp,f"{sid} corrected CP")
        eq(archived,round(calculated,5),f"{sid} CP from deltaH/deltaT")
        if side=="hot": hot_sum+=q
        else: cold_sum+=q
        old=PREVIOUS_CP[sid]
        rel=abs(old-calculated)/calculated*100 if calculated else 0
        cp_audit.append({
            "stream_id":sid,"source_deltaH_MW":q,"deltaT_C":abs(tt-ts),
            "previous_archive_derived_CP_MW_per_K":old,
            "recomputed_CP_MW_per_K":round(calculated,8),
            "corrected_canonical_CP_MW_per_K":archived,
            "relative_difference_from_previous_percent":round(rel,6),
            "status":"CORRECTED_NONTRIVIAL_DERIVED_FIELD_MISMATCH" if rel>0.01 else "ROUNDING_ONLY_OR_EXACT"
        })
    eq(hot_sum,236.23,"Hot-side source sum")
    eq(cold_sum,253.67,"Crude-feed stage source sum")
    if abs(cold_sum-hot_sum-17.44)>1e-8: raise AssertionError("Unlike-boundary sum check failed")

    erows=read("exchanger-matches.csv")
    if len(erows)!=19: raise AssertionError("Expected 19 Table A2 exchangers")
    trains=Counter(); trainload=Counter(); trainarea=Counter()
    for r,e in zip(erows,EXCHANGERS,strict=True):
        eid,area,ci,co,hi,ho,load,train=e
        if r["exchanger_id"]!=eid: raise AssertionError(f"Exchanger id/order mismatch {eid}")
        for k,x in [("area_m2",area),("cold_in_C",ci),("cold_out_C",co),("hot_in_C",hi),("hot_out_C",ho),("heat_load_MW",load),("train",train)]:
            eq(val(r,k),x,f"{eid} {k}")
        if r["source_table"]!="Table A2": raise AssertionError(f"Missing A2 provenance {eid}")
        trains[str(train)]+=1; trainload[str(train)]+=load; trainarea[str(train)]+=area
    if trains!=Counter({"1":10,"2":9}): raise AssertionError("Unexpected exchanger train row counts")
    eq(sum(trainload.values()),158.61,"Listed exchanger heat-load sum")
    eq(sum(trainarea.values()),8446,"Listed exchanger area sum")

    trows=read("energy-targets.csv")
    if len(trows)!=4: raise AssertionError("Expected four Table 1 utility target points")
    for r,e in zip(trows,TARGETS,strict=True):
        dt,hu,cu,save=e
        for k,x in [("deltaTmin_C",dt),("hot_utility_target_MW",hu),("cold_utility_target_MW",cu),("potential_hot_utility_savings_percent",save)]:
            eq(val(r,k),x,f"Target {dt} {k}")
        if r["source_table"]!="Table 1": raise AssertionError("Target provenance missing")

    rr=read("retrofit-results.csv")
    by={r["scenario"]:r for r in rr}
    if set(by)!={"current_operation","limited_modification","extensive_modification"} or len(rr)!=3:
        raise AssertionError("Retrofit scenario inventory mismatch")
    for scenario,k,x in [
        ("current_operation","hot_utility_MW",93),("limited_modification","hot_utility_MW",89),
        ("limited_modification","annual_operating_cost_savings_USD",783360),
        ("limited_modification","capital_investment_USD",443763),("limited_modification","payback_years",.57),
        ("extensive_modification","hot_utility_MW",82.62),
        ("extensive_modification","annual_operating_cost_savings_USD",2032819),
        ("extensive_modification","capital_investment_USD",1774598),("extensive_modification","payback_years",.87)]:
        eq(val(by[scenario],k),x,f"{scenario} {k}")

    assay=read("crude-assay-tbp.csv")
    if len(assay)!=16: raise AssertionError("Expected 16 crude TBP points")
    for r,(vol,farenheit) in zip(assay,TBP,strict=True):
        eq(val(r,"liquid_volume_percent"),vol,f"TBP volume {vol}")
        eq(val(r,"true_boiling_point_F_source"),farenheit,f"TBP F {vol}")
        eq(val(r,"true_boiling_point_C_derived"),(farenheit-32)*5/9,f"TBP C {vol}",1e-6)

    # Independently validate the Table 2 pinch bottleneck records.
    bottlenecks=read("pinch-crossing-bottlenecks.csv")
    expected_bottlenecks=[
        ("E1","Heat exchanger",5.45,"All"),
        ("E2","Heat exchanger",6.34,"Almost all"),
        ("E3","Heat exchanger",1.81,"Part"),
        ("C1","Air cooler",3.24,"Part"),
        ("C2","Air cooler",21.27,"Part"),
        ("E0","Heat exchanger",19.27,"Part"),
    ]
    if len(bottlenecks)!=6: raise AssertionError("Expected six Table 2 pinch-crossing bottleneck rows")
    for row, expected in zip(bottlenecks,expected_bottlenecks,strict=True):
        eid, etype, duty, across = expected
        if row["equipment_id"]!=eid or row["equipment_type"]!=etype or row["heat_transferred_across_pinch"]!=across:
            raise AssertionError(f"Table 2 bottleneck identity/type mismatch for {eid}")
        eq(val(row,"heat_load_MW"),duty,f"Table 2 bottleneck load {eid}")
        if row["source_provenance"]!="source_published":
            raise AssertionError(f"Table 2 provenance missing for {eid}")

    cooler_rows=read("cooling-utility-inventory.csv")
    if len(cooler_rows)!=4: raise AssertionError("Expected C1, C2, C3-C6 aggregate residual and total cooling records")
    cooler_by={r["cooler_group"]:r for r in cooler_rows}
    for key,duty in [("C1",3.24),("C2",21.27),("C3-C6",50.99),("All coolers",75.50)]:
        eq(val(cooler_by[key],"heat_duty_MW"),duty,f"Cooling utility inventory {key}")
    if cooler_by["C3-C6"]["source_provenance"]!="derived_unallocated":
        raise AssertionError("C3-C6 residual must remain explicitly unallocated and derived")

    # Aggregate heat reconciliation. Keep furnace duty outside the HEN recovery
    # closure and preserve the unresolved difference between Tables A2 and A3.
    crude_hen_demand=sum(val(r,"enthalpy_change_MW") for r in srows if r["side"]=="cold" and r["stage"] in ("HEN1","HEN2","HEN3"))
    furnace_duty=val(next(r for r in srows if r["stage"]=="fired_furnace"),"enthalpy_change_MW")
    cooler_total=val(cooler_by["All coolers"],"heat_duty_MW")
    exchanger_total=sum(val(r,"heat_load_MW") for r in erows)
    aggregate_residual=hot_sum-crude_hen_demand-cooler_total
    exchanger_to_hen_gap=crude_hen_demand-exchanger_total
    eq(crude_hen_demand,160.61,"Crude HEN1-HEN3 demand")
    eq(furnace_duty,93.06,"Furnace-stage enthalpy increase")
    eq(cooler_total,75.50,"Total cooling duty")
    eq(exchanger_total,158.61,"Table A2 exchanger load sum")
    eq(aggregate_residual,0.12,"Aggregate hot-side reconciliation residual")
    eq(exchanger_to_hen_gap,2.00,"Table A2 vs A3 HEN demand difference")
    aggregate_rows=[
        {"reconciliation_id":"HOT_PROCESS_STREAM_SUM","quantity":"Eight hot process stream enthalpy changes","heat_duty_MW":round(hot_sum,2),"value_basis":"derived_from_Table_A3","calculation":"sum of eight hot Table A3 rows","status":"calculated"},
        {"reconciliation_id":"CRUDE_HEN1_3_SUM","quantity":"Crude-feed heating in HEN1-HEN3","heat_duty_MW":round(crude_hen_demand,2),"value_basis":"derived_from_Table_A3","calculation":"58.60+75.07+26.94; excludes fired furnace","status":"calculated"},
        {"reconciliation_id":"COOLING_DUTY_TOTAL","quantity":"Current total cooling duty","heat_duty_MW":round(cooler_total,2),"value_basis":"source_published","calculation":"Section 3.1; two water and four air coolers","status":"source"},
        {"reconciliation_id":"C1_C2_COOLER_SUM","quantity":"Known C1 and C2 air cooler duties","heat_duty_MW":round(val(cooler_by["C1"],"heat_duty_MW")+val(cooler_by["C2"],"heat_duty_MW"),2),"value_basis":"derived_from_Table_2","calculation":"3.24+21.27","status":"calculated"},
        {"reconciliation_id":"C3_C6_COOLER_RESIDUAL","quantity":"Combined unallocated C3-C6 cooler duty","heat_duty_MW":round(val(cooler_by["C3-C6"],"heat_duty_MW"),2),"value_basis":"derived_unallocated","calculation":"75.50-3.24-21.27; no individual cooler assignments","status":"derived_unallocated"},
        {"reconciliation_id":"HOT_MINUS_HEN_AND_COOLING","quantity":"Aggregate hot-side reconciliation residual","heat_duty_MW":round(aggregate_residual,2),"value_basis":"derived_aggregate_balance","calculation":"236.23-160.61-75.50","status":"near_balance_with_rounding_or_source_precision"},
        {"reconciliation_id":"TABLE_A2_EXCHANGER_LOAD_SUM","quantity":"Sum of 19 Table A2 exchanger records","heat_duty_MW":round(exchanger_total,2),"value_basis":"derived_inventory_sum","calculation":"sum of all 19 A2 heat loads","status":"calculated"},
        {"reconciliation_id":"HEN_DEMAND_MINUS_TABLE_A2","quantity":"Crude HEN1-HEN3 demand minus Table A2 exchanger sum","heat_duty_MW":round(exchanger_to_hen_gap,2),"value_basis":"derived_cross_table_difference","calculation":"160.61-158.61","status":"unresolved_review"},
        {"reconciliation_id":"FURNACE_DUTY_TABLE_A3","quantity":"Crude furnace-stage enthalpy increase","heat_duty_MW":round(furnace_duty,2),"value_basis":"source_published","calculation":"Table A3 265 to 365 C","status":"separate_external_utility"},
    ]
    with (V/"aggregate-energy-reconciliation.csv").open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(aggregate_rows[0]))
        writer.writeheader()
        writer.writerows(aggregate_rows)

    # Check that the retained pre-QA CP history is one-to-one and records the
    # corrected values without modifying source Table A3 temperature or duty.
    audit=read_csv_file(V/"derived-cp-reconciliation.csv")
    if len(audit)!=12: raise AssertionError("Derived CP audit must have 12 rows")
    audit_by={r["stream_id"]:r for r in audit}
    if set(audit_by)!=set(PREVIOUS_CP): raise AssertionError("Derived CP audit IDs mismatch")
    for r in srows:
        old=PREVIOUS_CP[r["stream_id"]]
        eq(val(audit_by[r["stream_id"]],"previous_archive_derived_CP_MW_per_K"),old,"Previous CP value")
        eq(val(audit_by[r["stream_id"]],"recomputed_deltaH_over_deltaT_MW_per_K"),val(r,"heat_capacity_flow_MW_per_K_derived"),"Reconciled CP value")

    corrected=[x for x in cp_audit if x["status"]=="CORRECTED_NONTRIVIAL_DERIVED_FIELD_MISMATCH"]
    if {x["stream_id"] for x in corrected}!={"H8","C1-HEN1"}: raise AssertionError("Expected exactly two derived CP corrections")

    summary={
        "status":"PASS_WITH_TWO_DERIVED_CP_CORRECTIONS",
        "generated_at_utc":datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source":"Alhajri et al. (2021), Case Studies in Thermal Engineering 26, 101030",
        "doi":"10.1016/j.csite.2021.101030",
        "licence":"CC BY 4.0",
        "stream_rows":12,"hot_process_streams":8,"crude_feed_stage_rows":4,
        "hot_enthalpy_sum_MW":round(hot_sum,2),"crude_feed_stage_enthalpy_sum_MW":round(cold_sum,2),
        "crude_feed_all_stages_minus_hot_streams_unlike_boundaries_MW":round(cold_sum-hot_sum,2),
        "crude_HEN1_3_demand_MW":round(crude_hen_demand,2),
        "current_cooling_duty_MW":round(cooler_total,2),
        "aggregate_hot_minus_HEN_and_cooling_residual_MW":round(aggregate_residual,2),
        "aggregate_residual_percent_of_hot_stream_sum":round(abs(aggregate_residual)/hot_sum*100,6),
        "table_A2_exchanger_load_sum_MW":round(exchanger_total,2),
        "table_A2_vs_HEN1_3_cross_table_gap_MW":round(exchanger_to_hen_gap,2),
        "table2_pinch_bottleneck_rows":len(bottlenecks),
        "known_C1_C2_cooler_duty_MW":round(val(cooler_by["C1"],"heat_duty_MW")+val(cooler_by["C2"],"heat_duty_MW"),2),
        "unallocated_C3_C6_cooler_residual_MW":round(val(cooler_by["C3-C6"],"heat_duty_MW"),2),
        "exchanger_rows":19,"train_row_counts":dict(trains),
        "listed_exchanger_heat_load_sum_MW":round(sum(trainload.values()),2),
        "listed_exchanger_area_sum_m2":round(sum(trainarea.values()),2),
        "train_load_sums_MW":{k:round(v,2) for k,v in trainload.items()},
        "train_area_sums_m2":dict(trainarea),
        "energy_target_rows":4,"retrofit_scenarios":3,"crude_assay_TBP_points":16,
        "derived_CP_corrections":[{"stream_id":x["stream_id"],"previous_CP":x["previous_archive_derived_CP_MW_per_K"],"corrected_CP":x["corrected_canonical_CP_MW_per_K"],"relative_difference_percent":x["relative_difference_from_previous_percent"]} for x in corrected],
        "cp_audit":cp_audit,
        "limits":[
            "All repository CP values are derived interval averages from |DeltaH|/|DeltaT|; the paper does not publish an independent Table A3 CP column.",
            "The four crude-feed entries are stages of one feed path, not four independent cold streams.",
            "The aggregate HEN1-HEN3 plus total-cooling reconciliation leaves 0.12 MW residual against 236.23 MW hot streams; this is an arithmetic check on published aggregates, not independent validation.",
            "The 19 Table A2 exchanger loads sum to 158.61 MW, 2.00 MW below the Table A3 HEN1-HEN3 crude demand; this cross-table difference remains unresolved.",
            "Throughput text differs (>400,000 bbl/day vs about 170,000 bbl/day) and one furnace outlet temperature sentence gives 356 C versus 365 C in Table A3 and repeated text.",
            "The 19 exchanger heat loads are listed Table A2 records, not raw historian-measured duties or a closed refinery energy balance.",
            "The source has no raw time-stamped historian or longitudinal fouling/cleaning data in the archived package.",
            "The crude assay TBP curve is not a full crude composition/property package.",
            "The linked publisher supplementary DOCX endpoint was not retrievable in this acquisition pass; Appendix A1 is directly available in the article."
        ]
    }
    (V/"validation-summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=[
        "# Kuwait CDU preheat-train — source transcription and QA report","",
        f"- Status: **{summary['status']}**",f"- Generated UTC: {summary['generated_at_utc']}",
        "- Source: Alhajri et al. (2021), Case Studies in Thermal Engineering 26, 101030.",
        "- DOI: https://doi.org/10.1016/j.csite.2021.101030; article licence CC BY 4.0.","",
        "## 1. Coverage",
        "- Table A3: 12 rows — 8 hot process streams and 4 sequential crude-feed heating stages.",
        "- Table A2: 19 existing exchanger records; 10 Train 1 and 9 Train 2 records.",
        "- Table 1: 4 utility-target points.",
        "- Appendix Table A1: 16 liquid-volume / true-boiling-point pairs (Fahrenheit preserved; Celsius derived).",
        "- The four cold rows represent stages of one crude-feed path, not four independent simultaneous cold streams.","",
        "## 2. Derived CP audit",
        "The source does not publish a direct CP column in Table A3. This repository calculates interval-average CP as |DeltaH|/|DeltaT|. Two previous derived values did not match that documented calculation:",
        "",
        "| Stream | Previous CP (MW/K) | Corrected CP (MW/K) | Relative difference (%) |",
        "|---|---:|---:|---:|"
    ]
    for x in corrected:
        lines.append(f"| {x['stream_id']} | {x['previous_archive_derived_CP_MW_per_K']:.5f} | {x['corrected_canonical_CP_MW_per_K']:.5f} | {x['relative_difference_from_previous_percent']:.6f} |")
    lines += [
        "",
        "- H8 corrected from 0.12810 to 0.12795 MW/K.",
        "- C1-HEN1 corrected from 0.57921 to 0.58020 MW/K.",
        "- Source Table A3 temperatures and enthalpy values were not changed. All old derived values and residuals remain in derived-cp-reconciliation.csv.","",
        "## 3. Aggregate heat reconciliation and cross-table discrepancy",
        f"- Eight hot process streams (Table A3): {hot_sum:.2f} MW.",
        f"- Crude feed heating in HEN1-HEN3 (Table A3, furnace excluded): {crude_hen_demand:.2f} MW.",
        f"- Current total cooling duty (Section 3.1): {cooler_total:.2f} MW.",
        f"- Aggregate hot-side residual, hot streams minus HEN1-HEN3 minus coolers: {aggregate_residual:.2f} MW ({abs(aggregate_residual)/hot_sum*100:.4f}% of hot-stream sum).",
        "This is a near-closure arithmetic reconciliation of the published aggregate boundaries, subject to source rounding; it is not independent measurement or uncertainty validation.",
        f"- Sum of the 19 Table A2 exchanger loads: {exchanger_total:.2f} MW.",
        f"- Difference between HEN1-HEN3 crude duty and the Table A2 exchanger-load sum: {exchanger_to_hen_gap:.2f} MW. This remains an unresolved cross-table discrepancy; no value has been changed to force closure.",
        f"- Furnace-stage enthalpy increase (Table A3): {furnace_duty:.2f} MW; treated separately as external utility.",
        f"- Crude feed stage sum including the furnace: {cold_sum:.2f} MW; it is not directly comparable with the hot process stream sum as if both represented the same HEN boundary.","",
        "## 4. Pinch-crossing bottlenecks (Table 2)",
        "| Equipment | Type | Heat load (MW) | Heat transferred across pinch |",
        "|---|---|---:|---|",
        *[f"| {r['equipment_id']} | {r['equipment_type']} | {float(r['heat_load_MW']):.2f} | {r['heat_transferred_across_pinch']} |" for r in bottlenecks],
        "C1 and C2 are the individually quantified air coolers in Table 2. C3-C6 are preserved only as an unallocated combined residual; no individual cooler duties are inferred. Table 2 names E0 only as a bottleneck, not E0c.","",
        "## 5. Existing exchangers (Table A2)",
        f"- 19 records; total listed exchanger area {sum(trainarea.values()):.0f} m²; total listed load {sum(trainload.values()):.2f} MW (inventory sums only).",
        f"- Train 1: 10 records, {trainload['1']:.2f} MW listed load, {trainarea['1']:.0f} m².",
        f"- Train 2: 9 records, {trainload['2']:.2f} MW listed load, {trainarea['2']:.0f} m².",
        "- All listed IDs, areas, terminal temperatures, loads and train assignments passed exact transcription checks.","",
        "## 6. Utility targets and retrofit results",
        "| DeltaTmin (°C) | Hot utility (MW) | Cold utility (MW) | Potential hot-utility savings (%) |",
        "|---:|---:|---:|---:|",
        "| 12.5 | 68.07 | 50.66 | 26.8 |",
        "| 20 | 75.41 | 58.00 | 19.0 |",
        "| 25 | 78.98 | 61.57 | 15.1 |",
        "| 30 | 81.87 | 64.45 | 12.0 |","",
        "- Current fired furnace: 93 MW.",
        "- Limited retrofit: 89 MW furnace (4 MW reduction), $783,360/y savings, $443,763 capital, 0.57-year payback. It relocates E1 and adds a new exchanger; reported C2 cooling reduction is 6.15 MW; E3 outlet crude is raised from 102°C to the cold pinch at 123.3°C (Train 1 focus).",
        "- Extensive retrofit: 82.62 MW furnace (10.38 MW reduction), $2,032,819/y savings, $1,774,598 capital, 0.87-year payback. The paper describes four new exchangers, E1 relocation and Train 2 crude splitting.","",
        "## 7. Crude assay",
        "Appendix Table A1 is now transcribed into processed/crude-assay-tbp.csv. The 16 original Fahrenheit points are preserved and Celsius values are explicitly derived using (F−32)×5/9. This curve is not a full crude composition or property package.","",
        "## 8. Source discrepancies and limitations",
        "- Section 3.0 says >400,000 bbl/day; Section 3.1 describes about 170,000 bbl/day for the studied CDU. Preserve the statements separately because the scope is not reconciled in the article.",
        "- One Section 3.1 sentence gives 356°C after the furnace; Table A3 and repeated Section 3.1 text report 365°C. Canonical Table A3 value remains 365°C; the single prose variant is flagged.",
        "- The Table A2 exchanger-load sum is 2.00 MW lower than the Table A3 HEN1-HEN3 crude duty; unresolved.",
        "- Only C1 and C2 individual cooler loads are shown in Table 2; remaining C3-C6 duty stays unallocated.",

        "- All CP values are derived interval averages, not independent measurements.",
        "- Exchanger duty entries are published paper values, not archived historian measurements.",
        "- No raw historian tags/timestamps, uncertainty bounds or longitudinal fouling/cleaning series.",
        "- The publisher links a supplementary DOCX, but its external endpoint could not be retrieved in this acquisition pass; no content from that file is claimed.",
        "- Article is CC BY 4.0; retain attribution and DOI.","",
        "## 9. Reproducibility",
        "Run: python datasets/Kuwait-refinery-CDU-preheat-train-2021/validate_kuwait_cdu.py",
        "Machine summary: validation/validation-summary.json",
        "Derived-field audit: validation/derived-cp-reconciliation.csv",
        "Aggregate heat audit: validation/aggregate-energy-reconciliation.csv",
        "Source discrepancies: validation/SOURCE-DISCREPANCY-REGISTER.md",
        "Pinch bottlenecks: processed/pinch-crossing-bottlenecks.csv","",
        "**Disposition:** ACCEPTED AS A HIGH-VALUE PUBLISHED KUWAIT CDU HEN / RETROFIT CASE WITH DERIVED CP VALUES; NOT RAW HISTORIAN; NOT INDEPENDENT MEASURED-DUTY VALIDATION."
    ]
    (V/"QA-REPORT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print("Kuwait CDU QA: PASS WITH TWO DERIVED CP CORRECTIONS")
    print("Streams: 12 (8 hot + 4 crude-feed stages); exchangers: 19; Table 2 pinch bottlenecks: 6; TBP points: 16")
    print(f"Aggregate hot-side residual: {aggregate_residual:.2f} MW; unresolved Table A2 vs A3 HEN demand gap: {exchanger_to_hen_gap:.2f} MW")
    print("No historian or independent measured-duty validation is claimed.")

def read_csv_file(path):
    with path.open("r",encoding="utf-8-sig",newline="") as f: return list(csv.DictReader(f))

if __name__=="__main__": main()
