#!/usr/bin/env python3
"""Structural and arithmetic checks for the public EPA Component 3 transcriptions.

This validates file shape, record counts, uniqueness and published table totals.
It does not certify the EPA source measurements or independently reproduce EPA QA.
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "processed"


def read_csv(name: str, expected_columns: int, expected_rows: int) -> list[dict[str, str]]:
    path = DATA / name
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None or len(reader.fieldnames) != expected_columns:
            raise AssertionError(f"{name}: expected {expected_columns} columns; got {reader.fieldnames}")
        rows = list(reader)
    if len(rows) != expected_rows:
        raise AssertionError(f"{name}: expected {expected_rows} data rows; got {len(rows)}")
    if any(None in row for row in rows):
        raise AssertionError(f"{name}: one or more rows have extra fields")
    if any(any(value is None for value in row.values()) for row in rows):
        raise AssertionError(f"{name}: one or more rows have missing fields")
    return rows


def main() -> None:
    facility = read_csv("component3-feed-chemistry-selected-9-records.csv", 32, 9)
    v1 = read_csv("component3-sector-aggregates-table-v1.csv", 7, 16)
    v2 = read_csv("component3-sector-throughput-weighted-aggregates-table-v2.csv", 8, 16)
    v3 = read_csv("component3-sector-facility-count-ranges-table-v3.csv", 7, 24)

    ids = [row["ICR_ID"] for row in facility]
    if len(ids) != len(set(ids)):
        raise AssertionError("Selected facility extract contains duplicate ICR_ID values")

    v1_names = [row["component"] for row in v1]
    if len(v1_names) != len(set(v1_names)):
        raise AssertionError("Table V-1 contains duplicate component rows")
    for row in v1:
        mean = float(row["facility_average_mean"])
        low = float(row["minimum"])
        high = float(row["maximum"])
        if not low <= mean <= high:
            raise AssertionError(f"Table V-1 range inconsistency for {row['component']}")

    grouped = defaultdict(int)
    for row in v3:
        grouped[row["component"]] += int(row["count_of_facilities"])
    expected = {
        "API_gravity": 130,
        "sulfur": 130,
        "chlorine": 126,
        "mercury": 106,
        "lead": 107,
        "nickel": 127,
    }
    if dict(grouped) != expected:
        raise AssertionError(f"Table V-3 grouped facility totals differ: {dict(grouped)}")

    if len({row["component"] for row in v2}) != 16:
        raise AssertionError("Table V-2 expected 16 distinct component records")

    print("EPA Component 3 transcription checks passed.")
    print("Selected Table IV facility rows: 9 (32 columns each)")
    print("Table V-1 records: 16; Table V-2 records: 16; Table V-3 range records: 24")
    print("Table V-3 facility totals: " + ", ".join(f"{key}={value}" for key, value in sorted(grouped.items())))
    print("Note: structural checks only; consult the source memo for its QA and CBI limitations.")


if __name__ == "__main__":
    main()
