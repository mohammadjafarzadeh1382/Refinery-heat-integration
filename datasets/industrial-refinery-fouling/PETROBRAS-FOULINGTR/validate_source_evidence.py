#!/usr/bin/env python3
"""Validate Petrobras FoulingTR source evidence, not underlying plant data."""
import csv
import math
from pathlib import Path

p = Path(__file__).with_name("source-evidence.csv")
with p.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
required = {"evidence_id", "source_section", "claim", "value", "unit", "provenance", "qualification"}
assert len(rows) == 70, len(rows)
assert set(rows[0]) == required
assert len({r["evidence_id"] for r in rows}) == 70
assert all(all(r[k].strip() for k in required) for r in rows)
by = {r["evidence_id"]: r for r in rows}
assert by["PTBR-004"]["value"] == "18"
assert by["PTBR-005"]["value"] == "more_than_20"
assert by["PTBR-024"]["value"] == "378"
assert by["PTBR-027"]["value"] == "77"
assert by["PTBR-028"]["value"] == "8.9"
assert by["PTBR-038"]["value"] == "35"
assert by["PTBR-045"]["value"] == "65"
assert by["PTBR-047"]["value"] == "not_publicly_obtained"
assert by["PTBR-053"]["value"] == "Brazilian refinery branch"
assert by["PTBR-055"]["value"] == "7"
assert by["PTBR-057"]["value"] == "2"
assert by["PTBR-059"]["value"] == "0.12_to_0.54"
assert by["PTBR-062"]["value"] == "0.5"
assert by["PTBR-065"]["value"] == "3"
assert by["PTBR-068"]["value"] == "10.5;16.2;6.9"
assert by["PTBR-070"]["value"] == "not_publicly_obtained"

# Independent arithmetic regression for the published cylindrical deposit relation.
di = 0.01485
kf = 0.5
rf_low = di / (2 * kf) * math.log(di / (di - 2 * 0.00012))
rf_high = di / (2 * kf) * math.log(di / (di - 2 * 0.00054))
assert math.isclose(rf_low, 0.00024196054636859294, rel_tol=1e-10)
assert math.isclose(rf_high, 0.0011212871547459549, rel_tol=1e-10)
print("PASS: 70 Petrobras evidence rows; 2011 thermal, hydraulic and three-refinery evidence; 2013 model and 2024 programme checked.")
print("PASS: cylindrical deposit Rf endpoint arithmetic independently recalculated from published Di, delta and assumed conductivity.")
print("LIMITATION: source-level QA only; no raw Historian rows, timestamps, cadence, tag dictionary or actual cleaning-event records acquired.")
