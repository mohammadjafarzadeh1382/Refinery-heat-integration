#!/usr/bin/env python3
"""Validate compressed candidate-panel shards, joins and scientific gates."""
import csv, gzip, hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "datasets/open-data-2022-plus/validation/18755474/candidate-cohort"

def rows(name):
    with (OUT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

sessions = rows("session-join-summary.csv")
unmatched_sessions = rows("unmatched-session-inventory.csv")
unmatched_pairs = rows("unmatched-pressure-temperature-pairs.csv")
manifest = json.loads((OUT / "candidate-panel-manifest.json").read_text(encoding="utf-8"))
assert len(sessions) == 11, f"expected 11 matched sessions, got {len(sessions)}"
assert sum(r["side"] == "pressure_only" for r in unmatched_sessions) == 3
assert sum(r["side"] == "temperature_only" for r in unmatched_sessions) == 2
assert manifest["not_a_refinery_dataset"] is True
assert manifest["matched_session_count"] == 11
assert manifest["pressure_only_session_count"] == 3
assert manifest["temperature_only_session_count"] == 2
assert manifest["scientific_model_training_eligible_rows"] == 0

shards = manifest["shards"]
assert shards and len({x["file"] for x in shards}) == len(shards)
keys = set()
total = 0
negative_pressure_rows = 0
extreme_temperature_rows = 0
for item in shards:
    path = OUT / item["file"]
    assert path.is_file(), f"missing panel shard: {item['file']}"
    assert path.stat().st_size == item["compressed_bytes"]
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == item["sha256"], f"SHA-256 mismatch: {item['file']}"
    with gzip.open(path, "rt", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        count = 0
        for r in reader:
            key = (r["configuration"], r["session_date"], r["session_period"],
                   r["pressure_source_row_1based"], r["temperature_channel"])
            assert key not in keys, f"duplicate pressure-row/channel pair: {key}"
            keys.add(key)
            assert r["configuration"] in {"SS", "TS"}
            assert r["scientific_model_training_eligible"] == "false"
            assert r["data_domain"] == "cement_plant_mobile_particulate_fouling_test_rig"
            assert abs(float(r["temperature_minus_pressure_time_seconds"])) <= float(r["nearest_match_tolerance_seconds"])
            if float(r["pressure_drop_Pa"]) < 0:
                negative_pressure_rows += 1
            if "extreme_temperature_candidate" in r["temperature_quality_flag"]:
                extreme_temperature_rows += 1
            count += 1
    assert count == item["rows"], f"row-count mismatch: {item['file']}"
    assert item["last_row"] == item["first_row"] + item["rows"] - 1
    total += count

assert total > 100000, f"candidate panel unexpectedly small: {total}"
assert total == manifest["candidate_long_rows"]
assert negative_pressure_rows > 0, "negative pressure readings were not preserved"
assert extreme_temperature_rows > 0, "extreme temperature flags were not preserved"
print(f"PASS: {len(shards)} compressed shards; {total:,} candidate pairs; 11 matched sessions; 3 pressure-only and 2 temperature-only sessions; {len(unmatched_pairs)} unmatched pressure/channel pairs; all joins session-safe and model-gated.")
