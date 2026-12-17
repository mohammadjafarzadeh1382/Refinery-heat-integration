#!/usr/bin/env python3
"""Validate the Japan four-refinery published-evidence ledger; not raw historian data."""
import csv
from pathlib import Path

path = Path(__file__).with_name("source-evidence.csv")
with path.open(newline="", encoding="utf-8") as handle:
    rows = list(csv.DictReader(handle))

required = {"evidence_id", "source_section", "claim", "value", "unit", "provenance", "qualification"}
assert len(rows) == 35, f"expected 35 evidence rows, got {len(rows)}"
assert set(rows[0]) == required
assert len({r["evidence_id"] for r in rows}) == len(rows)
assert all(all(r[k].strip() for k in required) for r in rows)

by_id = {r["evidence_id"]: r for r in rows}
counts = [int(by_id[f"JPN22-{n:03d}"]["value"]) for n in range(6, 10)]
assert counts == [14, 12, 3, 2]
assert sum(counts) == 31
assert by_id["JPN22-010"]["value"] == "31"
assert by_id["JPN22-026"]["value"] == "0.01"
assert by_id["JPN22-027"]["value"] == "7"
assert by_id["JPN22-028"]["value"] == "3"
assert by_id["JPN22-029"]["value"] == "6"
for n in range(31, 36):
    assert by_id[f"JPN22-{n:03d}"]["value"] in {
        "not_published", "not_disclosed", "not_established"
    }
assert "not 31 plants or raw files" in by_id["JPN22-010"]["qualification"]
print("PASS: 35 evidence records; site counts 14+12+3+2=31; threshold, validation scope and limitations verified.")
print("LIMITATION: published-source QA only; no raw historian rows, cadence or independent plant validation.")
