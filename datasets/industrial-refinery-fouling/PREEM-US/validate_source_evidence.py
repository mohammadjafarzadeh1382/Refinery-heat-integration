#!/usr/bin/env python3
"""Validate Preem/US published summaries and source-evidence ledger."""
import csv
from pathlib import Path
ROOT = Path(__file__).parent

def read(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

evidence = read("source-evidence.csv")
assert len(evidence) == 25
assert len({r["evidence_id"] for r in evidence}) == 25
assert all(all(v.strip() for v in r.values()) for r in evidence)

preem = read("preem-2017-published-operating-summary.csv")
assert len(preem) == 3
by_group = {r["exchanger_group"]: r for r in preem}
assert set(by_group) == {"E45", "E5AB", "E50ABC"}
assert by_group["E45"]["effective_area_per_shell_m2"] == "730"
assert by_group["E5AB"]["effective_area_per_shell_m2"] == "405"
assert by_group["E50ABC"]["effective_area_per_shell_m2"] == "260"

events = read("us-refinery-cleaning-events.csv")
assert len(events) == 5
assert [r["event_id"] for r in events] == ["A", "B", "C", "D", "E"]
assert events[-1]["cleaning_method"].lower().find("hydro") >= 0
assert "2009-01-02" in str(events[-1])

by = {r["evidence_id"]: r for r in evidence}
assert by["PU-010"]["value"] == "2015-08-09"
assert by["PU-013"]["value"] == "2015-10-07"
assert by["PU-017"]["value"] == "3"
assert by["PU-023"]["value"] == "present"
assert by["PU-024"]["value"] == "not_publicly_obtained"

print("PASS: 25 source-evidence rows; 3 Preem exchanger-group summaries; 5 US cleaning events; dates and case boundaries verified.")
print("LIMITATION: published summaries only; no raw Historian rows; Preem derived properties include ±10% pressure-drop uncertainty; US bypass events partly unrecorded.")
