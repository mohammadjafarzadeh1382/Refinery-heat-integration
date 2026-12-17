#!/usr/bin/env python3
"""Cross-check the generated refinery stream energy-balance screen."""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "datasets/processed/quality-and-normalization/refinery-stream-energy-balance-audit.csv"
with AUDIT.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 223, f"expected 223 source stream records, got {len(rows)}"
counts = Counter(r["audit_status"] for r in rows)
expected = {"pass": 207, "review": 10, "fail": 2, "not_testable": 4}
assert dict(counts) == expected, f"unexpected status counts: {dict(counts)}"

by_key = {(r["dataset_id"], r["stream_id"]): r for r in rows}
for key in [("NYNAS_2011", "5B"), ("NYNAS_2011", "8"), ("NYNAS_2011", "10B"), ("NYNAS_2011", "11B")]:
    assert by_key[key]["audit_status"] == "not_testable", f"{key} must be excluded from constant-Cp screening"
for key in [("NYNAS_2011", "10C"), ("NYNAS_2011", "11A"), ("NYNAS_2011", "11C")]:
    assert by_key[key]["audit_status"] == "review", f"{key} is simulation-derived and must remain a review flag"
for key in [("PINCHCO_CASE23", "C10"), ("ZAWIYA_CDU_2022_RAHOUMA", "C-1")]:
    assert by_key[key]["audit_status"] == "fail", f"{key} has a documented source-level major discrepancy"
for row in rows:
    assert row["source_file"].strip(), f"missing source lineage for {row['dataset_id']}:{row['stream_id']}"
    if row["audit_status"] == "not_testable":
        assert not row["relative_error_percent"], "not-testable rows must not carry a misleading pass/fail percentage"
print("PASS: 223 stream rows; 207 pass, 10 review, 2 fail, 4 not-testable; source-specific applicability rules respected.")
