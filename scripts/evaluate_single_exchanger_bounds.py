#!/usr/bin/env python3
"""Compute isolated single-exchanger duty upper bounds from EXP-18 shifted segments.

This enumerates all same-zone hot/cold segment pairs, not only EXP-19 overlaps.
It assumes constant CP, sensible heat, counter-current flow, and no stream splitting
or interaction with other exchangers. Results are pairwise bounds, not a network.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv"
DEFAULT_OUTPUT = ROOT / "results/hen-screening/EXP-20A-PAIRWISE-SINGLE-EXCHANGER-BOUNDS-2026-12-18.csv"


def zone_segments(rows: list[dict], case_id: str, zone: str, tolerance: float = 1e-9) -> list[dict]:
    selected = []
    for row in rows:
        if row["case_id"] != case_id:
            continue
        low = float(row["shifted_low_C"])
        high = float(row["shifted_high_C"])
        pinch = float(row["pinch_shifted_C"])
        if zone == "above":
            low = max(low, pinch)
        elif zone == "below":
            high = min(high, pinch)
        else:
            raise ValueError(f"Unknown zone: {zone}")
        cp = float(row["CP_kW_per_K"])
        if high - low > tolerance and cp > 0:
            selected.append({
                "stream_id": row["stream_id"],
                "role": row["role"].strip().lower(),
                "cp": cp, "low": low, "high": high,
            })
    return selected


def pairwise_bounds(rows: list[dict], tolerance: float = 1e-9) -> list[dict]:
    output = []
    for case_id in sorted({r["case_id"] for r in rows}):
        for zone in ("above", "below"):
            segments = zone_segments(rows, case_id, zone, tolerance)
            hot = [s for s in segments if s["role"] == "hot"]
            cold = [s for s in segments if s["role"] == "cold"]
            for h in hot:
                for c in cold:
                    terminal_headroom = h["high"] - c["low"]
                    if terminal_headroom <= tolerance:
                        continue
                    hot_available = h["cp"] * (h["high"] - h["low"])
                    cold_available = c["cp"] * (c["high"] - c["low"])
                    terminal_hot_bound = h["cp"] * terminal_headroom
                    terminal_cold_bound = c["cp"] * terminal_headroom
                    q_max = min(hot_available, cold_available,
                                terminal_hot_bound, terminal_cold_bound)
                    if q_max <= tolerance:
                        continue
                    shifted_overlap = min(h["high"], c["high"]) - max(h["low"], c["low"])
                    output.append({
                        "case_id": case_id, "zone": zone,
                        "hot_stream_id": h["stream_id"],
                        "cold_stream_id": c["stream_id"],
                        "hot_CP_kW_per_K": h["cp"],
                        "cold_CP_kW_per_K": c["cp"],
                        "hot_shifted_low_C": h["low"],
                        "hot_shifted_high_C": h["high"],
                        "cold_shifted_low_C": c["low"],
                        "cold_shifted_high_C": c["high"],
                        "shifted_overlap_width_K": max(0.0, shifted_overlap),
                        "terminal_headroom_K": terminal_headroom,
                        "hot_available_duty_kW": hot_available,
                        "cold_available_duty_kW": cold_available,
                        "terminal_hot_duty_bound_kW": terminal_hot_bound,
                        "terminal_cold_duty_bound_kW": terminal_cold_bound,
                        "single_exchanger_Qmax_kW": q_max,
                        "status": "PAIRWISE_UPPER_BOUND_NOT_NETWORK_ALLOCATION",
                    })
    return output


def _csv_value(value):
    return format(value, ".12g") if isinstance(value, float) else value


def write_output(rows: list[dict], path: Path) -> None:
    if not rows:
        raise ValueError("No feasible pairwise bounds to write")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows([{k: _csv_value(v) for k, v in row.items()} for row in rows])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    with args.input.open("r", encoding="utf-8-sig", newline="") as handle:
        source_rows = list(csv.DictReader(handle))
    result = pairwise_bounds(source_rows)
    write_output(result, args.output)
    print(f"Wrote {len(result)} same-zone single-exchanger upper bounds to {args.output}")
    print("LIMIT: pairwise isolated bounds; no shared stream allocation, splitting, network or economic feasibility is established.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
