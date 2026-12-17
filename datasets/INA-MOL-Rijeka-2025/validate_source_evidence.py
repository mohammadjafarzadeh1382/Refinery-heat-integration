#!/usr/bin/env python3
"""Validate source-attributed INA/MOL Rijeka facts; not raw historian data."""
import csv
from pathlib import Path

p = Path(__file__).with_name("source-evidence.csv")
rows = list(csv.DictReader(p.open(newline="", encoding="utf-8")))
assert len(rows) == 16, len(rows)
assert len({r["evidence_id"] for r in rows}) == 16
assert {r["source_year"] for r in rows} == {"2022", "2025"}
assert all(r["claim"] and r["value"] and r["unit"] and r["provenance"] for r in rows)
by_id = {r["evidence_id"]: r for r in rows}
assert by_id["INA25-003"]["value"] == "61170"
assert by_id["INA25-004"]["value"] == "5"
assert by_id["INA25-006"]["value"] == "6"
assert by_id["INA25-014"]["value"] == "on_request"
assert "approximate" in by_id["INA25-011"]["provenance"]
assert "not direct" in by_id["INA25-012"]["qualification"]
print("PASS: 16 source-evidence records; 2022/2025 lineage; core sample metadata and evidence qualifications verified.")
print("LIMITATION: no raw plant historian rows; source-level QA only.")
