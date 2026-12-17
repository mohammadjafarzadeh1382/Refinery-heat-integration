#!/usr/bin/env python3
"""Validate Petrobras FoulingTR source evidence, not underlying plant data."""
import csv
from pathlib import Path
p = Path(__file__).with_name("source-evidence.csv")
with p.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
required = {"evidence_id", "source_section", "claim", "value", "unit", "provenance", "qualification"}
assert len(rows) == 52
assert set(rows[0]) == required
assert len({r["evidence_id"] for r in rows}) == 52
assert all(all(r[k].strip() for k in required) for r in rows)
by = {r["evidence_id"]: r for r in rows}
assert by["PTBR-004"]["value"] == "18"
assert by["PTBR-005"]["value"] == "more_than_20"
assert by["PTBR-006"]["value"] == "real_time_flow_and_temperature"
assert by["PTBR-009"]["provenance"] == "source_reported"
assert by["PTBR-012"]["value"] == "not_disclosed"
assert by["PTBR-024"]["value"] == "378"
assert by["PTBR-027"]["value"] == "77"
assert by["PTBR-028"]["value"] == "8.9"
assert by["PTBR-036"]["value"] == "PI_System_Petrox_Xist_FoulingTR"
assert by["PTBR-038"]["value"] == "35"
assert by["PTBR-045"]["provenance"] == "source_reported"
assert by["PTBR-047"]["value"] == "not_publicly_obtained"
assert by["PTBR-049"]["value"] == "unresolved"
print("PASS: 52 Petrobras source-evidence records; 2011 single-HX series, 2013 network model, and 2024 programme scope checked.")
print("LIMITATION: source-level QA only; raw historian rows, timestamps, cadence, tag dictionary and actual cleaning-event records unavailable.")
