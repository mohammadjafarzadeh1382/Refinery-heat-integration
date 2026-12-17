#!/usr/bin/env python3
import csv, json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
contract=json.loads((ROOT/"research-management/CANONICAL-DATA-INTEGRATION-CONTRACT-v1.json").read_text(encoding="utf-8"))
matrix_path=ROOT/"research-management/FOULING-DATASET-INTEGRATION-MATRIX-v1.csv"
with matrix_path.open(encoding="utf-8-sig",newline="") as f:
    rows=list(csv.DictReader(f))
assert contract["schema_version"]=="1.0.0"
assert len(contract["required_lineage_fields"])>=8
assert {"measured","derived","digitized","simulated","synthetic","reported_summary","reconstructed","unknown"}.issubset(set(contract["data_origin"]))
assert len(rows)>=6
ids=[r["dataset_id"] for r in rows]
assert len(ids)==len(set(ids)), "duplicate dataset_id in integration matrix"
for r in rows:
    assert r["dataset_id"].strip()
    assert r["raw_row_level_data_in_repo"] in {"YES","NO"}
    assert r["eligible_for_common_fouling_time_series"]=="NO", "manual review required before changing eligibility"
    assert r["blocking_reason"].strip() and r["next_action"].strip()
    assert "reported_summary" in r["data_origin_classes"] or r["data_origin_classes"]=="measured|derived|reported_summary"
assert contract["timestamp_policy"]["no_inferred_calendar_time"] is True
assert contract["validation_policy"]["split_by_time_before_scaling"] is True
assert contract["fouling_target_policy"]["forbid_target_circularity"] is True
print(f"PASS: contract v{contract['schema_version']}; {len(rows)} distinct fouling source families; all remain correctly gated from common time-series training.")
