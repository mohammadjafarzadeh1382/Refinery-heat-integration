#!/usr/bin/env python3
"""One-at-a-time printed-resolution sensitivity for the Zawiya CDU PTA case."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from dataclasses import asdict, replace
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pta import Stream, analyze_streams, load_streams_csv  # noqa: E402

SOURCE = ROOT / "datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv"
OUT = ROOT / "results/oat-sensitivity"
DTMIN_C = 20.0
EXPERIMENT_ID = "EXP-13"
EXPECTED_STREAMS = 9
METRICS = {
    "QHmin_kW": ("minimum_hot_utility_QHmin_kW", "minimum_hot_utility_QHmin_kW"),
    "QCmin_kW": ("minimum_cold_utility_QCmin_kW", "minimum_cold_utility_QCmin_kW"),
    "heat_recovery_kW": ("maximum_process_heat_recovery_kW", "maximum_process_heat_recovery_kW"),
    "total_hot_duty_kW": ("total_hot_process_duty_kW", "total_hot_process_duty_kW"),
    "total_cold_duty_kW": ("total_cold_process_duty_kW", "total_cold_process_duty_kW"),
}

def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def resolution_half_unit(raw: str) -> float:
    token = raw.strip()
    if not token:
        raise ValueError("Empty source field")
    decimals = len(token.split(".", 1)[1]) if "." in token else 0
    return 0.5 * (10.0 ** (-decimals))

def read_raw_rows(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader), list(reader.fieldnames or [])

def metric_values(result):
    targets = result["targets"]
    return {name: float(targets[key]) for name, (_, key) in METRICS.items()}

def main() -> int:
    raw_rows, headers = read_raw_rows(SOURCE)
    streams, metadata = load_streams_csv(SOURCE)
    if len(streams) != EXPECTED_STREAMS:
        raise SystemExit(f"Expected {EXPECTED_STREAMS} streams, found {len(streams)}")
    if len(raw_rows) != len(streams):
        raise SystemExit("Raw CSV row count differs from parsed PTA stream count")

    baseline_result = analyze_streams(
        streams, DTMIN_C, case_id="ZAWIYA_CDU_2026_EXP13_BASELINE",
        input_metadata={**metadata, "source_table_blob_sha1": "43756ac2f8000cfc8e6afa002b7a5a6ef28bee08"},
    )
    baseline = metric_values(baseline_result)
    rows = []
    excluded = []

    # Preserve source row order for auditability; one parameter changes per run.
    for raw, original in zip(raw_rows, streams):
        fields = [
            ("CP_kW_per_K", "heat_capacity_flow_kW_per_K", original.CP_kW_per_K),
            ("supply_temperature_C", "supply_temperature_C", original.supply_temperature_C),
            ("target_temperature_C", "target_temperature_C", original.target_temperature_C),
        ]
        for parameter, raw_column, base_value in fields:
            half = resolution_half_unit(raw[raw_column])
            low_value, high_value = base_value - half, base_value + half
            # Do not permit an endpoint to cross the physical hot/cold direction.
            if original.role == "hot":
                valid = (low_value >= original.target_temperature_C if parameter == "supply_temperature_C" else
                         high_value <= original.supply_temperature_C if parameter == "target_temperature_C" else True)
            else:
                valid = (high_value <= original.target_temperature_C if parameter == "supply_temperature_C" else
                         low_value >= original.supply_temperature_C if parameter == "target_temperature_C" else True)
            if not valid or (parameter == "CP_kW_per_K" and low_value <= 0):
                excluded.append({"stream_id": original.stream_id, "parameter": parameter,
                                 "reason": "perturbation endpoint violates stream direction or positive-CP constraint"})
                continue

            low_stream = replace(original, **{parameter: low_value})
            high_stream = replace(original, **{parameter: high_value})
            low_streams = [low_stream if s.stream_id == original.stream_id else s for s in streams]
            high_streams = [high_stream if s.stream_id == original.stream_id else s for s in streams]
            low_result = analyze_streams(low_streams, DTMIN_C, case_id=f"EXP13_{original.stream_id}_{parameter}_LOW")
            high_result = analyze_streams(high_streams, DTMIN_C, case_id=f"EXP13_{original.stream_id}_{parameter}_HIGH")
            low_metrics, high_metrics = metric_values(low_result), metric_values(high_result)
            record = {
                "stream_id": original.stream_id, "role": original.role,
                "parameter": parameter, "source_column": raw_column,
                "baseline_input": base_value, "half_display_unit": half,
                "low_input": low_value, "high_input": high_value,
                "low_energy_identity_residual_kW": low_result["targets"]["energy_identity_residual_kW"],
                "high_energy_identity_residual_kW": high_result["targets"]["energy_identity_residual_kW"],
            }
            for metric, base in baseline.items():
                record[f"baseline_{metric}"] = base
                record[f"low_{metric}"] = low_metrics[metric]
                record[f"high_{metric}"] = high_metrics[metric]
                record[f"delta_low_{metric}"] = low_metrics[metric] - base
                record[f"delta_high_{metric}"] = high_metrics[metric] - base
                record[f"max_abs_delta_{metric}"] = max(abs(low_metrics[metric] - base), abs(high_metrics[metric] - base))
            rows.append(record)

    OUT.mkdir(parents=True, exist_ok=True)
    csv_path = OUT / "ZAWIYA-CDU-OAT-DETAIL-2026-12-18.csv"
    fields = list(rows[0].keys()) if rows else []
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    rankings = {}
    for metric in baseline:
        rankings[metric] = [
            {"stream_id": r["stream_id"], "role": r["role"], "parameter": r["parameter"],
             "max_abs_delta": r[f"max_abs_delta_{metric}"],
             "delta_low": r[f"delta_low_{metric}"], "delta_high": r[f"delta_high_{metric}"]}
            for r in sorted(rows, key=lambda x: x[f"max_abs_delta_{metric}"], reverse=True)
        ]
    payload = {
        "experiment_id": EXPERIMENT_ID,
        "title": "Zawiya CDU one-at-a-time printed-resolution sensitivity",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "case_id": "ZAWIYA_CDU_2026",
        "delta_T_min_C": DTMIN_C,
        "source": {
            "path": SOURCE.relative_to(ROOT).as_posix(),
            "sha256": sha256(SOURCE),
            "git_blob_sha1": "43756ac2f8000cfc8e6afa002b7a5a6ef28bee08",
            "stream_count": len(streams),
            "row_count": len(raw_rows),
        },
        "method": {
            "design": "one factor at a time; all other source fields fixed at printed baseline",
            "perturbation": "each individual CP or endpoint temperature changed by plus/minus half of its last displayed decimal unit",
            "runs": len(rows) * 2,
            "parameter_count": len(rows),
            "temperature_resolution": "integer °C fields: ±0.5 °C",
            "CP_resolution": "per-cell half of the last displayed decimal unit; values vary with source formatting",\n            "CP_half_display_unit_by_stream": {s.stream_id: resolution_half_unit(raw["heat_capacity_flow_kW_per_K"]) for s, raw in zip(streams, raw_rows)},
            "classification": "printed-rounding resolution sensitivity only; not empirical measurement uncertainty",
        },
        "baseline": baseline,
        "baseline_energy_identity_residual_kW": baseline_result["targets"]["energy_identity_residual_kW"],
        "rankings_by_metric": rankings,
        "excluded_parameters": excluded,
        "limitations": [
            "The OAT design changes one source field at a time and does not estimate interactions among rounding perturbations.",
            "Perturbation bounds represent half of the last displayed digit, not instrument accuracy or process variability.",
            "The source table is a published steady-state case; this is not raw-Historian or independent plant validation.",
            "PTA assumes constant heat-capacity flow and sensible-heat streams.",
            "Rankings are metric-specific and are not normalized across unlike input units.",
        ],
    }
    json_path = OUT / "EXP-13-ZAWIYA-CDU-OAT-2026-12-18.json"
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    if len(rows) != 27 or payload["method"]["runs"] != 54:
        raise SystemExit(f"Expected 27 OAT parameters / 54 perturbation runs; got {len(rows)} / {payload['method']['runs']}")
    max_residual = max(
        abs(float(r[k])) for r in rows for k in ("low_energy_identity_residual_kW", "high_energy_identity_residual_kW")
    )
    if max_residual > 1e-7:
        raise SystemExit(f"Energy identity residual exceeds tolerance: {max_residual}")
    print(json.dumps({"experiment_id": EXPERIMENT_ID, "parameter_count": len(rows),
                      "perturbation_runs": payload["method"]["runs"],
                      "max_abs_energy_identity_residual_kW": max_residual,
                      "outputs": [csv_path.relative_to(ROOT).as_posix(), json_path.relative_to(ROOT).as_posix()]}, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
