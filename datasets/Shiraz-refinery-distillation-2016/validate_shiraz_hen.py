#!/usr/bin/env python3
"""Non-destructive QA for the Shiraz refinery 2016 published HEN case."""
from pathlib import Path
import csv, math, json

ROOT = Path(__file__).resolve().parent
def read(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

streams = read("processed/published-stream-table.csv")
exch = read("processed/existing-network-exchangers.csv")
provenance = read("validation/stream-duty-provenance-check.csv")
side = read("validation/exchanger-side-duty-consistency.csv")
design = read("validation/exchanger-design-cost-reproduction.csv")
assert len(streams) == 7 and len(exch) == 6 and len(provenance) == 7
assert len(side) == 12 and len(design) == 6
assert sum(r["stream_type"] == "Hot" for r in streams) == 5
assert sum(r["stream_type"] == "Cold" for r in streams) == 2

max_relative = max(float(r["relative_difference_percent"]) for r in provenance)
assert max_relative < 0.02
hot_total = round(sum(float(r["source_heat_duty_kW"]) for r in streams if r["stream_type"] == "Hot"), 3)
cold_total = round(sum(float(r["source_heat_duty_kW"]) for r in streams if r["stream_type"] == "Cold"), 3)
network_total = round(sum(float(r["duty_kW"]) for r in exch), 3)
assert hot_total == 25813.2 and cold_total == 25813.4 and network_total == 25813.2
assert abs(cold_total-hot_total-0.2) < 1e-9

# H4 and cold-stream duty allocations are reconciled at the stream-total level.
by_id = {r["stream_id"]: float(r["source_Q_kW"]) for r in provenance}
by_ex = {r["exchanger_id"]: float(r["duty_kW"]) for r in exch}
assert abs(by_ex["E104"]+by_ex["E105"]-by_id["H4"]) < 1e-6
assert abs(sum(by_ex[x] for x in ("E101","E102","E103","E104"))-by_id["C1"]) < 1e-6
assert abs(by_ex["E105"]+by_ex["E129"]-by_id["C2"]+0.2) < 1e-6

# LMTD/area and cost-formula checks.
assert max(abs(float(r["area_residual_derived_minus_reported_m2"])) for r in design) < 0.04
assert max(abs(float(r["cost_residual_grouped_minus_reported_USD"])) for r in design) < 0.02
e129 = next(r for r in design if r["exchanger_id"] == "E129")
assert int(e129["inferred_physical_units"]) == 3
assert abs(float(e129["area_per_unit_m2_derived"])-230) < 1e-9

# Do not hide exchanger-side duty/temperature mismatches.
max_side_residual = max(abs(float(r["residual_calculated_minus_reported_kW"])) for r in side)
assert max_side_residual > 1000
assert any(r["exchanger_id"] == "E104" and r["side"] == "cold" for r in side)

print(json.dumps({
    "status":"PASS",
    "stream_rows":7,"hot_streams":5,"cold_streams":2,
    "exchanger_schedule_entries":6,"stream_duty_provenance_rows":7,
    "hot_total_kW":hot_total,"cold_total_kW":cold_total,
    "network_duty_total_kW":network_total,"hot_cold_residual_kW":round(cold_total-hot_total,3),
    "max_FCP_deltaT_relative_difference_percent":max_relative,
    "max_area_residual_m2":max(abs(float(r["area_residual_derived_minus_reported_m2"])) for r in design),
    "E129_inferred_group_size":3,
    "max_exchanger_side_duty_residual_kW":max_side_residual,
    "note":"source reproduction and diagnostic QA only; no historian or independent measured-duty validation"
}, indent=2))
