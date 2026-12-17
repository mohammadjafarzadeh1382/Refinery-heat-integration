#!/usr/bin/env python3
"""Validate sheet-level sampling coverage for the long-form staging layer."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "datasets/processed/quality-and-normalization"
with (BASE / "source-sheet-inventory.csv").open(encoding="utf-8-sig", newline="") as f:
    inventory = list(csv.DictReader(f))
with (BASE / "sampling-coverage-audit.csv").open(encoding="utf-8-sig", newline="") as f:
    audit = list(csv.DictReader(f))

xlsx = [r for r in inventory if r["source_file"].lower().endswith((".xlsx", ".xlsm"))]
partial = [r for r in xlsx if r["coverage_complete"].strip().lower() == "false"]
omitted = sum(max(0, int(r["nonempty_cells"]) - int(r["sampled_cells_retained"])) for r in partial)
assert len(xlsx) == 84, f"expected 84 workbook sheets, found {len(xlsx)}"
assert len(partial) == 21, f"expected 21 sampled/incomplete sheets, found {len(partial)}"
assert omitted == 201579, f"expected 201,579 omitted nonempty cells lower bound, found {omitted}"
assert len(audit) == len(inventory), "sampling audit must cover every inventoried sheet/table"
for r in partial:
    assert int(r["sampled_cells_retained"]) < int(r["nonempty_cells"])
    assert int(r["sampling_limit"]) in {200, 5000}
report = (BASE / "STAGING-SAMPLING-COVERAGE-REPORT.md").read_text(encoding="utf-8")
assert "21" in report and "201,579" in report
print(f"PASS: {len(xlsx)} workbook sheets; {len(partial)} bounded/incomplete; {omitted:,} omitted cells lower bound; all inventory rows represented.")
