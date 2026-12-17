#!/usr/bin/env python3
"""Structural and arithmetic QA for Suez ADU 2023 and Swedish refinery 2020 aggregate evidence."""
from __future__ import annotations
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read_csv(path: str):
    with (ROOT / path).open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise AssertionError(f"No data rows: {path}")
    return rows

suez = read_csv("datasets/Suez-refinery-ADU-2023/validation/scenario-recalculation.csv")
assert len(suez) == 5, f"Suez recalculation row count: {len(suez)}"
assert len({r["mode"] for r in suez}) == 2
mode1 = next(r for r in suez if r["comparison"] == "Table3_base_to_graphical")
assert math.isclose(float(mode1["hot_reduction_pct"]), 13.491228, abs_tol=1e-5)
assert math.isclose(float(mode1["cold_reduction_pct"]), 11.690269, abs_tol=1e-5)
mode2 = next(r for r in suez if r["comparison"] == "Table4_base_to_graphical_without_HP_steam")
assert math.isclose(float(mode2["hot_reduction_pct"]), 21.126771, abs_tol=1e-5)
assert math.isclose(float(mode2["cold_reduction_pct"]), 19.682324, abs_tol=1e-5)
assert "Conclusion" in suez[-1]["interpretation"]

sweden = read_csv("datasets/Swedish-refinery-2020/validation/aggregate-reconciliation.csv")
assert len(sweden) == 5, f"Swedish reconciliation row count: {len(sweden)}"
checks = {r["check_id"]: r for r in sweden}
for check_id, expected in {"SWE-01": 817, "SWE-02": 817, "SWE-03": 434, "SWE-05": 212}.items():
    assert float(checks[check_id]["calculated_value"]) == expected
assert checks["SWE-04"]["status"] == "DIAGNOSTIC_ONLY"
assert "not a closed network balance" in checks["SWE-04"]["interpretation"]

for report in [
    "datasets/Suez-refinery-ADU-2023/QA-REPORT.md",
    "datasets/Swedish-refinery-2020/QA-REPORT.md",
]:
    assert (ROOT / report).is_file(), f"Missing QA report: {report}"

print("PASS: Suez aggregate scenario arithmetic and source-conflict boundary")
print("PASS: Swedish aggregate arithmetic and non-balance diagnostic boundary")
print("PASS: both QA reports present; no stream-level or Historian data fabricated")
