#!/usr/bin/env python3
"""Reproduce source-table and published HEN-network QA for 10SP1.

Run from repository root:
    python datasets/10SP1/validate_10sp1.py

Only the Python standard library is required. Source data are never modified.
"""
from collections import defaultdict
from csv import DictReader
from decimal import Decimal, ROUND_HALF_UP
from math import pow
from pathlib import Path

ROOT = Path(__file__).resolve().parent
D = Decimal

EXPECTED_STREAMS = {
    # class, supply °C, target °C, duty kW, U*f, derived mCp kW/K
    "H1": ("hot_process", "160", "93", "588.93", "1.704", "8.79"),
    "H2": ("hot_process", "249", "138", "1171.05", "1.704", "10.55"),
    "H3": ("hot_process", "271", "149", "1532.32", "1.704", "12.56"),
    "H4": ("hot_process", "227", "66", "2377.97", "1.704", "14.77"),
    "H5": ("hot_process", "199", "66", "2358.09", "1.704", "17.73"),
    "C1": ("cold_process", "82", "177", "1641.60", "1.704", "17.28"),
    "C2": ("cold_process", "93", "205", "1556.80", "1.704", "13.90"),
    "C3": ("cold_process", "38", "221", "1544.52", "1.704", "8.44"),
    "C4": ("cold_process", "60", "160", "762.00", "1.704", "7.62"),
    "C5": ("cold_process", "116", "222", "644.48", "1.704", "6.08"),
    "CU1": ("cold_utility", "38", "82", "1878.96", "1.704", "42.7036363636"),
}

EXPECTED_NETWORK = {
    # exchanger: service, hot stream, cold stream, duty kW, displayed area m²
    "A1": ("process_heat_recovery", "H2", "C2", "1171.05", "48.12"),
    "A2": ("process_heat_recovery", "H3", "C3", "887.84", "25.82"),
    "A3": ("process_heat_recovery", "H4", "C1", "1641.60", "46.53"),
    "A4": ("process_heat_recovery", "H3", "C5", "644.48", "18.29"),
    "A5": ("process_heat_recovery", "H5", "C3", "67.75", "0.96"),
    "A6": ("process_heat_recovery", "H5", "C2", "385.75", "8.05"),
    "A7": ("process_heat_recovery", "H5", "C4", "762.00", "17.59"),
    "A8": ("process_heat_recovery", "H1", "C3", "588.93", "12.90"),
    "Cool4": ("cooling_utility", "H4", "CU", "736.37", "28.03"),
    "Cool5": ("cooling_utility", "H5", "CU", "1142.59", "35.96"),
}


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as handle:
        reader = DictReader(handle)
        return reader.fieldnames, list(reader)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def dec(row, key):
    try:
        return D(row[key])
    except Exception as exc:
        raise ValueError(f"Invalid decimal in {key}: {row.get(key)!r}") from exc


