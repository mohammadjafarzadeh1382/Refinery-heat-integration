#!/usr/bin/env python3
"""Deterministic QA for the 6H1C crude preheat-train literature case.

Run from repository root:
    python datasets/Crude-preheat-train-6H1C-literature-case/validate_crude_preheat.py

Standard library only. Source transcriptions are preserved verbatim. Expected
source arithmetic discrepancies and negative utility duties are reported as
REVIEW, not silently corrected or treated as a failed transcription.
"""
from __future__ import annotations

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROCESSED = ROOT / "processed"
VALIDATION = ROOT / "validation"

HRATS = ["Existing"] + [str(v) for v in range(2, 31, 2)]
EXPECTED_STREAMS = {
    "H1": ("Kerosene", "hot", 180.0, 79.6, 59.8, "E6", 6000.0, "C1", 2970.0, 280.0, 0.4922, 30.0),
    "H2": ("LGO", "hot", 270.0, 138.88, 114.4, "E3", 15000.0, "C2", 11312.0, 800.0, 0.4778, 40.0),
    "H3": ("HGO", "hot", 350.0, 128.11, 33.8, "E4", 7500.0, "C3", 3316.0, 280.0, 0.4389, 30.0),
    "H4": ("ATB", "hot", 380.0, 228.90, 145.6, "E1", 22000.0, "C4", 26048.0, 1360.0, 0.4704, 50.0),
    "H5": ("Naphtha", "hot", 150.0, 115.04, 657.8, "E5", 23000.0, "C5", 9890.0, 1480.0, 0.5615, 100.0),
    "H6": ("BPA", "hot", 290.0, 190.0, 384.8, "E2", 38480.0, "", 0.0, 2760.0, 0.4922, None),
}
EXPECTED_CP_DT = {
    "H1": 6003.920,
    "H2": 15000.128,
    "H3": 7499.882,
    "H4": 22000.160,
    "H5": 22996.688,
    "H6": 38480.000,
}
EXPECTED_PROCESS_RESIDUALS = {
    (4, "10"): 4,
    (4, "12"): 4,
    (4, "14"): 4,
    (5, "12"): -100,
}
EXPECTED_UTILITY_RESIDUALS = {
    (1, "2"): -2,
}
EXPECTED_NEGATIVE_UTILITY_POINTS = {
    (2, "2"), (2, "4"), (2, "6"), (2, "8"),
    (4, "2"), (4, "4"), (4, "6"), (4, "8"),
}
EXPECTED_PATH_OPTIONS = {
    1: "D;E",
    2: "A;B;C",
    3: "A;B;J;K",
    4: "A;B;C;D;E",
    5: "A;F;B;C;D;E",
}
EXPECTED_PATHS = {
    "A": "H -> E6 -> C1",
    "B": "H -> E5 -> C5",
    "C": "H -> E4 -> C3",
    "D": "H -> E3 -> C2",
    "E": "H -> E1 -> C4",
    "F": "C2 -> E3 -> E6 -> C1",
    "G": "C2 -> E3 -> E5 -> C5",
    "H": "C3 -> E4 -> E6 -> C1",
    "I": "C3 -> E4 -> E5 -> C5",
    "J": "C4 -> E1 -> E6 -> C1",
    "K": "C4 -> E1 -> E5 -> C5",
}

def read_rows(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        require(reader.fieldnames is not None, f"CSV has no header: {path.name}")
        return reader.fieldnames, list(reader)

def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)

def close(actual: float, expected: float, tolerance: float, message: str) -> None:
    if not math.isfinite(actual) or abs(actual - expected) > tolerance:
        raise AssertionError(
            f"{message}: got {actual}; expected {expected}; tolerance {tolerance}"
        )

def number(row: dict, key: str, *, blank: float | None = None) -> float:
    raw = row.get(key, "")
    if raw is None or raw.strip() == "":
        if blank is not None:
            return blank
        raise AssertionError(f"Missing numeric value {key} in row {row}")
    return float(raw)

