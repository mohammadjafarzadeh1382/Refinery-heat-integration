#!/usr/bin/env python3
"""Validate the public aggregate and narrative-temperature records for Yanbu VDU B-1001.

Run from repository root:
    python datasets/Aramco-Yanbu-VDU-B1001-2022/validate_aramco_yanbu.py

This script checks source-transcribed facts and internal arithmetic only. It does
not reconstruct the missing OGJ Table 1 stream dataset or perform Pinch analysis.
Only the Python standard library is required.
"""
from collections import defaultdict
from csv import DictReader
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROCESSED = ROOT / "processed"
D = Decimal


def read_rows(path, expected_header):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = DictReader(handle)
        if reader.fieldnames != expected_header:
            raise ValueError(f"{path.name}: unexpected header {reader.fieldnames!r}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{path.name}: no data rows")
    return rows


def require(condition, message):
    if not condition:
        raise ValueError(message)


def dec(mapping, key):
    try:
        return D(mapping[key])
    except Exception as exc:
        raise ValueError(f"Invalid decimal in {key}: {mapping.get(key)!r}") from exc


AGGREGATE_HEADER = [
    "metric", "value", "unit", "configuration", "source", "source_type"
]
CONTEXT_HEADER = [
    "metric", "value", "unit", "scope", "source_article", "source_section", "provenance"
]
TEMPERATURE_HEADER = [
    "observation_id", "equipment_tag", "stream_name", "stream_role",
    "temperature_role", "temperature_C", "source_article", "source_section",
    "provenance_note"
]


def validate_aggregate_results():
    rows = read_rows(PROCESSED / "aggregate-results.csv", AGGREGATE_HEADER)
    require(len(rows) == 23, f"Expected 23 aggregate metrics, found {len(rows)}")
    by_metric = {}
    for row in rows:
        name = row["metric"]
        require(name not in by_metric, f"Duplicate aggregate metric: {name}")
        require(row["unit"] and row["configuration"] and row["source"] and row["source_type"],
                f"{name}: missing unit/configuration/source/provenance")
        by_metric[name] = row

    expected = {
        "existing_DeltaTmin": ("34", "degC"),
        "existing_hot_utility_target": ("21.53", "Gcal_per_h"),
        "existing_cold_utility_target": ("17.13", "Gcal_per_h"),
        "total_crude_heating_requirement": ("57.3", "Gcal_per_h"),
        "B1001_preheater_share": ("35.8", "Gcal_per_h"),
        "furnace_share": ("21.5", "Gcal_per_h"),
        "potential_heating_duty_reduction": ("6.6", "Gcal_per_h"),
        "furnace_duty_reduction": ("2.0", "Gcal_per_h"),
        "feed_temperature_increase": ("21.2", "degC"),
        "vacuum_residue_heat_available_for_steam": ("4.6", "Gcal_per_h"),
        "fuel_gas_demand_reduction": ("21.7", "MMBtu_per_h"),
        "net_present_value": ("9.1", "million_USD"),
        "average_internal_rate_of_return": ("11", "percent"),
        "optimum_retrofit_DeltaTmin": ("25", "degC"),
        "selected_retrofit_DeltaTmin": ("22", "degC"),
        "retrofit_hot_utility_target": ("19.5", "Gcal_per_h"),
        "retrofit_cold_utility_target": ("15.1", "Gcal_per_h"),
        "MP_steam_generation_heat": ("2.5", "Gcal_per_h"),
        "LP_steam_generation_heat": ("2.1", "Gcal_per_h"),
        "MP_steam_generation_rate": ("4.4", "tonne_per_h"),
        "LP_steam_generation_rate": ("3.8", "tonne_per_h"),
        "third_retrofit_fuel_gas_reduction": ("9.2", "MMBtu_per_h"),
        "fuel_gas_reduction": ("0.54", "MMcfd"),
    }
    require(set(by_metric) == set(expected), "Aggregate metric inventory differs from the controlled expected list")
    for metric, (value, unit) in expected.items():
        row = by_metric[metric]
        require(dec(row, "value") == D(value), f"{metric}: value mismatch")
        require(row["unit"] == unit, f"{metric}: unit mismatch")

    # Published crude-heating split and reported shares.
    total = dec(by_metric["total_crude_heating_requirement"], "value")
    preheater = dec(by_metric["B1001_preheater_share"], "value")
    furnace = dec(by_metric["furnace_share"], "value")
    require(preheater + furnace == total, "Preheater + furnace duties do not equal reported crude heating requirement")
    preheater_pct = preheater / total * D("100")
    furnace_pct = furnace / total * D("100")
    require(abs(preheater_pct - D("62.5")) <= D("0.05"), "Preheater share is inconsistent with reported 62.5%")
    require(abs(furnace_pct - D("37.5")) <= D("0.05"), "Furnace share is inconsistent with reported 37.5%")

    # Base-to-retrofit utility target deltas; keep hot and cold utility categories distinct.
    hot_delta = (
        dec(by_metric["existing_hot_utility_target"], "value")
        - dec(by_metric["retrofit_hot_utility_target"], "value")
    )
    cold_delta = (
        dec(by_metric["existing_cold_utility_target"], "value")
        - dec(by_metric["retrofit_cold_utility_target"], "value")
    )
    require(hot_delta == D("2.03"), "Hot-utility target reduction does not equal 2.03 Gcal/h")
    require(cold_delta == D("2.03"), "Cold-utility target reduction does not equal 2.03 Gcal/h")

    steam_heat = (
        dec(by_metric["MP_steam_generation_heat"], "value")
        + dec(by_metric["LP_steam_generation_heat"], "value")
    )
    residue_heat = dec(by_metric["vacuum_residue_heat_available_for_steam"], "value")
    require(steam_heat == residue_heat == D("4.6"), "MP + LP steam heat does not match the reported 4.6 Gcal/h residue heat")

    # Do not impose a balance between differently scoped project-level estimates.
    # The 6.6 Gcal/h potential, 2.0 Gcal/h furnace reduction, 4.6 Gcal/h steam
    # recovery and 21.7 MMBtu/h combined fuel reduction are reported for distinct
    # scopes/metrics and are deliberately not forced into one inferred equation.
    print("PASS: 23 aggregate source metrics; unique IDs, units, scopes and source lineage")
    print(f"PASS: crude heating split {preheater + furnace} Gcal/h = {total} Gcal/h")
    print(f"PASS: reported shares reconstruct to {preheater_pct:.3f}% preheater and {furnace_pct:.3f}% furnace")
    print(f"PASS: base-to-retrofit utility target deltas: hot={hot_delta} and cold={cold_delta} Gcal/h")
    print(f"PASS: MP + LP steam heat = {steam_heat} Gcal/h, matching the reported residue heat")