def validate_stream_table():
    path = ROOT / "10sp1-source-transcription.csv"
    header, rows = read_csv(path)
    expected_header = [
        "record_id", "stream_id", "stream_class", "supply_temperature_C",
        "target_temperature_C", "heat_duty_kW", "U_times_f_kW_per_m2_K",
        "derived_mCp_kW_per_K", "mCp_status", "source_location",
    ]
    require(header == expected_header, f"Unexpected CSV schema: {header}")
    require(len(rows) == 11, f"Expected 11 rows, found {len(rows)}")

    by_id = {}
    for row in rows:
        stream_id = row["stream_id"]
        require(stream_id not in by_id, f"Duplicate stream_id: {stream_id}")
        by_id[stream_id] = row
    require(set(by_id) == set(EXPECTED_STREAMS), "Stream IDs do not match the source inventory")

    totals = {"hot_process": D("0"), "cold_process": D("0"), "cold_utility": D("0")}
    for stream_id, expected in EXPECTED_STREAMS.items():
        row = by_id[stream_id]
        cls, ts, tt, duty, uf, mcp = expected
        require(row["stream_class"] == cls, f"{stream_id}: wrong stream class")
        require(dec(row, "supply_temperature_C") == D(ts), f"{stream_id}: supply temperature mismatch")
        require(dec(row, "target_temperature_C") == D(tt), f"{stream_id}: target temperature mismatch")
        require(dec(row, "heat_duty_kW") == D(duty), f"{stream_id}: heat duty mismatch")
        require(dec(row, "U_times_f_kW_per_m2_K") == D(uf), f"{stream_id}: U*f mismatch")
        require(row["mCp_status"] == "derived_from_Q_over_abs_deltaT", f"{stream_id}: mCp provenance missing")
        require(bool(row["source_location"].strip()), f"{stream_id}: source location missing")

        q = dec(row, "heat_duty_kW")
        dt = abs(dec(row, "target_temperature_C") - dec(row, "supply_temperature_C"))
        require(q > 0 and dt > 0, f"{stream_id}: non-positive duty or temperature interval")
        calculated_mcp = q / dt
        quantum = D("0.0000000001") if stream_id == "CU1" else D("0.01")
        displayed_mcp = calculated_mcp.quantize(quantum, rounding=ROUND_HALF_UP)
        require(displayed_mcp == D(mcp), f"{stream_id}: derived mCp mismatch")
        if cls == "hot_process":
            require(dec(row, "supply_temperature_C") > dec(row, "target_temperature_C"),
                    f"{stream_id}: hot stream temperature direction is invalid")
        else:
            require(dec(row, "target_temperature_C") > dec(row, "supply_temperature_C"),
                    f"{stream_id}: cold-side temperature direction is invalid")
        totals[cls] += q

    require(sum(1 for r in rows if r["stream_class"] == "hot_process") == 5, "Hot stream count mismatch")
    require(sum(1 for r in rows if r["stream_class"] == "cold_process") == 5, "Cold process stream count mismatch")
    require(sum(1 for r in rows if r["stream_class"] == "cold_utility") == 1, "Cooling utility count mismatch")
    require(totals["hot_process"] == D("8028.36"), "Hot process duty total mismatch")
    require(totals["cold_process"] == D("6149.40"), "Cold process duty total mismatch")
    require(totals["cold_utility"] == D("1878.96"), "Cooling utility duty mismatch")
    require(totals["hot_process"] - totals["cold_process"] - totals["cold_utility"] == 0,
            "Aggregate duty arithmetic residual is not zero")

    audit_header, audit_rows = read_csv(ROOT / "energy-balance-audit.csv")
    require(len(audit_rows) == 1, "Expected exactly one aggregate energy-balance audit row")
    audit = audit_rows[0]
    require(audit["status"] == "PASS_ARITHMETIC_CLOSURE", "Audit status is not PASS_ARITHMETIC_CLOSURE")
    require(dec(audit, "hot_total_kW") == totals["hot_process"], "Audit hot total differs from source table")
    require(dec(audit, "cold_process_total_kW") == totals["cold_process"], "Audit cold total differs from source table")
    require(dec(audit, "cold_utility_kW") == totals["cold_utility"], "Audit utility total differs from source table")
    require(dec(audit, "residual_kW") == D("0.00"), "Audit residual is not zero")
    require(dec(audit, "relative_residual_percent") == D("0.000000"), "Audit relative residual is not zero")

    print("PASS: 11 source records; 5 hot + 5 cold + 1 cooling utility")
    print("PASS: 44 numeric Table 17.1 values match the published source transcription")
    print("PASS: all mCp values are reproducible from Q/abs(deltaT) at stored precision")
    print("PASS: hot = 8028.36 kW; process cold = 6149.40 kW; cooling = 1878.96 kW")
    print("PASS: arithmetic duty residual = 0.00 kW (not an independent plant balance)")


