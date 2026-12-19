"""Source-audited checks for the NRCan composite delayed-coker Pinch example.

This module deliberately does not pretend the source tables are a canonical
stream table. The PTA integration check uses only E2's published duty and
terminal temperatures to derive *effective* CP values for a local exchanger
pair; those CP values are calculated, not reported measurements.
"""
from __future__ import annotations

import csv
import hashlib
from pathlib import Path
from typing import Any

from pta import Stream, analyze_streams

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "datasets" / "NRCan-Delayed-Coker-2012"


def _rows(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def _num(row: dict[str, str], key: str) -> float:
    raw = row.get(key, "")
    if raw is None or not str(raw).strip():
        raise ValueError(f"Missing numeric value {key!r} in row {row!r}")
    return float(raw)


def _close(actual: float, expected: float, label: str, tol: float = 1e-8) -> None:
    if abs(actual - expected) > tol:
        raise AssertionError(f"{label}: expected {expected}, got {actual}")


def run_nrcan_regression(data_dir: Path = DATA) -> dict[str, Any]:
    """Validate published table arithmetic, segmented steam, and a local PTA pair."""
    global DATA
    original = DATA
    DATA = data_dir
    try:
        exchangers = _rows("published-exchanger-data.csv")
        utilities = _rows("published-utility-data.csv")
        targets = _rows("published-pinch-targets.csv")
        cross = _rows("published-cross-pinch-summary.csv")
        projects = _rows("published-selected-projects.csv")

        ids = [row["equipment_id"] for row in exchangers]
        if len(exchangers) != 18 or len(ids) != len(set(ids)):
            raise AssertionError("Table 1 must contain 18 unique equipment/service rows")
        if "F1" not in ids or "E20" not in ids:
            raise AssertionError("Table 1 equipment coverage is incomplete")

        hot_utility_existing = sum(
            _num(row, "duty_MW")
            for row in exchangers
            if row["hot_side_class"].startswith("utility_")
        )
        cold_utility_existing = sum(
            _num(row, "duty_MW")
            for row in exchangers
            if row["cold_side_class"].startswith("utility_")
        )
        _close(hot_utility_existing, 42.66, "Table 1 existing hot utility")
        _close(cold_utility_existing, 69.04, "Table 1 existing cold utility")

        target_by_item = {row["item"]: row for row in targets}
        _close(_num(target_by_item["Total hot demand"], "existing_MW"), 42.66, "Table 4 existing hot")
        _close(_num(target_by_item["Total hot demand"], "target_MW"), 39.51, "Table 4 target hot")
        _close(_num(target_by_item["Total cold demand"], "existing_MW"), 69.04, "Table 4 existing cold")
        _close(_num(target_by_item["Total cold demand"], "target_MW"), 65.89, "Table 4 target cold")

        cross_total = next(row for row in cross if row["equipment_id"] == "TOTAL")
        steam_cross = sum(
            _num(row, "steam_pinch_crossing_MW")
            for row in cross if row["equipment_id"] != "TOTAL" and row["steam_pinch_crossing_MW"].strip()
        )
        air_cross = sum(
            _num(row, "air_pinch_crossing_MW")
            for row in cross if row["equipment_id"] != "TOTAL" and row["air_pinch_crossing_MW"].strip()
        )
        _close(steam_cross, 8.88, "Table 5 steam cross-pinch")
        _close(air_cross, 10.58, "Table 5 air-cooling cross-pinch")
        _close(_num(cross_total, "steam_pinch_crossing_MW"), 8.88, "Table 5 reported steam total")
        _close(_num(cross_total, "air_pinch_crossing_MW"), 10.58, "Table 5 reported air total")

        project_total = next(row for row in projects if row["project_id"] == "TOTAL")
        project_duty = sum(_num(row, "duty_MW") for row in projects if row["project_id"] != "TOTAL")
        project_credit = sum(_num(row, "credit_CAN_per_year") for row in projects if row["project_id"] != "TOTAL")
        project_capex = sum(_num(row, "investment_CAN") for row in projects if row["project_id"] != "TOTAL")
        _close(project_duty, 9.57, "Table 6 selected project duty")
        _close(project_credit, 1293000, "Table 6 selected project credit")
        _close(project_capex, 1640000, "Table 6 selected project investment")
        _close(_num(project_total, "duty_MW"), project_duty, "Table 6 reported duty")
        _close(_num(project_total, "credit_CAN_per_year"), project_credit, "Table 6 reported credit")
        _close(_num(project_total, "investment_CAN"), project_capex, "Table 6 reported investment")

        # The source provides total steam-generation duty and enthalpy increments,
        # not mass flow. Flow is therefore derived for this utility-accounting check.
        steam_row = next(row for row in utilities if row["utility"] == "9 barg Steam Generation")
        sensible_dh = 314.0
        latent_dh = 2015.0
        steam_generation_MW = sum(
            _num(row, "duty_MW") for row in exchangers
            if row["cold_side_class"] == "utility_steam_generation"
        )
        derived_steam_flow_kg_s = steam_generation_MW * 1000.0 / (sensible_dh + latent_dh)
        sensible_MW = derived_steam_flow_kg_s * sensible_dh / 1000.0
        latent_MW = derived_steam_flow_kg_s * latent_dh / 1000.0
        _close(sensible_MW + latent_MW, steam_generation_MW, "Segmented steam enthalpy closure")
        if "107->180" not in steam_row["temperature_segments_C"] or "180->180" not in steam_row["temperature_segments_C"]:
            raise AssertionError("Steam generation must preserve BFW sensible and latent segments")

        # E2 is one local process/process exchanger. Its effective CPs are
        # derived from published duty / terminal temperature change; not measured.
        e2 = next(row for row in exchangers if row["equipment_id"] == "E2")
        duty_kW = _num(e2, "duty_MW") * 1000.0
        hot_delta = _num(e2, "hot_Ts_C") - _num(e2, "hot_Tt_C")
        cold_delta = _num(e2, "cold_Tt_C") - _num(e2, "cold_Ts_C")
        if hot_delta <= 0 or cold_delta <= 0:
            raise AssertionError("E2 must have positive hot cooling and cold heating spans")
        hot_cp = duty_kW / hot_delta
        cold_cp = duty_kW / cold_delta
        pta = analyze_streams([
            Stream("E2_HGO_PUMPAROUND", "hot", _num(e2, "hot_Ts_C"), _num(e2, "hot_Tt_C"), hot_cp),
            Stream("E2_HOT_FEED", "cold", _num(e2, "cold_Ts_C"), _num(e2, "cold_Tt_C"), cold_cp),
        ], 30.0, case_id="NRCAN_2012_E2_LOCAL_EXCHANGER_PAIR",
           input_metadata={"source_table": "Table 1", "equipment_id": "E2",
                           "CP_basis": "derived as published duty / published terminal temperature span; not a measured CP"})
        _close(pta["targets"]["minimum_hot_utility_QHmin_kW"], 0.0, "E2 local PTA hot utility", tol=1e-6)
        _close(pta["targets"]["minimum_cold_utility_QCmin_kW"], 0.0, "E2 local PTA cold utility", tol=1e-6)
        _close(pta["targets"]["maximum_process_heat_recovery_kW"], duty_kW, "E2 local PTA recovered duty", tol=1e-6)

        source_files = [
            "published-exchanger-data.csv", "published-utility-data.csv",
            "published-pinch-targets.csv", "published-cross-pinch-summary.csv",
            "published-selected-projects.csv",
        ]
        hashes = {}
        for name in source_files:
            digest = hashlib.sha256((DATA / name).read_bytes()).hexdigest()
            hashes[name] = digest

        return {
            "benchmark_id": "NRCan-DCU-COMPOSITE-2012",
            "status": "PASS",
            "scope": "published-table arithmetic and one local E2 exchanger-pair PTA regression; not a whole-network PTA reproduction",
            "source_provenance": "composite amalgamation of four delayed-coker units; identical to none",
            "table_1": {"equipment_service_rows": len(exchangers), "existing_hot_utility_MW": hot_utility_existing,
                        "existing_cold_utility_MW": cold_utility_existing},
            "table_4": {"target_hot_utility_MW": 39.51, "target_cold_utility_MW": 65.89},
            "table_5": {"steam_cross_pinch_MW": steam_cross, "air_cooling_cross_pinch_MW": air_cross},
            "table_6": {"selected_project_duty_MW": project_duty, "annual_credit_CAN": project_credit,
                        "investment_CAN": project_capex},
            "segmented_steam": {"derived_mass_flow_kg_s": derived_steam_flow_kg_s,
                                "BFW_sensible_preheat_MW": sensible_MW, "latent_heat_MW": latent_MW,
                                "total_MW": steam_generation_MW,
                                "flow_basis": "derived from total published duty / (314 + 2015) kJ/kg; not source-reported"},
            "pta_E2_local_pair": {"delta_T_min_C": 30.0, "hot_effective_CP_kW_per_K": hot_cp,
                                  "cold_effective_CP_kW_per_K": cold_cp,
                                  "QHmin_kW": pta["targets"]["minimum_hot_utility_QHmin_kW"],
                                  "QCmin_kW": pta["targets"]["minimum_cold_utility_QCmin_kW"],
                                  "heat_recovery_kW": pta["targets"]["maximum_process_heat_recovery_kW"],
                                  "CP_basis": "derived from source duty and terminal temperatures; not measured"},
            "source_sha256": hashes,
            "limitations": [
                "Composite case, not a single identified refinery.",
                "Table 1 is exchanger-service data, not a canonical process-stream table.",
                "No whole-network PTA result is claimed from this local E2 pair test.",
                "Derived effective CP and steam flow are calculation aids, not reported measurements.",
                "Segmented steam utility arithmetic is checked, but isothermal latent-heat pinch handling is not yet implemented in the PTA engine.",
                "No raw historian data or independent field validation.",
            ],
        }
    finally:
        DATA = original
