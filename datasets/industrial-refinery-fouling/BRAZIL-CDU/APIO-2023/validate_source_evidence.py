#!/usr/bin/env python3
"""Validate Apio et al. (2023) source evidence; not refinery measurements."""
import csv
from pathlib import Path

p = Path(__file__).with_name("source-evidence.csv")
with p.open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
required = {"evidence_id", "source_section", "claim", "value", "unit", "provenance", "qualification"}
assert len(rows) == 10, len(rows)
assert set(rows[0]) == required
assert len({r["evidence_id"] for r in rows}) == 10
assert all(all(r[k].strip() for k in required) for r in rows)
by = {r["evidence_id"]: r for r in rows}
assert by["APIO23-003"]["value"] == "10.1080/00986445.2023.2202316"
assert by["APIO23-005"]["value"] == "Constrained extended Kalman filter with smoothing"
assert by["APIO23-009"]["value"] == "not_publicly_obtained"
assert by["APIO23-010"]["value"] == "not_disclosed"
print("PASS: 10 source-evidence records; DOI, method and raw-data limitations verified.")
print("LIMITATION: source-level QA only; no raw refinery measurements or independent model reproduction.")