def validate_unit_context():
    rows = read_rows(PROCESSED / "unit-context.csv", CONTEXT_HEADER)
    require(len(rows) == 6, f"Expected 6 unit-context records, found {len(rows)}")
    by_metric = {}
    for row in rows:
        require(row["metric"] not in by_metric, f"Duplicate context metric {row['metric']}")
        require(row["source_article"] and row["source_section"] and row["provenance"],
                f"{row['metric']}: missing source metadata")
        by_metric[row["metric"]] = row
    checks = {
        "VDU_throughput": ("40000", "barrel_per_day"),
        "feed_temperature_at_storage_exit": ("65", "degC"),
        "feed_temperature_at_HEN_exit": ("318", "degC"),
        "feed_temperature_after_B1001": ("418", "degC"),
        "existing_heat_exchanger_count": ("17", "count"),
        "VDU_column_pressure": ("42", "mmHg"),
    }
    require(set(by_metric) == set(checks), "Unit-context inventory mismatch")
    for key, (value, unit) in checks.items():
        require(dec(by_metric[key], "value") == D(value), f"{key}: value mismatch")
        require(by_metric[key]["unit"] == unit, f"{key}: unit mismatch")
    require(
        dec(by_metric["feed_temperature_at_storage_exit"], "value")
        < dec(by_metric["feed_temperature_at_HEN_exit"], "value")
        < dec(by_metric["feed_temperature_after_B1001"], "value"),
        "Feed temperature progression does not increase from storage through HEN and B-1001"
    )
    print("PASS: 6 unit-context records and 65 -> 318 -> 418 C feed-temperature progression")


def validate_temperature_observations():
    rows = read_rows(PROCESSED / "process-temperature-observations.csv", TEMPERATURE_HEADER)
    require(len(rows) == 43, f"Expected 43 temperature observations, found {len(rows)}")
    ids = set()
    grouped = defaultdict(dict)
    for row in rows:
        oid = row["observation_id"]
        require(oid not in ids, f"Duplicate observation ID: {oid}")
        ids.add(oid)
        require(all(row[k].strip() for k in (
            "equipment_tag", "stream_name", "stream_role", "temperature_role",
            "source_article", "source_section", "provenance_note"
        )), f"{oid}: missing identity or provenance")
        temp = dec(row, "temperature_C")
        require(D("0") < temp < D("500"), f"{oid}: temperature outside engineering plausibility screen")
        require(row["stream_role"] in {"hot_process", "cold_process"}, f"{oid}: invalid stream role")
        require(row["temperature_role"] in {"inlet", "outlet", "reported_temperature"},
                f"{oid}: invalid temperature role")
        if row["temperature_role"] in {"inlet", "outlet"}:
            key = (row["equipment_tag"], row["stream_name"], row["stream_role"])
            require(row["temperature_role"] not in grouped[key], f"{oid}: duplicate endpoint for {key}")
            grouped[key][row["temperature_role"]] = temp

    paired = 0
    for key, endpoints in grouped.items():
        if "inlet" not in endpoints or "outlet" not in endpoints:
            continue
        paired += 1
        role = key[2]
        if role == "hot_process":
            require(endpoints["inlet"] > endpoints["outlet"], f"{key}: hot-side temperature direction is invalid")
        else:
            require(endpoints["outlet"] > endpoints["inlet"], f"{key}: cold-side temperature direction is invalid")

    require(paired >= 18, f"Expected at least 18 paired stream/equipment endpoint groups; found {paired}")
    # Temperature observations deliberately carry no heat duty, flow or Cp.
    print(f"PASS: 43 temperature observations; {paired} paired endpoint groups have consistent hot/cold direction")
    print("LIMITATION: no stream duties/flow rates/Cp are inferred from temperature-only observations")


if __name__ == "__main__":
    validate_aggregate_results()
    validate_unit_context()
    validate_temperature_observations()
    print("YANBU VDU B-1001 DATASET VALIDATION COMPLETE")