def validate_reference_network():
    header, rows = read_csv(ROOT / "reference-case1-exchangers.csv")
    expected_header = [
        "network_id", "figure", "exchanger_id", "service", "hot_stream",
        "cold_stream", "heat_duty_kW", "area_m2", "source_location",
    ]
    require(header == expected_header, f"Unexpected network CSV schema: {header}")
    require(len(rows) == 10, f"Expected 10 exchanger rows, found {len(rows)}")

    by_id = {}
    for row in rows:
        exchanger_id = row["exchanger_id"]
        require(exchanger_id not in by_id, f"Duplicate exchanger_id: {exchanger_id}")
        by_id[exchanger_id] = row
    require(set(by_id) == set(EXPECTED_NETWORK), "Exchanger IDs do not match Figure 17.4 inventory")

    hot_loads = defaultdict(lambda: D("0"))
    cold_loads = defaultdict(lambda: D("0"))
    process_duty = D("0")
    cooling_duty = D("0")
    displayed_area_sum = D("0")
    capital_cost = 0.0

    for exchanger_id, expected in EXPECTED_NETWORK.items():
        row = by_id[exchanger_id]
        service, hot_stream, cold_stream, duty, area = expected
        require(row["service"] == service, f"{exchanger_id}: service mismatch")
        require(row["hot_stream"] == hot_stream, f"{exchanger_id}: hot stream mismatch")
        require(row["cold_stream"] == cold_stream, f"{exchanger_id}: cold stream/utility mismatch")
        require(dec(row, "heat_duty_kW") == D(duty), f"{exchanger_id}: duty mismatch")
        require(dec(row, "area_m2") == D(area), f"{exchanger_id}: displayed area mismatch")
        require(bool(row["source_location"].strip()), f"{exchanger_id}: source location missing")

        q = dec(row, "heat_duty_kW")
        a = dec(row, "area_m2")
        require(q > 0 and a > 0, f"{exchanger_id}: non-positive duty or area")
        hot_loads[hot_stream] += q
        if service == "process_heat_recovery":
            cold_loads[cold_stream] += q
            process_duty += q
        else:
            require(cold_stream == "CU", f"{exchanger_id}: expected CU utility sink")
            cooling_duty += q
        displayed_area_sum += a
        capital_cost += 145.63 * pow(float(a), 0.60)

    source_hot = {k: D(v[3]) for k, v in EXPECTED_STREAMS.items() if v[0] == "hot_process"}
    source_cold = {k: D(v[3]) for k, v in EXPECTED_STREAMS.items() if v[0] == "cold_process"}
    require(dict(hot_loads) == source_hot, "Figure 17.4 allocations do not reconstruct every hot-stream duty")
    require(dict(cold_loads) == source_cold, "Figure 17.4 allocations do not reconstruct every cold-stream duty")
    require(process_duty == D("6149.40"), "Process exchanger duty total mismatch")
    require(cooling_duty == D("1878.96"), "Cooling exchanger duty total mismatch")
    require(process_duty + cooling_duty == D("8028.36"), "Total network duty mismatch")

    # Figure 17.4 prints individual areas to 0.01 m² but reports the total as 242.24 m².
    # The sum of the rounded displayed components is 242.25 m².
    published_area = D("242.24")
    require(abs(displayed_area_sum - published_area) <= D("0.02"),
            "Displayed exchanger areas do not reconcile to the published total within rounding tolerance")

    energy_cost = 18.12 * float(cooling_duty)
    total_cost = capital_cost + energy_cost
    # Figure 17.4 reports costs in thousand EUR/year: 9.269 + 34.047 = 43.316.
    require(abs(capital_cost - 9269.0) < 1.0, "Annualized capital cost differs from the published figure by >= 1 EUR/y")
    require(abs(energy_cost - 34047.0) < 1.0, "Cooling energy cost differs from the published figure by >= 1 EUR/y")
    require(abs(total_cost - 43316.0) < 1.0, "Total annual cost differs from the published figure by >= 1 EUR/y")

    print("PASS: Figure 17.4 network contains 8 process exchangers + 2 coolers = 10 units")
    print("PASS: per-stream and aggregate network duties reconstruct exactly")
    print(f"PASS: displayed component areas sum to {displayed_area_sum} m2; source reports 242.24 m2 (rounding delta 0.01)")
    print(f"PASS: annualized capital = {capital_cost:.2f} EUR/y; cooling energy = {energy_cost:.2f} EUR/y")
    print(f"PASS: total annual cost = {total_cost:.2f} EUR/y; each cost delta is < 1 EUR/y")


if __name__ == "__main__":
    validate_stream_table()
    validate_reference_network()
    print("10SP1 VALIDATION COMPLETE")
