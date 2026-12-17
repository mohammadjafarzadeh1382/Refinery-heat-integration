#!/usr/bin/env python3
"""Reproducible QA for published OPSU 2026 stream, HEN and economic transcriptions."""
from __future__ import annotations
import csv, json
from pathlib import Path

BASE = Path(__file__).resolve().parent
STREAMS = BASE / "streams/published-stream-table.csv"
PROC = BASE / "processed"
F = 0.9

def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def pct(a, b):
    return 100.0 * (a - b) / b if b else None

def close(a, b, tol, label):
    if abs(a - b) > tol:
        raise AssertionError(f"{label}: {a} != {b} (tolerance {tol})")

def main():
    PROC.mkdir(parents=True, exist_ok=True)
    streams = rows(STREAMS)
    assert len(streams) == 6, f"Expected 6 Table 1 streams, found {len(streams)}"
    stream_audit = []
    for r in streams:
        m = float(r["mass_flow_t_h"])
        cp = float(r["specific_heat_kJ_kg_K"])
        ts, tt = float(r["source_Ts_C"]), float(r["source_Tt_C"])
        source_cp = float(r["source_CP_kW_K"])
        derived_cp = m * cp / 3.6
        source_q = float(r["interpreted_deltaH_kW"])
        q_from_source_cp = source_cp * abs(tt - ts)
        q_from_mass_cp = derived_cp * abs(tt - ts)
        stream_audit.append({
            "stream_id": r["stream_id"],
            "derived_CP_kW_K": round(derived_cp, 6),
            "source_CP_kW_K": source_cp,
            "CP_difference_pct": round(pct(source_cp, derived_cp), 6),
            "Q_from_source_CP_kW": round(q_from_source_cp, 6),
            "Q_from_mass_flow_Cp_kW": round(q_from_mass_cp, 6),
            "interpreted_source_Q_kW": source_q,
            "mass_flow_duty_difference_pct": round(pct(q_from_mass_cp, source_q), 6),
            "source_notation": r["source_deltaH_text"],
            "interpretation_status": r["interpretation_status"],
            "flag": "rounding_or_source_notation_review" if abs(pct(q_from_mass_cp, source_q)) > 0.5 else "within_rounding"
        })

    exchanger_audits = {}
    for table in ("published-exchanger-table-2.csv", "published-exchanger-table-3.csv"):
        out = []
        for r in rows(PROC / table):
            lm, q = float(r["LMTD_C"]), float(r["duty_kW"])
            k, area = float(r["K_kW_m2_K"]), float(r["area_m2"])
            calculated = q / (lm * k * F)
            error = abs(pct(calculated, area))
            out.append({
                "exchanger_id": r["exchanger_id"],
                "area_published_m2": area,
                "area_calculated_m2": round(calculated, 6),
                "absolute_difference_pct": round(error, 6),
                "status": "PASS" if error <= 2.0 else "REVIEW"
            })
        exchanger_audits[table] = out
        if any(x["status"] != "PASS" for x in out):
            raise AssertionError(f"Area recalculation outside 2% tolerance: {table}")

    energy = rows(PROC / "published-energy-comparison-table-4.csv")
    assert len(energy) == 2, "Expected two Table 4 indicators"
    current_cost, project_cost, reported_saving = 3555660.0, 816220.0, 2739380.0
    arithmetic_delta = (current_cost - project_cost) - reported_saving
    source_capacity = [177780.0, 40811.0, 136969.0]
    scale_hypothesis = [x / 10.0 for x in source_capacity]
    current_capacity_implied_by_cost = current_cost / 200.0
    project_capacity_implied_by_cost = project_cost / 200.0

    economic = rows(PROC / "published-economic-comparison-table-5.csv")
    assert len(economic) == 2, "Expected two Table 5 economic scenarios"
    economic_by_rate = {int(r["interest_rate_percent"]): r for r in economic}
    assert set(economic_by_rate) == {15, 21}
    table5 = []
    narrative_npv = {15: 9453314.0, 21: 6810660.0}
    for rate in (15, 21):
        r = economic_by_rate[rate]
        npv = float(r["npv_USD"])
        table5.append({
            "interest_rate_percent": rate,
            "table5_npv_USD": npv,
            "narrative_npv_USD": narrative_npv[rate],
            "npv_difference_table5_minus_narrative_USD": npv - narrative_npv[rate],
            "irr_percent": float(r["irr_percent"]),
            "discounted_payback_years": float(r["discounted_payback_years"]),
            "status": "SOURCE_INTERNAL_NPV_CONFLICT"
        })

    # Source-specific numerical checks; do not silently substitute inferred values.
    s4 = next(x for x in streams if x["stream_id"] == "4")
    close(float(s4["source_CP_kW_K"]), 423.5, 1e-9, "Stream 4 source CP")
    close(float(s4["interpreted_deltaH_kW"]), 15373.0, 1e-9, "Stream 4 interpreted duty")
    close(current_cost - project_cost, 2739440.0, 1e-9, "Table 4 cost subtraction")
    close(arithmetic_delta, 60.0, 1e-9, "Table 4 unreconciled saving")

    report = {
        "dataset_class": "published_industrial_case_table_transcription",
        "case_classification": "oil_field_preparation_and_stabilization_not_petroleum_refinery",
        "source_doi": "10.3390/en19030685",
        "source_data_availability": "supporting_data_available_from_corresponding_author_on_request",
        "table_counts": {"table1_streams": len(streams), "table2_exchanger_entries": len(rows(PROC / "published-exchanger-table-2.csv")),
                         "table3_evolved_network_entries": len(rows(PROC / "published-exchanger-table-3.csv")),
                         "table4_indicators": len(energy), "table5_economic_scenarios": len(economic)},
        "stream_audit": stream_audit,
        "exchanger_area_audits": exchanger_audits,
        "table4": {
            "source_hot_utility_capacity_kW": source_capacity,
            "possible_scale_normalized_capacity_kW": scale_hypothesis,
            "scale_factor_hypothesis": 10,
            "current_capacity_implied_by_annual_cost_kW_at_200_USD_per_kW_year": current_capacity_implied_by_cost,
            "project_capacity_implied_by_annual_cost_kW_at_200_USD_per_kW_year": project_capacity_implied_by_cost,
            "cost_difference_USD": current_cost - project_cost,
            "reported_saving_USD": reported_saving,
            "arithmetic_difference_USD": arithmetic_delta,
            "status": "SOURCE_REVIEW_REQUIRED; source values preserved unchanged"
        },
        "reported_hot_utility_targets_kW": {
            "problem_statement": 4074,
            "results_section": 4076,
            "conclusion": 4076.1,
            "table4_divide_by_10_hypothesis": 4081.1,
            "status": "INTERNAL_SOURCE_CONFLICT"
        },
        "table5_economic_audit": table5,
        "source_issues": [
            "Table 1 stream 4 duty is printed as 15.373; 15373 kW is supported by CP times temperature change but needs author/workbook confirmation.",
            "Table 4 hot-utility capacities appear ten times the loads implied by annual cost rows and USD 200 per kW-year.",
            "Table 4 current minus project annual costs equal USD 2739440, differing from printed saving USD 2739380 by USD 60.",
            "Hot utility target appears as 4074 kW in problem statement, 4076 kW in results, 4076.1 kW in conclusion and 4081.1 kW under the Table 4 divide-by-ten hypothesis.",
            "Table 5 is transcribed from the publisher's article HTML text; confirm against the source PDF/table image before treating as high-precision economic ground truth.",
            "Narrative NPV values differ from Table 5: at 15%, USD 9453314 versus USD 9458333; at 21%, USD 6810660 versus USD 6814714.",
            "The article's Table 5 economic values and narrative NPV values are preserved separately; no value is silently selected as correct."
        ],
        "disposition": "PUBLISHED STREAM-LEVEL HEN AND ECONOMIC LITERATURE CASE WITH INTERNAL SOURCE CONFLICTS; NOT RAW HISTORIAN OR FOULING TIME SERIES"
    }
    (PROC / "computed-audit.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    lines = [
        "# OPSU 2026 automated transcription QA", "",
        "- Six published streams checked; CP independently derived as mass flow × Cp / 3.6.",
        "- Table 2 and Table 3 areas recalculated using A = Q / (LMTD × K × 0.9).",
        "- All published exchanger areas are within 2% of recalculated values.",
        "- Table 1 stream 4 source notation and Table 4/5 internal conflicts remain explicitly flagged.",
        "", "## Stream CP and duty review", "",
        "| Stream | Derived CP | Source CP | Duty from mass-flow Cp | Source duty |",
        "|---:|---:|---:|---:|---:|"
    ]
    for x in stream_audit:
        lines.append(f"| {x['stream_id']} | {x['derived_CP_kW_K']} | {x['source_CP_kW_K']} | {x['Q_from_mass_flow_Cp_kW']} | {x['interpreted_source_Q_kW']} |")
    lines += ["", "## Table 4 review", "",
              f"- Annual cost subtraction: USD {current_cost-project_cost:,.0f}.",
              f"- Printed saving: USD {reported_saving:,.0f}.",
              f"- Unreconciled difference: USD {arithmetic_delta:,.0f}.",
              "- A factor-of-ten correction is only a hypothesis; source magnitudes are unchanged in the transcription.",
              "", "## Table 5 economic review", "",
              "| Interest rate | Table 5 NPV (USD) | Narrative NPV (USD) | Difference (USD) | IRR (%) | DPP (years) |",
              "|---:|---:|---:|---:|---:|---:|"]
    for x in table5:
        lines.append(f"| {x['interest_rate_percent']} | {x['table5_npv_USD']:,.0f} | {x['narrative_npv_USD']:,.0f} | {x['npv_difference_table5_minus_narrative_USD']:,.0f} | {x['irr_percent']:g} | {x['discounted_payback_years']:g} |")
    lines += ["", "## Disposition", "",
              "Automated stream and exchanger arithmetic checks completed. Economic source conflicts remain open and are not repaired by inference. This is a published literature case, not raw historian data."]
    (PROC / "AUTOMATED-QA.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("OPSU 2026 automated QA PASS")
    print("Six streams reconciled; Table 2/3 areas within 2%")
    print("Table 4 and Table 5 conflicts retained as source review flags")

if __name__ == "__main__":
    main()
