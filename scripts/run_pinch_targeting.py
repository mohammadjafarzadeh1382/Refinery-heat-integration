#!/usr/bin/env python3
"""Deterministic constant-CP pinch targeting analysis for published stream tables.

Implements the Problem Table Algorithm (PTA): temperature shifting, interval
heat balances, heat cascade, minimum utilities and pinch temperatures.
This is a targeting calculation, not HEN topology synthesis or plant validation.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
from typing import Iterable

ROOT = Path(__file__).resolve().parents[1]
CASE_FILES = {
    "zawia-reformer-2026": (
        "datasets/Zawia-refinery-2026/processed/streams.csv",
        "stream_type", "heat_capacity_flow_kW_per_K",
    ),
    "shiraz-distillation-2016": (
        "datasets/Shiraz-refinery-distillation-2016/processed/published-stream-table.csv",
        "stream_type", "FCP_kW_per_K",
    ),
    "zawiya-cdu-2026": (
        "datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv",
        "stream_type", "heat_capacity_flow_kW_per_K",
    ),
}


def read_streams(path: Path, type_col: str, cp_col: str) -> list[dict]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    streams = []
    for row in rows:
        kind = row[type_col].strip().lower()
        if kind not in {"hot", "cold"}:
            raise ValueError(f"Unknown stream type {kind!r} in {path}")
        ts, tt, cp = (float(row[k]) for k in (
            "supply_temperature_C", "target_temperature_C", cp_col
        ))
        if cp <= 0 or ts == tt:
            raise ValueError(f"Invalid CP or zero temperature span: {row}")
        if kind == "hot" and ts <= tt:
            raise ValueError(f"Hot stream must cool: {row}")
        if kind == "cold" and ts >= tt:
            raise ValueError(f"Cold stream must heat: {row}")
        streams.append({
            "stream_id": row.get("stream_id") or row.get("stream_number") or "",
            "stream_type": kind, "supply": ts, "target": tt, "cp": cp,
        })
    if not streams or not any(s["stream_type"] == "hot" for s in streams) or not any(
        s["stream_type"] == "cold" for s in streams
    ):
        raise ValueError("At least one hot and one cold stream are required")
    return streams


def solve_pta(streams: list[dict], dtmin: float) -> tuple[dict, list[dict], list[dict]]:
    if dtmin < 0:
        raise ValueError("DeltaTmin must be non-negative")
    half = dtmin / 2.0
    shifted = []
    for s in streams:
        shift = -half if s["stream_type"] == "hot" else half
        shifted.append({**s, "shift_supply": s["supply"] + shift,
                        "shift_target": s["target"] + shift})
    bounds = sorted({v for s in shifted for v in (s["shift_supply"], s["shift_target"])},
                    reverse=True)
    intervals = []
    cascade = [0.0]
    for upper, lower in zip(bounds, bounds[1:]):
        width = upper - lower
        hot_cp = sum(s["cp"] for s in shifted if s["stream_type"] == "hot"
                     and s["shift_supply"] >= upper - 1e-10
                     and s["shift_target"] <= lower + 1e-10)
        cold_cp = sum(s["cp"] for s in shifted if s["stream_type"] == "cold"
                      and s["shift_supply"] <= lower + 1e-10
                      and s["shift_target"] >= upper - 1e-10)
        hot_heat, cold_heat = hot_cp * width, cold_cp * width
        net = hot_heat - cold_heat
        cascade.append(cascade[-1] + net)
        intervals.append({
            "shifted_upper_C": upper, "shifted_lower_C": lower,
            "interval_width_K": width, "hot_CP_kW_K": hot_cp,
            "cold_CP_kW_K": cold_cp, "hot_heat_kW": hot_heat,
            "cold_heat_kW": cold_heat, "net_heat_kW": net,
            "raw_cascade_kW": cascade[-1],
        })
    qhmin = max(0.0, -min(cascade))
    adjusted = [v + qhmin for v in cascade]
    qcmin = adjusted[-1]
    pinch_bounds = [bounds[i] for i, v in enumerate(adjusted)
                    if abs(v) <= max(1e-7, 1e-10 * max(1.0, qhmin, qcmin))]
    total_hot = sum(s["cp"] * (s["supply"] - s["target"])
                    for s in streams if s["stream_type"] == "hot")
    total_cold = sum(s["cp"] * (s["target"] - s["supply"])
                     for s in streams if s["stream_type"] == "cold")
    heat_recovery = total_cold - qhmin
    energy_residual = (total_hot + qhmin) - (total_cold + qcmin)
    summary = {
        "deltaTmin_C": dtmin, "hot_utility_min_kW": qhmin,
        "cold_utility_min_kW": qcmin, "maximum_heat_recovery_kW": heat_recovery,
        "total_hot_process_duty_kW": total_hot,
        "total_cold_process_duty_kW": total_cold,
        "energy_balance_residual_kW": energy_residual,
        "pinch_shifted_temperatures_C": pinch_bounds,
        "pinch_hot_temperatures_C": [v + half for v in pinch_bounds],
        "pinch_cold_temperatures_C": [v - half for v in pinch_bounds],
    }
    for i, row in enumerate(intervals):
        row["cascade_after_hot_utility_kW"] = adjusted[i + 1]
    return summary, intervals, [
        {"boundary_shifted_C": t, "raw_cascade_kW": cascade[i],
         "adjusted_cascade_kW": adjusted[i]}
        for i, t in enumerate(bounds)
    ]


def write_csv(path: Path, rows: Iterable[dict]) -> None:
    rows = list(rows)
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def run_case(case_id: str, dtmins: list[float]) -> dict:
    rel, type_col, cp_col = CASE_FILES[case_id]
    input_path = ROOT / rel
    raw = input_path.read_bytes()
    streams = read_streams(input_path, type_col, cp_col)
    out_dir = ROOT / "outputs" / "pta-v1" / case_id
    summaries, all_intervals, all_cascade = [], [], []
    for dtmin in dtmins:
        summary, intervals, cascade = solve_pta(streams, dtmin)
        summary.update({"case_id": case_id, "input_path": rel,
                        "input_sha256": hashlib.sha256(raw).hexdigest(),
                        "stream_count": len(streams)})
        summaries.append(summary)
        for row in intervals:
            all_intervals.append({"case_id": case_id, "deltaTmin_C": dtmin, **row})
        for row in cascade:
            all_cascade.append({"case_id": case_id, "deltaTmin_C": dtmin, **row})
    write_csv(out_dir / "target-summary.csv", summaries)
    write_csv(out_dir / "interval-balances.csv", all_intervals)
    write_csv(out_dir / "heat-cascade.csv", all_cascade)
    return {"case_id": case_id, "streams": len(streams), "summaries": summaries}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases", nargs="+", choices=sorted(CASE_FILES),
                        default=sorted(CASE_FILES))
    parser.add_argument("--dtmins", nargs="+", type=float,
                        default=[10, 15, 20, 25, 30])
    args = parser.parse_args()
    results = [run_case(case, args.dtmins) for case in args.cases]
    report = {"method": "constant-CP Problem Table Algorithm",
              "status": "COMPUTED; requires independent benchmark verification",
              "cases": results}
    out = ROOT / "outputs" / "pta-v1" / "run-manifest.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
