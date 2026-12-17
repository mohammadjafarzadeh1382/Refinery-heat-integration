#!/usr/bin/env python3
"""Validate the Brazil 2025 published evidence ledger, not the confidential raw data."""
import csv
from pathlib import Path

p = Path(__file__).with_name("source-evidence.csv")
with p.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
required = {"evidence_id", "source_section", "claim", "value", "unit", "provenance", "qualification"}
assert len(rows) == 45, f"expected 45 rows, found {len(rows)}"
assert set(rows[0]) == required
assert len({r["evidence_id"] for r in rows}) == 45
assert all(all(r[k].strip() for k in required) for r in rows)
by = {r["evidence_id"]: r for r in rows}
assert by["BR25-004"]["value"] == "25"
assert by["BR25-005"]["value"] == "7"
assert by["BR25-009"]["value"] == "57225"
assert by["BR25-007"]["value"] == "2014-09-01"
assert by["BR25-008"]["value"] == "2021-07-25"
assert by["BR25-030"]["value"] == "0.3049"
assert by["BR25-031"]["value"] == "0.29458"
assert by["BR25-032"]["value"] == "0.29720"
assert by["BR25-036"]["value"] == "not_disclosed"
assert by["BR25-041"]["value"] == "not_acquired"
assert "conditional" in by["BR25-044"]["qualification"]
assert "Potential only" in by["BR25-043"]["qualification"]
print("PASS: 45 source-evidence records; 25 exchangers; 7 branches; 57,225 reported records; dates and model metrics verified.")
print("LIMITATION: published-source QA only; raw CSV not acquired; no independent temporal or exchanger holdout validation.")
