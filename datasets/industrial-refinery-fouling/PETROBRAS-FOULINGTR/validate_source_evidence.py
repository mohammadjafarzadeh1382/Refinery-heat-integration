#!/usr/bin/env python3
"""Validate Petrobras FoulingTR source evidence, not underlying plant data."""
import csv
from pathlib import Path
p = Path(__file__).with_name("source-evidence.csv")
with p.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
required = {"evidence_id", "source_section", "claim", "value", "unit", "provenance", "qualification"}
assert len(rows) == 15
assert set(rows[0]) == required
assert len({r["evidence_id"] for r in rows}) == 15
assert all(all(r[k].strip() for k in required) for r in rows)
by = {r["evidence_id"]: r for r in rows}
assert by["PTBR-004"]["value"] == "18"
assert by["PTBR-005"]["value"] == "more_than_20"
assert by["PTBR-006"]["value"] == "real_time_flow_and_temperature"
assert by["PTBR-009"]["provenance"] == "source_reported"
assert by["PTBR-012"]["value"] == "not_disclosed"
assert by["PTBR-013"]["value"] == "not_disclosed"
print("PASS: 15 source-evidence records; 18-year programme, >20 units, inputs and KPI provenance verified.")
print("LIMITATION: source-level QA only; raw historian, cadence, tag dictionary and cleaning event records unavailable.")
