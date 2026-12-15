#!/usr/bin/env python3
"""Validate canonical HEN stream data without treating derived values as independent evidence.

Input: datasets/normalized/core-streams-canonical-v1.csv
Output: datasets/normalized/validation-generated.csv

Only rows with source-reported CP, source-reported Q and a sensible-heat
service are independently checked. The script is intentionally conservative:
blank/missing values, phase-change rows, derived CP and derived Q are not
silently accepted as direct validation evidence.
"""
from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path
from typing import Dict, Iterable, List


DIRECT_CP_BASIS = {
    "reported_in_source_table",
    "reported_in_source_figure",
    "reported_in_source_table_crosswalked",
}
DIRECT_DUTY_BASIS = {
    "source_table",
    "reported_in_source_table",
    "reported_in_source_figure",
    "process_to_process_exchanger_duty",
}
PHASE_FLAGS = {
    "phase_change_or_isothermal",
    "isothermal",
    "condensing_isothermal",
    "evaporating_isothermal",
}


def as_float(value: str) -> float | None:
    if value is None or value.strip() == "":
        return None
    try:
        x = float(value)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def classify(row: Dict[str, str], tolerance_pct: float) -> Dict[str, str]:
    cp_basis = row.get("cp_basis", "")
    duty_basis = row.get("duty_basis", "")
    phase = (row.get("phase_or_service", "") or "").strip().lower()
    q = as_float(row.get("heat_duty_kW", ""))
    cp = as_float(row.get("cp_kW_per_K", ""))
    ts = as_float(row.get("supply_temperature_C", ""))
    tt = as_float(row.get("target_temperature_C", ""))

    base = {
        "dataset_id": row.get("dataset_id", ""),
        "stream_id": row.get("stream_id", ""),
        "stream_role": row.get("stream_role", ""),
        "source_file": row.get("source_file", ""),
        "source_table": row.get("source_table", ""),
        "q_source_kW": "" if q is None else f"{q:.10g}",
        "cp_source_kW_per_K": "" if cp is None else f"{cp:.10g}",
        "deltaT_K": "" if ts is None or tt is None else f"{abs(ts-tt):.10g}",
        "q_calculated_kW": "",
        "relative_difference_percent": "",
        "independent_check": "no",
        "status": "",
        "note": "",
    }

    if any(flag in phase for flag in PHASE_FLAGS):
        base["status"] = "EXCLUDED_PHASE_CHANGE"
        base["note"] = "Sensible-heat CP*deltaT validation is not applicable."
        return base

    if cp_basis not in DIRECT_CP_BASIS:
        base["status"] = "NOT_INDEPENDENT_CP_DERIVED_OR_UNAVAILABLE"
        base["note"] = f"cp_basis={cp_basis!r}; do not treat as an independent CP measurement."
        return base

    if duty_basis not in DIRECT_DUTY_BASIS:
        base["status"] = "NOT_INDEPENDENT_DUTY_DERIVED_OR_UNAVAILABLE"
        base["note"] = f"duty_basis={duty_basis!r}; heat duty is not an independent source value."
        return base

    if None in (q, cp, ts, tt):
        base["status"] = "MISSING_REQUIRED_FIELD"
        return base

    q_calc = cp * abs(ts - tt)
    rel = 100.0 * abs(q_calc - q) / max(abs(q), 1e-12)
    base["q_calculated_kW"] = f"{q_calc:.10g}"
    base["relative_difference_percent"] = f"{rel:.8g}"
    base["independent_check"] = "yes"
    if rel <= tolerance_pct:
        base["status"] = "PASS_ROUNDING"
    elif rel <= 1.0:
        base["status"] = "REVIEW_SMALL_MISMATCH"
    else:
        base["status"] = "FAIL_MAJOR_MISMATCH"
    return base


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("datasets/normalized/core-streams-canonical-v1.csv"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("datasets/normalized/validation-generated.csv"),
    )
    parser.add_argument("--rounding-tolerance-percent", type=float, default=0.1)
    args = parser.parse_args()

    if args.rounding_tolerance_percent < 0:
        raise SystemExit("Tolerance must be non-negative.")
    if not args.input.is_file():
        raise SystemExit(f"Input file not found: {args.input}")

    with args.input.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        required = {
            "dataset_id", "stream_id", "stream_role", "supply_temperature_C",
            "target_temperature_C", "heat_duty_kW", "cp_kW_per_K",
            "cp_basis", "duty_basis", "phase_or_service", "source_file",
            "source_table",
        }
        missing = required.difference(reader.fieldnames or [])
        if missing:
            raise SystemExit(f"Missing required input columns: {sorted(missing)}")
        rows = [classify(row, args.rounding_tolerance_percent) for row in reader]

    args.output.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0]) if rows else [
        "dataset_id", "stream_id", "stream_role", "source_file", "source_table",
        "q_source_kW", "cp_source_kW_per_K", "deltaT_K", "q_calculated_kW",
        "relative_difference_percent", "independent_check", "status", "note",
    ]
    with args.output.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    counts: Dict[str, int] = {}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    print(f"Rows audited: {len(rows)}")
    for status, count in sorted(counts.items()):
        print(f"{status}: {count}")
    print(f"Wrote: {args.output}")


if __name__ == "__main__":
    main()
