#!/usr/bin/env python3
"""Validate source-attributed evidence; this is not a raw historian validator."""
from __future__ import annotations
import csv
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "source-evidence.csv"
ALLOWED = {
    "source_reported_exact",
    "source_reported_approximate",
    "source_reported_qualitative",
    "figure_approximation",
}
EXPECTED_WINDOWS = {
    "P1": (date(2006, 8, 15), date(2009, 5, 7)),
    "P2": (date(2009, 6, 10), date(2011, 10, 4)),
}
rows = list(csv.DictReader(CSV_PATH.open(newline="", encoding="utf-8")))
assert len(rows) == 11, f"Expected 11 evidence rows, got {len(rows)}"
assert {r["exchanger_id"] for r in rows} == {"E25", "E09", "E05"}
assert {r["period_id"] for r in rows} == {"P1", "P2"}
assert all(r["evidence_class"] in ALLOWED for r in rows)
for row in rows:
    start, end = date.fromisoformat(row["start_date"]), date.fromisoformat(row["end_date"])
    assert (start, end) == EXPECTED_WINDOWS[row["period_id"]], row
    assert row["unit"] and row["source_location"] and row["notes"]
    if row["evidence_class"] == "figure_approximation":
        assert "approx" in row["notes"].lower() or "visual" in row["notes"].lower()
assert sum(r["variable"] == "Rf_max" and r["exchanger_id"] == "E25" for r in rows) == 2
assert not any("timestamp" in r["variable"].lower() for r in rows)
print(f"PASS: {len(rows)} source-evidence rows; 3 exchangers; 2 separated operating windows; provenance labels and units present.")
print("LIMITATION: source evidence only; no raw historian rows or time-series reconstruction.")