def main() -> None:
    # Base stream inventory and source values.
    stream_header, streams = read_rows(PROCESSED / "streams.csv")
    require(len(streams) == 7, f"Expected 7 streams, got {len(streams)}")
    stream_map = {r["stream_id"]: r for r in streams}
    require(set(stream_map) == set(EXPECTED_STREAMS) | {"C1"}, "Base stream IDs mismatch")
    for sid, expected in EXPECTED_STREAMS.items():
        row = stream_map[sid]
        fluid, side, tin, tout_process, cp, exchanger, q, cooler, qc, area, h, cooler_out = expected
        require(row["fluid"] == fluid and row["side"] == side, f"{sid}: fluid/side mismatch")
        for key, value in (
            ("supply_temperature_C", tin),
            ("target_temperature_C", tout_process),
            ("heat_capacity_flow_kW_per_K", cp),
            ("exchanger_duty_kW", q),
            ("cooler_duty_kW", qc),
            ("area_m2", area),
            ("shell_side_h_kW_m2_K", h),
        ):
            close(number(row, key, blank=0.0 if key == "cooler_duty_kW" else None), value, 1e-10, f"{sid}/{key}")
        require(row["process_exchanger"] == exchanger, f"{sid}: exchanger assignment mismatch")
        require(row["post_exchanger_cooler"] == cooler, f"{sid}: cooler assignment mismatch")
        if cooler_out is None:
            require(row["post_exchanger_cooler_target_temperature_C"].strip() == "", f"{sid}: unexpected cooler outlet")
        else:
            close(number(row, "post_exchanger_cooler_target_temperature_C"), cooler_out, 1e-10,
                  f"{sid}/post-cooler target")
    crude = stream_map["C1"]
    require(crude["fluid"] == "Crude" and crude["side"] == "cold", "Cold crude stream identity mismatch")
    close(number(crude, "supply_temperature_C"), 20.0, 1e-10, "Crude inlet")
    close(number(crude, "target_temperature_C"), 390.0, 1e-10, "Crude final target")
    close(number(crude, "heat_capacity_flow_kW_per_K"), 520.0, 1e-10, "Crude CP")
    close(number(crude, "exchanger_duty_kW"), 111980.0, 1e-10, "Crude process recovery")
    close(number(crude, "cooler_duty_kW"), 80418.0, 1e-10, "Crude heater duty")

    process_duties = sum(number(stream_map[sid], "exchanger_duty_kW") for sid in EXPECTED_STREAMS)
    cooler_duties = sum(number(stream_map[sid], "cooler_duty_kW", blank=0.0) for sid in EXPECTED_STREAMS)
    total_area = sum(number(stream_map[sid], "area_m2") for sid in EXPECTED_STREAMS)
    close(process_duties, 111980.0, 1e-9, "Process duty total")
    close(cooler_duties, 53536.0, 1e-9, "Cooler duty total")
    close(total_area, 6960.0, 1e-9, "Existing exchanger area total")
    close(process_duties + 80418.0, 192398.0, 1e-9, "Reported process recovery plus heater")
    crude_load = 520.0 * (390.0 - 20.0)
    close(crude_load, 192400.0, 1e-9, "Crude CP times total temperature rise")
    close((process_duties + 80418.0) - crude_load, -2.0, 1e-9, "Source heat-balance residual")

    # CP x delta-T audit.
    _, energy_audit = read_rows(VALIDATION / "energy-balance-check.csv")
    require(len(energy_audit) == 8, "Expected six hot-side CP-deltaT checks plus two aggregate checks")
    for sid, expected_calc in EXPECTED_CP_DT.items():
        row = next(r for r in energy_audit if r["stream_or_match"].startswith(sid + " "))
        calc = number(row, "calculated_CP_deltaT_kW")
        close(calc, expected_calc, 1e-9, f"{sid} CP-deltaT")
        source_q = number(stream_map[sid], "exchanger_duty_kW")
        close(number(row, "source_duty_kW"), source_q, 1e-9, f"{sid} source duty in QA")
        close(number(row, "residual_calc_minus_source_kW"), calc - source_q, 1e-9, f"{sid} QA residual")
    close(number(next(r for r in energy_audit if r["stream_or_match"] == "Crude process recovery total"),
                 "calculated_CP_deltaT_kW"), 111980.778, 0.001, "Aggregate process CP-deltaT")
    close(number(next(r for r in energy_audit if r["stream_or_match"] == "Crude feed total to HEN outlet"),
                 "calculated_CP_deltaT_kW"), 192398.0, 0.001, "Aggregate crude energy balance")

    # Sequential crude heating endpoints are reconstructed from cumulative duty / CP.
    _, segments = read_rows(PROCESSED / "crude-feed-heating-segments.csv")
    require(len(segments) == 7, "Expected seven crude feed heating segments")
    running_t = 20.0
    for i, row in enumerate(segments, start=1):
        require(int(row["segment_order"]) == i, f"Crude segment order mismatch at {i}")
        close(number(row, "CP_kW_per_C"), 520.0, 1e-10, f"Segment {i} CP")
        running_t += number(row, "heat_duty_kW") / 520.0
        close(number(row, "cumulative_duty_calculated_out_C"), running_t, 1e-7,
              f"Segment {i} cumulative calculated outlet")
        close(number(row, "reported_minus_calculated_C"),
              number(row, "reported_crude_out_C") - running_t, 1e-7,
              f"Segment {i} endpoint residual")
    close(running_t, 389.99615384615385, 1e-7, "Final cumulative crude temperature")

    # Base utilities and economic source labels.
    _, utilities = read_rows(PROCESSED / "utilities.csv")
    require(len(utilities) == 6, "Expected heater plus five coolers")
    utility_map = {r["utility_id"]: r for r in utilities}
    require(set(utility_map) == {"Hot utility H", "Cooler C1", "Cooler C2", "Cooler C3", "Cooler C4", "Cooler C5"},
            "Base utility IDs mismatch")
    close(sum(number(r, "duty_kW") for r in utilities), 133954.0, 1e-9, "Total base utility duty")

    # 2008 stream flow/property lineage and numeric CP reproduction.
    _, basis = read_rows(PROCESSED / "panjeshahi-2008-stream-operating-basis.csv")
    require(len(basis) == 7, "Expected seven 2008 source streams")
    basis_map = {r["stream_name"]: r for r in basis}
    require(set(basis_map) == {"Kerosene", "LGO", "HGO", "ATB", "Naphtha", "BPA", "Crude"},
            "2008 source stream names mismatch")
    for name, row in basis_map.items():
        cp_calc = number(row, "flow_kg_per_s") * number(row, "Cp_J_per_kg_K") / 1000.0
        close(cp_calc, number(row, "calculated_CP_kW_per_K"), 1e-10, f"2008 {name} CP formula")
        close(cp_calc, number(stream_map["C1" if name == "Crude" else
                              next(s for s in EXPECTED_STREAMS if stream_map[s]["fluid"] == name)],
                              "heat_capacity_flow_kW_per_K"), 1e-10, f"2008 {name} vs 2022 CP")

    # Numeric crosswalk: no formulas or units embedded in numeric cells.
    _, crosswalk = read_rows(PROCESSED / "source-lineage-crosswalk.csv")
    require(len(crosswalk) == 7, "Expected seven source-lineage crosswalk rows")
    expected_h_differences = {
        "Kerosene": 0.0, "LGO": 0.0, "HGO": -0.9,
        "ATB": -0.3, "Naphtha": 0.0, "BPA": 59.6, "Crude": 0.0,
    }
    cross_map = {r["fluid"]: r for r in crosswalk}
    for fluid, delta in expected_h_differences.items():
        row = cross_map[fluid]
        close(number(row, "2022_h_converted_W_per_m2_K") - number(row, "2008_existing_h_W_per_m2_K"),
              delta, 1e-9, f"{fluid} h crosswalk difference")
        close(number(row, "h_difference_2022_minus_2008_W_per_m2_K"), delta, 1e-9,
              f"{fluid} stored h crosswalk difference")
        if fluid != "Crude":
            close(number(row, "area_2022_m2"), number(row, "area_2008_m2"), 1e-9,
                  f"{fluid} area crosswalk")
            close(number(row, "Q_2022_kW"), number(stream_map[next(s for s in EXPECTED_STREAMS if stream_map[s]["fluid"] == fluid)],
                                                 "exchanger_duty_kW"), 1e-9, f"{fluid} Q crosswalk")
            close(number(row, "CP_2022_kW_per_K"), number(row, "CP_2008_derived_kW_per_K"),
                  1e-9, f"{fluid} CP crosswalk")
    require(cross_map["BPA"]["assessment"] == "REVIEW_MATERIAL_H_MISMATCH",
            "BPA h discrepancy must remain explicitly flagged")
    require(cross_map["Crude"]["HTC_side"] == "tube", "Crude HTC side must be tube")

    # Utility paths and combined path options.
    _, paths = read_rows(PROCESSED / "utility-paths.csv")
    require(len(paths) == 11, "Expected eleven utility paths")
    require({r["path_name"]: r["path_description"] for r in paths} == EXPECTED_PATHS,
            "Utility path descriptions do not match Table 3")
    _, options = read_rows(PROCESSED / "combined-path-options.csv")
    require(len(options) == 5, "Expected five combined utility path options")
    option_map = {int(r["option"]): r for r in options}
    for opt, combined in EXPECTED_PATH_OPTIONS.items():
        require(option_map[opt]["combined_paths"] == combined, f"Combined path option {opt} mismatch")
    require(option_map[5]["combined_paths"] == "A;F;B;C;D;E",
            "Option 5 must retain all six paths A,F,B,C,D,E")

    # Appendix A: 80 process-exchanger rows.
    _, process_rows = read_rows(PROCESSED / "process-exchanger-hrat-results.csv")
    require(len(process_rows) == 80, f"Expected 80 Table A1-A5 rows, got {len(process_rows)}")
    require({int(r["option"]) for r in process_rows} == {1, 2, 3, 4, 5}, "Process appendix option set mismatch")
    process_sums = {}
    for opt in range(1, 6):
        rows = [r for r in process_rows if int(r["option"]) == opt]
        require(len(rows) == 16, f"Option {opt} process rows != 16")
        require([r["hrat_C"] for r in rows] == HRATS, f"Option {opt} process HRAT sequence mismatch")
        require(all(r["source_table"] == f"Table A{opt}" for r in rows),
                f"Option {opt} process source table label mismatch")
        for row in rows:
            sum_q = sum(number(row, f"Q_E{i}_kW") for i in range(1, 7))
            total = number(row, "reported_total_kW")
            key = (opt, row["hrat_C"])
            residual = round(sum_q - total, 6)
            process_sums[key] = (sum_q, total, residual)

    expected_process_residuals = {
        (4, "10"): 4.0, (4, "12"): 4.0, (4, "14"): 4.0, (5, "12"): -100.0
    }
    for key, (_, _, residual) in process_sums.items():
        expected = expected_process_residuals.get(key, 0.0)
        close(residual, expected, 1e-9, f"Process appendix residual {key}")
    _, process_audit = read_rows(VALIDATION / "process-hrat-total-reconciliation.csv")
    require(len(process_audit) == 80, "Process HRAT audit must contain 80 rows")
    process_audit_map = {(int(r["option"]), r["hrat_C"]): r for r in process_audit}
    for key, (sum_q, total, residual) in process_sums.items():
        audit = process_audit_map[key]
        close(number(audit, "calculated_sum_kW"), sum_q, 1e-9, f"Stored process audit sum {key}")
        close(number(audit, "reported_total_kW"), total, 1e-9, f"Stored process audit source total {key}")
        close(number(audit, "residual_kW"), residual, 1e-9, f"Stored process audit residual {key}")
        expected_status = "REVIEW" if key in expected_process_residuals else "PASS_OR_ROUNDING"
        require(audit["status"] == expected_status, f"Stored process audit status {key}")

    # Appendix B: 80 utility rows and negative utility flags.
    _, utility_rows = read_rows(PROCESSED / "utility-hrat-results.csv")
    require(len(utility_rows) == 80, f"Expected 80 Table A6-A10 rows, got {len(utility_rows)}")
    require({int(r["option"]) for r in utility_rows} == {1, 2, 3, 4, 5}, "Utility appendix option set mismatch")
    utility_sums = {}
    negative_points = set()
    for opt in range(1, 6):
        rows = [r for r in utility_rows if int(r["option"]) == opt]
        require(len(rows) == 16, f"Option {opt} utility rows != 16")
        require([r["hrat_C"] for r in rows] == HRATS, f"Option {opt} utility HRAT sequence mismatch")
        require(all(r["source_table"] == f"Table A{opt+5}" for r in rows),
                f"Option {opt} utility source table label mismatch")
        for row in rows:
            vals = [number(row, f"Q_C{i}_kW") for i in range(1, 6)] + [number(row, "Q_H_kW")]
            sum_q = sum(vals)
            total = number(row, "reported_total_kW")
            key = (opt, row["hrat_C"])
            residual = round(sum_q - total, 6)
            utility_sums[key] = (sum_q, total, residual)
            if any(v < 0 for v in vals):
                negative_points.add(key)
            if any(v < 0 for v in vals[1:]):
                raise AssertionError(f"Unexpected negative utility other than C1 at {key}")
    require(negative_points == EXPECTED_NEGATIVE_UTILITY_POINTS,
            f"Negative utility points differ from source-defined set: {sorted(negative_points)}")
    for key, (_, _, residual) in utility_sums.items():
        close(residual, EXPECTED_UTILITY_RESIDUALS.get(key, 0.0), 1e-9,
              f"Utility appendix residual {key}")

    _, utility_audit = read_rows(VALIDATION / "utility-hrat-total-reconciliation.csv")
    require(len(utility_audit) == 80, "Utility HRAT audit must contain 80 rows")
    utility_audit_map = {(int(r["option"]), r["hrat_C"]): r for r in utility_audit}
    for key, (sum_q, total, residual) in utility_sums.items():
        audit = utility_audit_map[key]
        close(number(audit, "calculated_sum_kW"), sum_q, 1e-9, f"Stored utility audit sum {key}")
        close(number(audit, "reported_total_kW"), total, 1e-9, f"Stored utility audit source total {key}")
        close(number(audit, "residual_kW"), residual, 1e-9, f"Stored utility audit residual {key}")
        neg_count = number(audit, "negative_utility_count")
        vals = [number(r, f"Q_C{i}_kW") for i in range(1, 6)] + [number(r, "Q_H_kW")
                for r in utility_rows if int(r["option"]) == key[0] and r["hrat_C"] == key[1]]
        actual_negative_count = sum(v < 0 for v in vals)
        close(neg_count, actual_negative_count, 1e-9, f"Stored negative utility count {key}")
        expected_feasibility = "SOURCE_FLAGGED_INFEASIBLE_NEGATIVE_UTILITY" if key in EXPECTED_NEGATIVE_UTILITY_POINTS else "NO_NEGATIVE_UTILITIES"
        require(audit["feasibility_status"] == expected_feasibility, f"Feasibility status mismatch {key}")
        expected_status = "REVIEW" if key in EXPECTED_UTILITY_RESIDUALS else "PASS_OR_ROUNDING"
        require(audit["total_check_status"] == expected_status, f"Utility total audit status mismatch {key}")

    # Table 5 economics and precision labels.
    _, optim = read_rows(PROCESSED / "optimization-results-summary.csv")
    require(len(optim) == 5, "Expected five optimization summary rows")
    optmap = {int(r["option"]): r for r in optim}
    expected_opt_hrat = {1: "8", 2: "14", 3: "10", 4: "14", 5: "10"}
    for opt, hrat in expected_opt_hrat.items():
        require(optmap[opt]["present_optimum_HRAT_C"] == hrat, f"Option {opt} optimum HRAT mismatch")
    close(number(optmap[3], "capital_investment_USD"), 341000.0, 1e-9, "Option 3 capex")
    close(number(optmap[5], "capital_investment_USD"), 522000.0, 1e-9, "Option 5 capex")
    close(number(optmap[3], "payback_years"), 0.87, 1e-9, "Option 3 payback")
    require(optmap[1]["payback_years"] == "1.45" and optmap[2]["payback_years"] == ">2",
            "Source-reported/threshold payback values mismatch")
    require(optmap[4]["payback_years"] == ">2", "Option 4 payback threshold mismatch")
    require("approximate" in optmap[3]["source_precision"].lower(),
            "Economic figure read-offs must be labelled approximate")

    # Source discrepancy registry.
    _, discrepancies = read_rows(VALIDATION / "source-discrepancies.csv")
    require({r["issue_id"] for r in discrepancies} == {f"SRC-{i:02d}" for i in range(1, 11)},
            "Source discrepancy register must contain SRC-01 through SRC-10")

    # Ensure no obsolete documentation promises a nonexistent CSV.
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    require("energy-targets.csv" not in readme, "README must not refer to an uncreated energy-targets.csv")
    require("NOT RAW HISTORIAN" in readme.upper(), "README must state non-Historian boundary")

    print("PASS: seven base stream/service rows and five separate post-exchanger cooler outlets")
    print("PASS: base process duties 111,980 kW; cooler duties 53,536 kW; heater 80,418 kW; area 6,960 m2")
    print("PASS: CP x delta-T checks and crude feed total balance")
    print("PASS: crude-feed sequential segment endpoints reconstructed from cumulative duty/CP")
    print("PASS: seven-stream Panjeshahi 2008 flow/property basis reproduces the 2022 reported CP values")
    print("PASS: cross-publication exchanger, area, CP and HTC crosswalk schema")
    print("PASS: eleven utility paths and all five Table 4 combined path options")
    print("PASS: all 80 process exchanger Appendix A rows and stored sum audits")
    print("PASS: all 80 utility Appendix B rows and stored sum audits")
    print("PASS: negative cooler duties are isolated to Options 2 and 4 below HRAT 10 C")
    print("PASS: five optimum HRAT and economic summary records preserve approximate vs reported precision")
    print("REVIEW: CP x delta-T rounding residuals on Kerosene, LGO and Naphtha; overall cold-feed balance residual -2 kW")
    print("REVIEW: process appendix total residuals: Option 4 HRAT 10/12/14 = +4 kW; Option 5 HRAT 12 = -100 kW")
    print("REVIEW: utility appendix residual: Option 1 HRAT 2 = -2 kW")
    print("REVIEW: HGO/ATB small h differences and BPA h difference +59.6 W/(m2 K) are retained")
    print("REVIEW: source cost unit label $/kW has an unresolved time-basis ambiguity")
    print("LIMITATION: literature-reused case; deeper 1992 thesis / 2013 thesis binaries not obtained; no raw refinery Historian or fouling validation")

if __name__ == "__main__":
    main()
