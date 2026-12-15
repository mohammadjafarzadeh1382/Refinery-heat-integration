#!/usr/bin/env python3
"""Deterministic QA for the published Canadian FCC refinery Pinch case.

Run from repository root:
    python datasets/Canadian-FCC-refinery-2012/validate_canadian_fcc.py

Standard library only. Source transcriptions are treated as immutable. Known
source-label and rounding differences are printed as REVIEW, not rewritten.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROCESSED = ROOT / "processed"
VALIDATION = ROOT / "validation"

def read_rows(path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def close(actual, expected, tolerance, message):
    if abs(actual - expected) > tolerance:
        raise AssertionError(f"{message}: got {actual}; expected {expected}; tolerance {tolerance}")

def num(row, key):
    value = row.get(key, "")
    return float(value) if value.strip() else 0.0

TABLE1_FIELDS = [
    "equipment_id", "equipment_service", "duty_MW", "hot_stream_name",
    "hot_supply_C", "hot_target_C", "cold_stream_name", "cold_supply_C",
    "cold_target_C", "hot_side_class", "cold_side_class",
    "process_or_utility", "source_table",
]

EXPECTED_TABLE1 = [
    ("E1A","Mixed Feed Preheater A","11.46","Bottom Pumparound","343","281","Hot Feed","182","274","process","process","process_to_process","Table 1"),
    ("E1B","Mixed Feed Preheater B","11.28","Bottom Pumparound","343","281","Tank Feed","125","274","process","process","process_to_process","Table 1"),
    ("H1","Feed Heater","20.34","Fired Heater","427","427","Mixed Feed","274","360","utility","process","hot_utility","Table 1"),
    ("E2","17 barg Steam Generator","16.88","Bottom Pumparound","281","232","17 barg Steam Generator","152","208","process","utility","process_to_utility","Table 1"),
    ("E3","Slurry Product Cooler","1.82","Slurry Product","343","121","Air","43","43","process","utility","process_to_utility","Table 1"),
    ("E4","Heavy Cycle Oil Cooler","1.23","Heavy Cycle Oil","263","49","Cooling Water","27","27","process","utility","process_to_utility","Table 1"),
    ("E5","Tank Feed Preheater 1","2.05","Light Cycle Oil","202","97","Tank Feed","51","76","process","process","process_to_process","Table 1"),
    ("E6","Light Cycle Oil Cooler","1.23","Light Cycle Oil","97","49","Cooling Water","27","27","process","utility","process_to_utility","Table 1"),
    ("E7","Tank Feed Preheater 2","4.04","Mid Pumparound","254","193","Tank Feed","76","125","process","process","process_to_process","Table 1"),
    ("E8","Boiler Feed Water Preheater 1","0.80","Mid Pumparound","193","179","Boiler Feed Water","107","154","process","utility","process_to_utility","Table 1"),
    ("E9","Mid Pumparound Cooler","5.77","Mid Pumparound","179","77","Cooling Water","27","27","process","utility","process_to_utility","Table 1"),
    ("E10","Boiler Feed Water Preheater 2","0.75","Top Pumparound","163","157","Boiler Feed Water","107","150","process","utility","process_to_utility","Table 1"),
    ("E11","Mid Pumparound Cooler","14.04","Top Pumparound","157","49","Cooling Water","27","27","process","utility","process_to_utility","Table 1"),
    ("E12","Tower Overhead Cooler 1","18.17","Tower Overhead","111","60","Air","43","43","process","utility","process_to_utility","Table 1"),
    ("E13","Tower Overhead Cooler 2","5.25","Tower Overhead","60","37","Cooling Water","27","27","process","utility","process_to_utility","Table 1"),
]

def main():
    header, services = read_rows(PROCESSED / "exchanger-services.csv")
    require(header == TABLE1_FIELDS, f"Unexpected Table 1 schema: {header}")
    actual = [tuple(row[k] for k in TABLE1_FIELDS) for row in services]
    require(actual == EXPECTED_TABLE1, "Table 1 transcription differs from the archived source-reviewed rows")
    require(len(services) == 15, f"Expected 15 Table 1 rows, got {len(services)}")

    operating_header, operating = read_rows(PROCESSED / "operating-and-economic-inputs.csv")
    require(operating_header == ["parameter", "value", "unit", "source"], "Unexpected operating input schema")
    operating_map = {r["parameter"]: (r["value"], r["unit"]) for r in operating}
    expected_operating = {
        "FCC_unit_feed_capacity": ("35000","BPD"),
        "furnace_efficiency": ("85","percent"),
        "on_stream_factor": ("96","percent"),
        "on_stream_hours": ("8400","hours_per_year"),
        "fuel_cost": ("5.00","CAD_per_GJ"),
        "17_barg_steam_generation_cost": ("5.20","CAD_per_GJ"),
        "process_DTmin": ("30","degC"),
        "17_barg_steam_DTmin": ("10","degC"),
        "cooling_water_DTmin": ("10","degC"),
        "air_cooling_DTmin": ("15","degC"),
    }
    require(operating_map == expected_operating, "Operating/economic inputs do not match the reviewed source set")

    _, targets = read_rows(PROCESSED / "utility-targets.csv")
    target_map = {r["utility_id"]: r for r in targets}
    require(set(target_map) == {"Fired Heater","17 barg Steam Generation","Air Cooling","Cooling Water"},
            "Table 4 utility inventory mismatch")
    expected_targets = {
        "Fired Heater": (20.3,11.1,9.2),
        "17 barg Steam Generation": (18.4,18.4,0.0),
        "Air Cooling": (20.0,32.0,-12.0),
        "Cooling Water": (27.5,6.3,21.3),
    }
    for utility, expected in expected_targets.items():
        row = target_map[utility]
        for key, value in zip(("existing_duty_MW","target_duty_MW","scope_MW"), expected):
            close(float(row[key]), value, 1e-12, f"Table 4 {utility}/{key}")

    _, dtmin = read_rows(PROCESSED / "deltaTmin-assumptions.csv")
    dtmin_map = {r["pair_type"]: r for r in dtmin}
    require(len(dtmin) == 4, "Expected four Table 3 DeltaTmin classes")
    require({k: (v["typical_range_C"],v["selected_deltaTmin_C"]) for k,v in dtmin_map.items()} == {
        "process_process":("30-40","30"),
        "process_steam":("10-20","10"),
        "process_cooling_water":("10-20","10"),
        "process_cooling_air":("15-25","15"),
    }, "Table 3 assumptions differ from the source-reviewed values")

    _, utility_data = read_rows(PROCESSED / "utility-data-summary.csv")
    require(len(utility_data) == 5, "Expected five Table 2 temperature/enthalpy segments")
    utility_by_id = {}
    for row in utility_data:
        utility_by_id.setdefault(row["utility_id"], []).append(row)
    require(len(utility_by_id["17 barg Steam Generation"]) == 2, "Steam sensible/latent segments must remain separate")
    close(float(utility_by_id["17 barg Steam Generation"][0]["delta_h_kJ_per_kg"]), 441, 1e-12, "Steam sensible enthalpy change")
    close(float(utility_by_id["17 barg Steam Generation"][1]["delta_h_kJ_per_kg"]), 1912, 1e-12, "Steam latent enthalpy change")
    close(float(utility_by_id["Fired Heater"][0]["marginal_cost_CAD_per_MW_year"]), 178000, 1e-12, "Furnace marginal cost")
    close(float(utility_by_id["17 barg Steam Generation"][0]["marginal_cost_CAD_per_MW_year"]), -157000, 1e-12, "Steam-generation marginal cost")

    _, target_summary = read_rows(PROCESSED / "target-summary.csv")
    require(len(target_summary) == 6, "Expected six Table 4 target-summary rows")
    target_summary_map = {r["target_id"]: r for r in target_summary}
    expected_summary = {
        "HOT_TOTAL": ("20.3","11.1","9.2",""),
        "COLD_TOTAL": ("65.9","56.7","9.2",""),
        "FURNACE": ("20.3","11.1","9.2","1641000"),
        "STEAM": ("18.4","18.4","0.0","0"),
        "AIR": ("20.0","32.0","-12.0","0"),
        "COOLING_WATER": ("27.5","6.3","21.3","0"),
    }
    for key, expected in expected_summary.items():
        row = target_summary_map[key]
        actual_values = (row["existing_duty_MW"],row["target_duty_MW"],row["source_scope_MW"],row["savings_CAD_per_year"])
        require(actual_values == expected, f"Table 4 target summary mismatch for {key}")

    _, cross = read_rows(PROCESSED / "cross-pinch-summary.csv")
    require(len(cross) == 15, "Expected 15 Table 5 equipment rows")
    expected_cross = {
        "E1A":("Mixed Feed Preheater A","Bottom Pumparound","Hot Feed","","",""),
        "E1B":("Mixed Feed Preheater B","Bottom Pumparound","Tank Feed","","0.66",""),
        "H1":("Feed Heater","Fired Heater","Mixed Feed","9.2","",""),
        "E2":("17 barg Steam Generator","Bottom Pumparound","17 barg Steam Generator","","0.04",""),
        "E3":("Slurry Product Cooler","Slurry Product","Air","","1.5",""),
        "E4":("Heavy Cycle Oil Cooler","Heavy Cycle Oil","Cooling Water","","0.57","1.2"),
        "E5":("Tank Feed Preheater 1","Light Cycle Oil","Tank Feed","","0.76",""),
        "E6":("Light Cycle Oil Cooler","Light Cycle Oil","Cooling Feed","","","1.0"),
        "E7":("Tank Feed Preheater 2","Mid Pumparound","Tank Feed","","4.0",""),
        "E8":("Boiler Feed Water Preheater 1","Mid Pumparound","Boiler Feed Water","","0.78",""),
        "E9":("Mid Pumparound Cooler","Mid Pumparound","Cooling Water","","0.91","5.8"),
        "E10":("Boiler Feed Water Preheater 2","Top Pumparound","Boiler Feed Water","","",""),
        "E11":("Top Pumparound Cooler","Top Pumparound","Cooling Water","","","12.9"),
        "E12":("Tower Overhead Cooler 1","Tower Overhead","Air","","",""),
        "E13":("Tower Overhead Cooler 2","Tower Overhead","Cooling Water","","","0.46"),
    }
    require({r["equipment_id"] for r in cross} == set(expected_cross), "Table 5 equipment ID inventory mismatch")
    for row in cross:
        expected = expected_cross[row["equipment_id"]]
        actual = (row["equipment_name"],row["hot_stream"],row["cold_stream"],row["process_pinch_MW"],row["steam_pinch_MW"],row["air_pinch_MW"])
        require(actual == expected, f"Table 5 source transcription mismatch for {row['equipment_id']}")
    pinch_sums = {
        "process_pinch_MW": sum(num(r,"process_pinch_MW") for r in cross),
        "steam_pinch_MW": sum(num(r,"steam_pinch_MW") for r in cross),
        "air_pinch_MW": sum(num(r,"air_pinch_MW") for r in cross),
    }
    close(pinch_sums["process_pinch_MW"], 9.20, 1e-9, "Process pinch row sum")
    close(pinch_sums["steam_pinch_MW"], 9.22, 1e-9, "Steam pinch row sum")
    close(pinch_sums["air_pinch_MW"], 21.36, 1e-9, "Air pinch row sum")

    _, utility_audit = read_rows(VALIDATION / "utility-reconciliation.csv")
    audit_map = {r["utility_id"]: r for r in utility_audit}
    utility_sums = {
        "Fired Heater": sum(float(r["duty_MW"]) for r in services if r["process_or_utility"] == "hot_utility"),
        "17 barg Steam Generation": sum(float(r["duty_MW"]) for r in services if r["equipment_id"] in {"E2","E8","E10"}),
        "Air Cooling": sum(float(r["duty_MW"]) for r in services if r["cold_stream_name"] == "Air"),
        "Cooling Water": sum(float(r["duty_MW"]) for r in services if r["cold_stream_name"] == "Cooling Water"),
    }
    for utility, calculated in utility_sums.items():
        close(float(audit_map[utility]["calculated_existing_duty_MW"]), calculated, 1e-9,
              f"Archived utility calculation {utility}")
        close(float(audit_map[utility]["table4_existing_duty_MW"]), expected_targets[utility][0], 1e-9,
              f"Archived Table 4 comparison {utility}")
        close(float(audit_map[utility]["calculated_minus_table4_MW"]), calculated-expected_targets[utility][0], 1e-9,
              f"Archived utility residual {utility}")
    total_cold = utility_sums["17 barg Steam Generation"] + utility_sums["Air Cooling"] + utility_sums["Cooling Water"]
    close(total_cold, 65.94, 1e-9, "Total cold utility sum")
    p2p = sum(float(r["duty_MW"]) for r in services if r["process_or_utility"] == "process_to_process")
    close(p2p, 28.83, 1e-9, "Process-to-process duty sum")
    close(sum(float(r["duty_MW"]) for r in services), 115.11, 1e-9, "All Table 1 service duty sum")
    close(float(services[0]["duty_MW"])+float(services[1]["duty_MW"]), 22.74, 1e-9, "Split-feed E1A plus E1B")

    _, scope_audit = read_rows(VALIDATION / "target-scope-audit.csv")
    scope_map = {r["scope_id"]: r for r in scope_audit}
    close(float(scope_map["Cooling Water"]["calculated_existing_minus_target_MW"]), 21.2, 1e-9, "Cooling-water endpoint calculation")
    close(float(scope_map["Cooling Water"]["source_scope_minus_calculated_MW"]), 0.1, 1e-9, "Cooling-water source discrepancy")

    _, cross_audit = read_rows(VALIDATION / "cross-pinch-reconciliation.csv")
    cross_audit_map = {r["pinch_column"]: r for r in cross_audit}
    for key, expected in pinch_sums.items():
        close(float(cross_audit_map[key]["calculated_row_sum_MW"]), expected, 1e-9, f"Cross-pinch archived sum {key}")

    _, retrofit = read_rows(PROCESSED / "retrofit-projects.csv")
    require(len(retrofit) == 3, "Expected selected total and two retrofit projects")
    projects = {r["project_id"]: r for r in retrofit}
    close(float(projects["PROJECT_1"]["total_energy_recovery_MW"]), 5.64, 1e-9, "Project 1 recovery")
    close(float(projects["PROJECT_2"]["total_energy_recovery_MW"]), 0.91, 1e-9, "Project 2 recovery")
    close(float(projects["SELECTED_TOTAL"]["total_energy_recovery_MW"]), 6.55, 1e-9, "Selected total recovery")
    close(float(projects["PROJECT_1"]["annual_saving_CAD"])+float(projects["PROJECT_2"]["annual_saving_CAD"]), 1077000, 1e-9,
          "Project annual saving sum")

    _, savings = read_rows(VALIDATION / "energy-savings-reproduction.csv")
    savings_map = {r["check_id"]: r for r in savings}
    close(float(savings_map["ANNUAL_FUEL_SAVING"]["calculated_CAD_per_year"]), 1636517.65, 0.01, "Annual fuel-saving reproduction")
    close(float(savings_map["ANNUAL_COST_RATE"]["calculated_CAD_per_year"]), 1637600.0, 0.01, "Annual utility-cost reproduction")
    close(float(savings_map["ON_STREAM_HOURS"]["calculated_CAD_per_year"]), 8409.6, 1e-9, "Annual on-stream hour reproduction")

    _, conflicts = read_rows(VALIDATION / "source-label-conflicts.csv")
    require({r["conflict_id"] for r in conflicts} == {"LABEL-01","LABEL-02","LABEL-03"},
            "Source-label conflict register incomplete")
    require("Cooling Feed" in next(r for r in cross if r["equipment_id"] == "E6")["cold_stream"],
            "Table 5 E6 source literal must be retained")
    require(next(r for r in services if r["equipment_id"] == "E11")["equipment_service"] == "Mid Pumparound Cooler",
            "Table 1 E11 source literal must be retained")
    require(next(r for r in cross if r["equipment_id"] == "E11")["equipment_name"] == "Top Pumparound Cooler",
            "Table 5 E11 source literal must be retained")

    print("PASS: all 15 Table 1 equipment-service rows exactly match the archived source-reviewed rows")
    print("PASS: operating/economic inputs, Table 2 utility segments and Table 3 DeltaTmin assumptions")
    print("PASS: all Table 4 utility targets and all 15 Table 5 cross-pinch source rows")
    print("PASS: target summary and archived annual-savings/on-stream calculations")
    print(f"PASS: Table 1 utility aggregation and process-match checks; total cold utility = {total_cold:.2f} MW")
    print(f"PASS: process-to-process duties = {p2p:.2f} MW; split-feed E1A+E1B = 22.74 MW")
    print("PASS: Table 4 target-scope and Table 5 cross-pinch audit files agree with deterministic calculations")
    print("PASS: selected retrofit energy and annual-saving totals")
    print("REVIEW: steam/air cross-pinch rounded row sums = 9.22/21.36 MW vs source totals 9.2/21.3 MW")
    print("REVIEW: cooling-water Table 4 scope = 21.3 MW vs 27.5 - 6.3 = 21.2 MW")
    print("REVIEW: source label conflicts for E11, E6 and Project 2 E1/E2 are retained")
    print("REVIEW: rounded annual saving and on-stream-hour values differ slightly on recalculation")
    print("LIMITATION: no mCp/flow/property basis or raw Historian; this is not full independent Pinch or fouling validation")

if __name__ == "__main__":
    main()
