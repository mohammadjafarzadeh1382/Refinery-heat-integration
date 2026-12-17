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
assert "fictional/assumed cooler" in mhc.lower()
assert "H-2401 Flue gas, after heater" in mhc

# Cross-source lineage audit against the 2015 HCU thesis transcription.
HCU = ROOT.parents[1] / "Preem-LYR-HCU-2015-transcription"
def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))
hcu_streams = read_csv(HCU / "streams-table-9-1-source-transcription.csv")
hcu_temps = read_csv(HCU / "temperature-measurements-table-9-2-source-transcription.csv")
crosswalk = read_csv(ROOT / "ICR-810-2014-vs-HCU-2015-LINEAGE-CROSSWALK.csv")
assert len(hcu_streams) == 19
assert len(hcu_temps) == 32
assert len(crosswalk) == 19
assert all(None not in row and all(v is not None for v in row.values()) for row in hcu_streams+hcu_temps+crosswalk)
assert len({r["stream_id"] for r in hcu_streams}) == 19
assert len({r["temperature_variable"] for r in hcu_temps}) == 32
assert sum("/" in r["measured_temperature_source_literal_C"] for r in hcu_temps) == 4
assert all(r["estimate_highlight_flag"] == "NOT_ASSESSED_FROM_TEXT_EXTRACTION" for r in hcu_temps)
assert {r["stream_id"] for r in hcu_streams if "truncation" in r["source_extraction_note"].lower()} == {"810-5B", "810-16"}
assert sum(r["tin_2015_rounds_to_2014_integer"].lower() == "true" for r in crosswalk) == 19
assert sum(r["target_2015_rounds_to_2014_integer"].lower() == "true" for r in crosswalk) == 19
assert sum(r["duty_2015_rounds_to_2014_0p1MW"].lower() == "true" for r in crosswalk) == 18
duty_exceptions = [r for r in crosswalk if r["duty_2015_rounds_to_2014_0p1MW"].lower() != "true"]
assert len(duty_exceptions) == 1 and duty_exceptions[0]["hcu_2015_stream_id"] == "810-5B"
assert abs(float(duty_exceptions[0]["duty_delta_2015_minus_2014_MW"]) - 0.06435) < 1e-8

print(json.dumps({"status":"PASS","part_ii_rows":31,"hcu_thesis_stream_rows":19,
                  "hcu_temperature_rows":32,"crosswalk_rows":19,
                  "tin_rounding_matches":19,"target_rounding_matches":19,
                  "duty_rounding_matches":18,"duty_exception":"810-5B +0.06435 MW",
                  "units":summary,
                  "note":"transcription and lineage QA only; not physical balance closure or licence clearance"},
                 indent=2))
