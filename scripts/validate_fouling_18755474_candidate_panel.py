#!/usr/bin/env python3
"""Validate session-safe candidate panel construction and its scientific gates."""
import csv, json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "datasets/open-data-2022-plus/validation/18755474/candidate-cohort"

def rows(name):
    with (OUT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

panel = rows("pressure-temperature-candidate-panel.csv")
sessions = rows("session-join-summary.csv")
unmatched_sessions = rows("unmatched-session-inventory.csv")
unmatched_pairs = rows("unmatched-pressure-temperature-pairs.csv")
manifest = json.loads((OUT / "candidate-panel-manifest.json").read_text(encoding="utf-8"))

assert len(sessions) == 11, f"expected 11 matched sessions, got {len(sessions)}"
assert sum(r["side"] == "pressure_only" for r in unmatched_sessions) == 3
assert sum(r["side"] == "temperature_only" for r in unmatched_sessions) == 2
assert len(panel) > 100000, f"candidate panel unexpectedly small: {len(panel)}"

keys = [(r["configuration"], r["session_date"], r["session_period"],
         r["pressure_source_row_1based"], r["temperature_channel"]) for r in panel]
assert len(keys) == len(set(keys)), "duplicate pressure-row/channel pair"
assert all(r["configuration"] in {"SS", "TS"} for r in panel)
assert all(r["scientific_model_training_eligible"] == "false" for r in panel)
assert all(r["data_domain"] == "cement_plant_mobile_particulate_fouling_test_rig" for r in panel)
assert all(abs(float(r["temperature_minus_pressure_time_seconds"])) <= float(r["nearest_match_tolerance_seconds"]) for r in panel)
assert any(float(r["pressure_drop_Pa"]) < 0 for r in panel), "negative pressure readings were not preserved"
assert any("extreme_temperature_candidate" in r["temperature_quality_flag"] for r in panel), "extreme temperature flags were not preserved"
assert manifest["not_a_refinery_dataset"] is True
assert manifest["matched_session_count"] == 11
assert manifest["pressure_only_session_count"] == 3
assert manifest["temperature_only_session_count"] == 2
assert manifest["scientific_model_training_eligible_rows"] == 0
assert manifest["candidate_long_rows"] == len(panel)
print(f"PASS: {len(sessions)} matched sessions; {len(panel):,} candidate long rows; {len(unmatched_sessions)} unmatched sessions; {len(unmatched_pairs)} unmatched pressure/channel pairs; all joins session-safe and model-gated.")
