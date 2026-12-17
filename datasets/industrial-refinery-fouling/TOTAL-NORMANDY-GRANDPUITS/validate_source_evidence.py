#!/usr/bin/env python3
"""Validate the TOTAL Normandy/Grandpuits source-evidence ledger, not raw plant data."""
import csv
from pathlib import Path

p = Path(__file__).with_name("source-evidence.csv")
with p.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
required = {"evidence_id", "source_section", "claim", "value", "unit", "provenance", "qualification"}
assert len(rows) == 24, f"expected 22 evidence rows, got {len(rows)}"
assert set(rows[0]) == required
assert len({r["evidence_id"] for r in rows}) == 24
assert all(all(r[k].strip() for k in required) for r in rows)
by = {r["evidence_id"]: r for r in rows}
assert by["TN-001"]["value"] == "2"
assert by["TN-005"]["value"] == "12"
assert by["TN-010"]["value"] == "illustrative_only"
assert by["TN-015"]["value"] == "preliminary_and_under_validation"
assert by["TN-018"]["value"] == "not_disclosed"
assert by["TN-020"]["value"] == "10.1080/01457632.2021.1963542"
assert by["TN-022"]["value"] == "same_case_family"
assert by["TN-023"]["value"] == "2021-03"
assert by["TN-024"]["value"] == "publication_lineage_only"
print("PASS: 24 source-evidence rows; two distinct sites; Normandy/Grandpuits limits and publication lineage verified.")
print("LIMITATION: source-level QA only; no raw Historian export; Normandy schedule illustrative; Grandpuits hydraulic validation preliminary.")
