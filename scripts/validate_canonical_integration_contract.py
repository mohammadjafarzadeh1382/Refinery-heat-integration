#!/usr/bin/env python3
"""Validate the canonical metadata contract and fouling integration gates."""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
contract = json.loads((ROOT / "research-management/CANONICAL-DATA-INTEGRATION-CONTRACT-v1.json").read_text(encoding="utf-8"))
matrix_path = ROOT / "research-management/FOULING-DATASET-INTEGRATION-MATRIX-v1.csv"
with matrix_path.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))

assert contract["schema_version"] == "1.0.0"
assert len(contract["required_lineage_fields"]) >= 8
required_origins = {"measured", "derived", "digitized", "simulated", "synthetic", "reported_summary", "reconstructed", "unknown"}
assert required_origins.issubset(set(contract["data_origin"]))
assert len(rows) >= 6
ids = [r["dataset_id"].strip() for r in rows]
assert all(ids), "blank dataset_id"
assert len(ids) == len(set(ids)), "duplicate dataset_id in integration matrix"

for r in rows:
    ds = r["dataset_id"]
    assert r["raw_row_level_data_in_repo"].strip() in {"YES", "NO"}, f"{ds}: invalid raw-data flag {r['raw_row_level_data_in_repo']!r}"
    assert r["eligible_for_common_fouling_time_series"].strip() == "NO", f"{ds}: manual review required before changing eligibility"
    assert r["blocking_reason"].strip() and r["next_action"].strip(), f"{ds}: missing blocker or next action"
    origins = set(r["data_origin_classes"].split("|"))
    assert origins and origins.issubset(set(contract["data_origin"])), f"{ds}: invalid data-origin vocabulary {origins}"
    assert r["reported_record_count"].strip(), f"{ds}: record-count status must be explicit"
    assert r["equipment_count"].strip(), f"{ds}: equipment-count status must be explicit"

assert contract["timestamp_policy"]["no_inferred_calendar_time"] is True
assert contract["validation_policy"]["split_by_time_before_scaling"] is True
assert contract["fouling_target_policy"]["forbid_target_circularity"] is True
print(f"PASS: contract v{contract['schema_version']}; {len(rows)} distinct fouling source families; matrix fields and provenance vocabularies valid; all remain gated from common time-series training.")
