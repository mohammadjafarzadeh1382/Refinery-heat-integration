#!/usr/bin/env python3
"""Structural checks for the independent refinery Historian intake package."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REFX = ROOT / "REF-X"

REQUIRED = {
    "HISTORIAN-RAW-DATA-SCHEMA.csv": {
        "dataset_id", "record_id", "timestamp_original", "timestamp_timezone_or_utc_offset",
        "source_tag", "canonical_variable", "raw_value", "raw_unit", "quality_code",
        "missing_flag", "outlier_flag", "imputed_flag", "excluded_flag", "source_sha256",
        "permission_reference",
    },
    "schemas/TAG-DICTIONARY-SCHEMA.csv": {
        "source_tag", "canonical_variable", "measurement_location", "raw_unit",
        "canonical_unit", "expected_cadence", "timezone", "mapping_status",
    },
    "schemas/EVENT-LOG-SCHEMA.csv": {
        "event_id", "event_type", "start_timestamp", "end_timestamp",
        "timestamp_timezone", "source_reference", "verification_status",
    },
    "schemas/LAB-ASSAY-SCHEMA.csv": {
        "sample_id", "sample_timestamp", "property_name", "raw_value", "raw_unit",
        "linked_historian_start", "linked_historian_end", "linkage_rule",
    },
    "schemas/PROPERTY-BASIS-SCHEMA.csv": {
        "property_record_id", "valid_from", "valid_to", "temperature_basis",
        "pressure_basis", "composition_id", "property_name", "calculation_method",
    },
    "schemas/FILE-MANIFEST-SCHEMA.csv": {
        "source_file", "provider_or_owner", "bytes", "sha256", "license_name",
        "permission_reference", "redistribution_allowed", "original_or_derived",
    },
}


def read_csv(path: Path) -> list[list[str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.reader(handle))


def main() -> int:
    for relative, required in REQUIRED.items():
        path = ROOT / relative
        rows = read_csv(path)
        if not rows:
            raise ValueError(f"Empty schema file: {relative}")
        header = rows[0]
        if len(header) != len(set(header)):
            raise ValueError(f"Duplicate columns in {relative}")
        missing = required - set(header)
        if missing:
            raise ValueError(f"Missing columns in {relative}: {sorted(missing)}")
        if len(rows) != 1:
            raise ValueError(f"Schema template must remain header-only before data receipt: {relative}")

    figure_rows = read_csv(REFX / "figure-15-channel-inventory.csv")
    if len(figure_rows) != 11:
        raise ValueError("Figure 15 inventory must contain one header plus ten plotted series.")
    figure_header = figure_rows[0]
    figure = [dict(zip(figure_header, row)) for row in figure_rows[1:]]
    if sum(r["variable"] == "flow_rate" for r in figure) != 5:
        raise ValueError("Expected five plotted inlet flow series.")
    if sum(r["variable"] == "inlet_temperature" for r in figure) != 5:
        raise ValueError("Expected five plotted inlet-temperature series.")
    if any(r["source_status"] != "measured_series_plotted_only" for r in figure):
        raise ValueError("Figure-derived inventory must not be classified as raw time-series data.")

    table3 = read_csv(REFX / "table-3-industrial-heat-exchanger-fouling-cleaning-specifications.csv")
    if len(table3) != 7 or len(table3[0]) != 10:
        raise ValueError("Table 3 transcription must contain six parameters and nine exchanger sections.")

    status = (ROOT / "HISTORIAN-INDEPENDENT-VALIDATION-STATUS-2026-12-16.md").read_text(encoding="utf-8")
    if "BLOCKED" not in status or "No independent historian validation has been run" not in status:
        raise ValueError("Acquisition status must preserve the blocked / not-run boundary.")

    print("PASS: observation schema and five companion schemas are unique, complete and header-only.")
    print("PASS: Figure 15 is explicitly limited to 10 plotted inlet series; Table 3 has 6 parameter rows.")
    print("PASS: package still does not claim raw historian acquisition or independent validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
