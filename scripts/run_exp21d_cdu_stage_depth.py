#!/usr/bin/env python3
"""EXP-21D: CDU stage-depth test guided by a mandatory-pass lower bound.

Uses EXP-21C's fixed equal-CP branches and serial staged MILP. The analytical
lower bound counts the minimum exchanger passes required by each mandatory
above-pinch hot branch and compares that count with available cold-branch
stage slots. The bound is necessary, not sufficient.
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from solve_fixed_split_staged_heat_duty_allocation import (  # noqa: E402
    DEFAULT_INPUT, OUT, expand_equal_branches, load_segments, solve_case,
)

TOL = 1e-8
CASE_ID = "ZAWIYA_CDU_2026"
DTMIN_C = 20.0


def above_pinch_pass_lower_bound(segments: list[dict], case_id: str,
                                 branches: int, stages: int) -> dict:
    expanded = expand_equal_branches(segments, case_id, branches)
    hot = [s for s in expanded if s["role"] == "hot" and s["zone"] == "above"]
    cold = [s for s in expanded if s["role"] == "cold" and s["zone"] == "above"]
    if not hot or not cold:
        raise ValueError("The case must contain above-pinch hot and cold branches")

    details = []
    total_passes = 0
    for h in hot:
        span_h = h["high"] - h["low"]
        required = h["cp"] * span_h
        candidates = []
        for c in cold:
            headroom = h["high"] - c["low"]
            if headroom <= TOL:
                continue
            qmax = min(
                h["cp"] * span_h,
                c["cp"] * (c["high"] - c["low"]),
                h["cp"] * headroom,
                c["cp"] * headroom,
            )
            if qmax > TOL:
                candidates.append((c["branch_id"], qmax))
        if not candidates:
            passes = None
            max_q = 0.0
            counterparts = []
        else:
            max_q = max(q for _, q in candidates)
            passes = int(math.ceil((required - TOL) / max_q))
            counterparts = [name for name, q in candidates if abs(q - max_q) <= TOL]
            total_passes += passes
        details.append({
            "hot_segment_id": h["segment_id"],
            "hot_stream_id": h["stream_id"],
            "hot_branch": h["branch_number"],
            "required_branch_duty_kW": required,
            "maximum_single_exchanger_duty_kW": max_q,
            "minimum_exchanger_passes": passes,
            "max_capacity_cold_branches": ";".join(sorted(counterparts)),
        })

    cold_slots = len(cold) * stages
    minimum_stages = math.ceil(total_passes / len(cold)) if cold else None
    return {
        "case_id": case_id,
        "branches_per_parent_segment": branches,
        "stages_tested": stages,
        "mandatory_above_pinch_hot_branches": len(hot),
        "above_pinch_cold_branches": len(cold),
        "minimum_required_exchanger_passes": total_passes,
        "available_cold_branch_stage_slots": cold_slots,
        "minimum_stages_from_slot_bound": minimum_stages,
        "slot_bound_infeasibility_at_tested_depth": total_passes > cold_slots,
        "details": details,
    }


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--branches", type=int, default=3)
    parser.add_argument("--stages", type=int, default=9)
    parser.add_argument("--time-limit", type=int, default=120)
    args = parser.parse_args()
    segments = load_segments(DEFAULT_INPUT)
    lower = above_pinch_pass_lower_bound(segments, CASE_ID, args.branches, args.stages)
    result = solve_case(segments, CASE_ID, DTMIN_C, branches=args.branches,
                        stages=args.stages, time_limit=args.time_limit)

    summary = {k: v for k, v in result.items()
               if k not in {"active_matches", "branch_balances", "parent_balances"}}
    summary.update({k: v for k, v in lower.items() if k != "details"})
    OUT.mkdir(parents=True, exist_ok=True)
    write_csv(
        OUT / "EXP-21D-CDU-STAGE-DEPTH-SUMMARY-2026-12-18.csv",
        [summary], list(summary.keys()),
    )
    write_csv(
        OUT / "EXP-21D-CDU-ABOVE-PINCH-PASS-LOWER-BOUND-2026-12-18.csv",
        lower["details"],
        ["hot_segment_id", "hot_stream_id", "hot_branch",
         "required_branch_duty_kW", "maximum_single_exchanger_duty_kW",
         "minimum_exchanger_passes", "max_capacity_cold_branches"],
    )
    match_fields = [
        "stage", "zone", "hot_stream_id", "hot_segment_id", "hot_branch",
        "cold_stream_id", "cold_segment_id", "cold_branch", "duty_kW",
        "hot_in_shifted_C", "hot_out_shifted_C", "cold_in_shifted_C",
        "cold_out_shifted_C", "hot_in_cold_out_shifted_gap_C",
        "hot_out_cold_in_shifted_gap_C",
    ]
    branch_fields = [
        "segment_id", "branch", "role", "zone", "parent_CP_kW_per_K",
        "branch_fraction", "branch_CP_kW_per_K", "initial_shifted_C",
        "final_shifted_C", "allocated_process_duty_kW",
        "available_branch_duty_kW", "unallocated_branch_duty_kW",
    ]
    parent_fields = [
        "segment_id", "role", "zone", "parent_CP_kW_per_K", "branch_count",
        "recombined_outlet_shifted_C", "parent_initial_shifted_C",
        "allocated_process_duty_kW", "available_parent_duty_kW",
        "unallocated_parent_duty_kW", "parent_enthalpy_residual_kW",
    ]
    write_csv(OUT / "EXP-21D-CDU-STAGE-DEPTH-MATCHES-2026-12-18.csv",
              result["active_matches"], match_fields)
    write_csv(OUT / "EXP-21D-CDU-STAGE-DEPTH-BRANCH-BALANCES-2026-12-18.csv",
              result["branch_balances"], branch_fields)
    write_csv(OUT / "EXP-21D-CDU-STAGE-DEPTH-PARENT-BALANCES-2026-12-18.csv",
              result["parent_balances"], parent_fields)

    payload = {
        "experiment_id": "EXP-21D",
        "method": "fixed equal-CP branch serial-stage MILP with analytical mandatory-pass lower bound",
        "lower_bound_interpretation": (
            "The required pass count is a necessary lower bound based on the maximum "
            "single-exchanger duty for each mandatory above-pinch hot branch. "
            "It is not a sufficient feasibility certificate."
        ),
        "lower_bound": {k: v for k, v in lower.items() if k != "details"},
        "solver_result": summary,
        "assumptions": [
            "three equal-CP branches per parent pinch-zone segment by default",
            "fixed branch fractions, not continuous split optimization",
            "one exchanger per branch per stage",
            "same-pinch-zone matching only",
            "no inter-stage mixing or recombination",
            "constant CP, sensible heat and counter-current terminal constraints",
            "no area, UA, hydraulics, pressure drop, economics or plant validation",
        ],
    }
    (OUT / "EXP-21D-CDU-STAGE-DEPTH-2026-12-18.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "experiment_id": "EXP-21D",
        "lower_bound": {k: v for k, v in lower.items() if k != "details"},
        "solver_status": result["status"],
        "active_assignments": result.get("active_exchanger_stage_assignments"),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
