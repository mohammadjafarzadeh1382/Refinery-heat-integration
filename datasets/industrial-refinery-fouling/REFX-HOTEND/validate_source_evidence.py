#!/usr/bin/env python3
"""Validate REF-X/Imperial hot-end source-evidence ledger only."""
import csv
from pathlib import Path
p = Path(__file__).with_name("source-evidence.csv")
with p.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
required = {"evidence_id", "source_section", "claim", "value", "unit", "provenance", "qualification"}
assert len(rows) == 24
assert set(rows[0]) == required
assert len({r["evidence_id"] for r in rows}) == 24
assert all(all(r[k].strip() for k in required) for r in rows)
by = {r["evidence_id"]: r for r in rows}
assert by["RX-002"]["value"] == "1240"
assert by["RX-009"]["value"] == "1174"
assert by["RX-010"]["value"] == "445"
assert by["RX-011"]["value"] == "729"
assert by["RX-012"]["value"] == "within_plus_minus_10"
assert by["RX-019"]["value"] == "E04_E02AB_E05AB"
assert by["RX-020"]["value"] == "not_verified"
assert by["RX-022"]["value"] == "CC_BY_NC_ND_4_0"
print("PASS: 24 source-evidence rows; 1,240-day and 1,174-day cases, time split, heat-balance residual and license verified.")
print("LIMITATION: raw historian not acquired; exact row overlap unknown; 2019 validation is same-site temporal prediction, not external-site validation.")
