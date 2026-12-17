#!/usr/bin/env python3
"""Repository-wide dataset register integrity check."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "research-management" / "MASTER-DATASET-REGISTER.csv"
REQUIRED = {
    "dataset_id", "dataset_name", "folder", "dataset_class", "site_or_case",
    "source_lineage", "records", "variables", "provenance", "primary_use",
    "qa_status", "industrial_validation_eligible", "raw_time_series_present",
    "licence_status", "known_limitations", "review_status", "last_reviewed",
}

with REGISTER.open(newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    fields = set(reader.fieldnames or [])
    assert REQUIRED.issubset(fields), f"missing columns: {sorted(REQUIRED-fields)}"
    rows = list(reader)

assert rows, "register is empty"
ids = [r["dataset_id"].strip() for r in rows]
assert all(ids), "blank dataset_id"
assert len(ids) == len(set(ids)), "duplicate dataset_id"
assert all(r["dataset_name"].strip() for r in rows), "blank dataset_name"
assert all(r["review_status"].strip() for r in rows), "blank review_status"
assert all(r["raw_time_series_present"].strip() for r in rows), "blank raw_time_series_present"

folder_paths = []
for r in rows:
    paths = [p.strip() for p in r["folder"].split(";") if p.strip()]
    assert paths, f"no folder path for {r['dataset_id']}"
    folder_paths.extend(paths)

missing = [p for p in folder_paths if not (ROOT / p).exists()]
assert not missing, f"registered folder paths do not exist: {missing}"

dataset_root = ROOT / "datasets"
top_dirs = [p for p in dataset_root.iterdir() if p.is_dir()]
represented = {
    d.name for d in top_dirs
    if any(p == f"datasets/{d.name}" or p.startswith(f"datasets/{d.name}/") for p in folder_paths)
}
unrepresented = sorted(d.name for d in top_dirs if d.name not in represented)

status_counts = {}
for r in rows:
    status = r["review_status"].split(";")[0].strip()
    status_counts[status] = status_counts.get(status, 0) + 1

raw_counts = {}
for r in rows:
    value = r["raw_time_series_present"].strip()
    raw_counts[value] = raw_counts.get(value, 0) + 1

print(f"PASS: {len(rows)} unique register records; {len(folder_paths)} registered folder paths; all paths exist.")
print(f"TOP_LEVEL: {len(top_dirs)} dataset directories; {len(represented)} represented; {len(unrepresented)} administrative/unmapped.")
print("UNMAPPED_TOP_LEVEL:", ", ".join(unrepresented))
print("REVIEW_STATUS:", status_counts)
print("RAW_SERIES_STATUS:", raw_counts)
