#!/usr/bin/env python3
"""Reproduce the published-table arithmetic checks for the 10SP1 benchmark.

Run from the repository root:
    python datasets/10SP1/validate_10sp1.py
Only Python's standard library is required.
"""
from csv import DictReader
from pathlib import Path
from math import isclose

ROOT = Path(__file__).resolve().parent
with (ROOT / "10sp1-source-transcription.csv").open(newline="", encoding="utf-8") as f:
    rows = list(DictReader(f))

hot = [r for r in rows if r["stream_class"] == "hot_process"]
cold = [r for r in rows if r["stream_class"] == "cold_process"]
utility = [r for r in rows if r["stream_class"] == "cold_utility"]
assert (len(hot), len(cold), len(utility)) == (5, 5, 1)

for r in rows:
    q = float(r["heat_duty_kW"])
    dt = abs(float(r["target_temperature_C"]) - float(r["supply_temperature_C"]))
    derived = q / dt
    assert isclose(derived, float(r["derived_mCp_kW_per_K"]), rel_tol=0, abs_tol=5e-10)

hot_total = sum(float(r["heat_duty_kW"]) for r in hot)
cold_total = sum(float(r["heat_duty_kW"]) for r in cold)
utility_total = sum(float(r["heat_duty_kW"]) for r in utility)
residual = hot_total - cold_total - utility_total
assert isclose(hot_total, 8028.36, abs_tol=1e-8)
assert isclose(cold_total, 6149.40, abs_tol=1e-8)
assert isclose(utility_total, 1878.96, abs_tol=1e-8)
assert isclose(residual, 0.0, abs_tol=1e-8)

print("PASS: 5 hot + 5 cold + 1 cold utility")
print(f"Hot process duty: {hot_total:.2f} kW")
print(f"Cold process duty: {cold_total:.2f} kW")
print(f"Cooling utility duty: {utility_total:.2f} kW")
print(f"Energy-balance arithmetic residual: {residual:.2f} kW")
print("PASS: all mCp values reconstructed from Q/abs(deltaT)")
