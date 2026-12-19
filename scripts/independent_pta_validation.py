#!/usr/bin/env python3
"""Independent interval-integration cross-check for the published refinery PTA cases.

This deliberately does not call pta.analyze_streams to calculate reference targets.
It uses an independently written shifted-interval integration and compares its
outputs with the production PTA engine. It validates algorithmic consistency on
published stream-table transcriptions, not plant sensors or raw Historian data.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pta import load_streams_csv, analyze_streams  # noqa: E402

CASES = [
    ("SHIRAZ_DISTILLATION_2016", "datasets/Shiraz-refinery-distillation-2016/processed/published-stream-table.csv", (22.3,)),
    ("ZAWIA_REFORMER_2026", "datasets/Zawia-refinery-2026/processed/streams.csv", (10.0, 15.0, 20.0, 25.0, 30.0)),
    ("ZAWIYA_CDU_2026", "datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv", (20.0,)),
]

def independent_interval_targets(streams: list[Any], dtmin: float) -> dict[str, Any]:
    """Compute heat cascade using endpoint partition + midpoint membership.

    Different implementation from pta.analyze_streams: no production Interval
    objects, no production boundary helper, and no production cascade outputs.
    """
    if not math.isfinite(dtmin) or dtmin < 0:
        raise ValueError("dtmin must be finite and non-negative")
    shift = dtmin / 2.0
    intervals = []
    endpoints: set[float] = set()
    for s in streams:
        if s.role == "hot":
            lo, hi = sorted((s.supply_temperature_C - shift, s.target_temperature_C - shift))
        else:
            lo, hi = sorted((s.supply_temperature_C + shift, s.target_temperature_C + shift))
        intervals.append((s.role, float(lo), float(hi), float(s.CP_kW_per_K)))
        endpoints.add(float(lo)); endpoints.add(float(hi))
    levels = sorted(endpoints, reverse=True)
    cascade = [0.0]
    net_interval_duties = []
    active_sides = []
    for upper, lower in zip(levels, levels[1:]):
        width = upper - lower
        if width <= 0:
            continue
        midpoint = lower + width / 2.0
        hot_cp = math.fsum(cp for role, lo, hi, cp in intervals
                           if role == "hot" and cp > 0 and lo < midpoint < hi)
        cold_cp = math.fsum(cp for role, lo, hi, cp in intervals
                            if role == "cold" and cp > 0 and lo < midpoint < hi)
        delta_h = (hot_cp - cold_cp) * width
        cascade.append(cascade[-1] + delta_h)
        net_interval_duties.append(delta_h)
        active_sides.append((hot_cp, cold_cp))
    qh = max(0.0, -min(cascade, default=0.0))
    qc = max(0.0, cascade[-1] + qh) if cascade else 0.0
    total_hot = math.fsum(s.duty_kW for s in streams if s.role == "hot")
    total_cold = math.fsum(s.duty_kW for s in streams if s.role == "cold")
    recovery_hot = total_hot - qc
    recovery_cold = total_cold - qh
    recovery = (recovery_hot + recovery_cold) / 2.0
    scale = max(total_hot, total_cold, 1.0)
    tol = max(1e-8, scale * 1e-9)
    if abs(recovery_hot - recovery_cold) > tol:
        raise ArithmeticError("independent heat-recovery identities do not close")
    if min((x + qh for x in cascade), default=0.0) < -tol:
        raise ArithmeticError("independent adjusted cascade is negative")
    pinch_levels = []
    for i, level in enumerate(levels[1:-1], start=1):
        if abs(cascade[i] + qh) <= tol:
            midpoint = level
            hot_cp = math.fsum(cp for role, lo, hi, cp in intervals
                               if role == "hot" and cp > 0 and lo <= midpoint <= hi)
            cold_cp = math.fsum(cp for role, lo, hi, cp in intervals
                                if role == "cold" and cp > 0 and lo <= midpoint <= hi)
            if hot_cp > 0 and cold_cp > 0:
                pinch_levels.append(level)
    return {
        "QHmin_kW": qh, "QCmin_kW": qc, "heat_recovery_kW": recovery,
        "total_hot_duty_kW": total_hot, "total_cold_duty_kW": total_cold,
        "energy_identity_residual_kW": (total_hot - total_cold) - (qc - qh),
        "minimum_adjusted_cascade_kW": min((x + qh for x in cascade), default=0.0),
        "internal_pinch_shifted_temperatures_C": pinch_levels,
        "interval_count": len(net_interval_duties),
        "tolerance_kW": tol,
    }

def run() -> dict[str, Any]:
    rows = []
    for case_id, relpath, dt_values in CASES:
        path = ROOT / relpath
        streams, meta = load_streams_csv(path)
        for dt in dt_values:
            ref = independent_interval_targets(streams, dt)
            engine = analyze_streams(streams, dt, case_id=case_id)
            t = engine["targets"]
            comparisons = {
                "QHmin_abs_diff_kW": abs(ref["QHmin_kW"] - t["minimum_hot_utility_QHmin_kW"]),
                "QCmin_abs_diff_kW": abs(ref["QCmin_kW"] - t["minimum_cold_utility_QCmin_kW"]),
                "heat_recovery_abs_diff_kW": abs(ref["heat_recovery_kW"] - t["maximum_process_heat_recovery_kW"]),
                "total_hot_duty_abs_diff_kW": abs(ref["total_hot_duty_kW"] - t["total_hot_process_duty_kW"]),
                "total_cold_duty_abs_diff_kW": abs(ref["total_cold_duty_kW"] - t["total_cold_process_duty_kW"]),
            }
            max_diff = max(comparisons.values())
            rows.append({
                "case_id": case_id, "input_path": relpath, "input_sha256": meta["sha256"],
                "delta_T_min_C": dt, "stream_count": len(streams),
                "independent": ref,
                "production_engine": {
                    "QHmin_kW": t["minimum_hot_utility_QHmin_kW"],
                    "QCmin_kW": t["minimum_cold_utility_QCmin_kW"],
                    "heat_recovery_kW": t["maximum_process_heat_recovery_kW"],
                    "total_hot_duty_kW": t["total_hot_process_duty_kW"],
                    "total_cold_duty_kW": t["total_cold_process_duty_kW"],
                    "energy_identity_residual_kW": t["energy_identity_residual_kW"],
                },
                "absolute_differences": comparisons,
                "max_absolute_difference_kW": max_diff,
                "status": "PASS" if max_diff <= max(ref["tolerance_kW"], 1e-7) else "FAIL",
            })
    return {
        "validation_id": "INDEPENDENT-PTA-INTERVAL-CROSSCHECK-v1",
        "method": "independent shifted-interval midpoint integration versus production PTA engine",
        "case_count": len(CASES), "execution_count": len(rows),
        "status": "PASS" if all(r["status"] == "PASS" for r in rows) else "FAIL",
        "claim_boundary": [
            "This is an independent algorithmic cross-implementation check on published stream-table transcriptions.",
            "The same source inputs are used by both implementations; this is not independent source-data validation.",
            "It is not raw Historian, sensor-level, temporal fouling, or field validation.",
            "Zawia Reformer five ΔTmin runs are one refinery case, not five independent sites.",
            "Zawiya CDU is one site lineage; publication versions are not counted as independent refineries.",
        ],
        "results": rows,
    }

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", default="results/validation/INDEPENDENT-PTA-CROSSCHECK-v1.json")
    parser.add_argument("--csv", default="results/validation/INDEPENDENT-PTA-CROSSCHECK-v1.csv")
    args = parser.parse_args()
    result = run()
    json_path, csv_path = ROOT / args.json, ROOT / args.csv
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    fields = ["case_id", "input_path", "input_sha256", "delta_T_min_C", "stream_count",
              "independent_QHmin_kW", "engine_QHmin_kW", "independent_QCmin_kW",
              "engine_QCmin_kW", "independent_heat_recovery_kW", "engine_heat_recovery_kW",
              "max_absolute_difference_kW", "status"]
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader()
        for r in result["results"]:
            writer.writerow({
                "case_id": r["case_id"], "input_path": r["input_path"], "input_sha256": r["input_sha256"],
                "delta_T_min_C": r["delta_T_min_C"], "stream_count": r["stream_count"],
                "independent_QHmin_kW": r["independent"]["QHmin_kW"],
                "engine_QHmin_kW": r["production_engine"]["QHmin_kW"],
                "independent_QCmin_kW": r["independent"]["QCmin_kW"],
                "engine_QCmin_kW": r["production_engine"]["QCmin_kW"],
                "independent_heat_recovery_kW": r["independent"]["heat_recovery_kW"],
                "engine_heat_recovery_kW": r["production_engine"]["heat_recovery_kW"],
                "max_absolute_difference_kW": r["max_absolute_difference_kW"], "status": r["status"],
            })
    print(json.dumps({"status": result["status"], "execution_count": result["execution_count"],
                      "json": args.json, "csv": args.csv}, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
