#!/usr/bin/env python3
"""Validate the Preem LYR 2014 Part II source-table transcriptions."""
from pathlib import Path
import csv, math, json

ROOT = Path(__file__).parent
FILES = {
    "ICR 810": ("ICR-810-table-5-stream-transcription.csv", 19, 12, 7, 239.5, 178.6),
    "MHC 240": ("MHC-240-table-6-stream-transcription.csv", 12, 8, 4, 138.3, 111.6),
}
summary = {}
for unit, spec in FILES.items():
    filename, expected_rows, expected_hot, expected_cold, expected_hot_sum, expected_cold_sum = spec
    with (ROOT / filename).open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        expected_columns = [
            "dataset_family", "source_report", "source_doi_or_url", "source_table",
            "printed_page", "process_unit", "stream_description_source_literal",
            "stream_type_source_literal", "inlet_temperature_C", "target_temperature_C",
            "heat_duty_MW", "data_origin", "source_note"
        ]
        assert reader.fieldnames == expected_columns, (unit, reader.fieldnames)
        rows = list(reader)
    assert len(rows) == expected_rows, (unit, len(rows), expected_rows)
    assert all(None not in r and all(v is not None for v in r.values()) for r in rows), f"Malformed short CSV row in {unit}"
    assert all(r["process_unit"] == unit for r in rows)
    assert all(r["source_table"] == ("Table 5" if unit == "ICR 810" else "Table 6") for r in rows)
    for r in rows:
        for key in ("inlet_temperature_C", "target_temperature_C", "heat_duty_MW"):
            value = float(r[key])
            assert math.isfinite(value), (unit, r, key)
            assert value >= 0
    hot = [r for r in rows if r["stream_type_source_literal"] == "Hot"]
    cold = [r for r in rows if r["stream_type_source_literal"] == "Cold"]
    assert len(hot) == expected_hot
    assert len(cold) == expected_cold
    hot_sum = round(sum(float(r["heat_duty_MW"]) for r in hot), 6)
    cold_sum = round(sum(float(r["heat_duty_MW"]) for r in cold), 6)
    assert hot_sum == expected_hot_sum, (unit, hot_sum)
    assert cold_sum == expected_cold_sum, (unit, cold_sum)
    summary[unit] = {
        "rows": len(rows), "hot_rows": len(hot), "cold_rows": len(cold),
        "hot_duty_sum_MW": hot_sum, "cold_duty_sum_MW": cold_sum,
        "unclosed_sum_difference_MW": round(hot_sum-cold_sum, 6)
    }

icr = (ROOT / FILES["ICR 810"][0]).read_text(encoding="utf-8-sig")
mhc = (ROOT / FILES["MHC 240"][0]).read_text(encoding="utf-8-sig")
assert "R-1802 to V-8102" in icr
assert "fictional cooler" in mhc.lower() or "calculated/potential" in mhc.lower()
assert "H-2401 Flue gas, after heater" in mhc
print(json.dumps({"status":"PASS","total_rows":31,"units":summary,
                  "note":"source transcription integrity only; no physical balance closure or licence clearance claimed"},
                 indent=2))
