#!/usr/bin/env python3
"""EXP-21E: solve CDU above- and below-pinch subproblems independently.

The split is valid only because EXP-21C's declared model has no cross-pinch
matches and no shared decision variables across pinch zones. Parent CP and
equal branch fractions are fixed data. Independent feasibility is necessary
but is not by itself a proof that a coupled plant-wide HEN is feasible.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from solve_fixed_split_staged_heat_duty_allocation import (  # noqa: E402
    DEFAULT_INPUT, OUT, load_segments, solve_case,
)

CASE_ID = "ZAWIYA_CDU_2026"
DTMIN_C = 20.0
ZONES = ("above", "below")


def solve_zone_subproblems(segments: list[dict], branches: int = 3,
                           stages: int = 9, time_limit: int = 120) -> list[dict]:
    if branches < 2 or stages < 1 or time_limit < 1:
        raise ValueError("branches >= 2, stages >= 1 and time_limit >= 1 are required")
    case_rows = [s for s in segments if s["case_id"] == CASE_ID]
    if not case_rows:
        raise ValueError(f"Missing case {CASE_ID}")
    results = []
    for zone in ZONES:
        zone_rows = [s for s in case_rows if s["zone"] == zone]
        if not zone_rows:
            raise ValueError(f"No {zone}-pinch segments for {CASE_ID}")
        result = solve_case(zone_rows, CASE_ID, DTMIN_C, branches=branches,
                            stages=stages, time_limit=time_limit)
        status = result["status"]
        classification = (
            "FEASIBLE" if status == "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
            else "INFEASIBLE" if status == "INFEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
            else "NOT_SOLVED"
        )
        results.append({
            "experiment_id": "EXP-21E", "case_id": CASE_ID, "zone": zone,
            "branches_per_parent_segment": branches, "stages": stages,
            "time_limit_seconds": time_limit,
            "parent_segments": len(zone_rows),
            "branch_segments": len(result.get("branch_balances", [])),
            "candidate_branch_edges": result["candidate_branch_edges"],
            "status": classification, "solver_status": status,
            "solver": result["solver"], "solver_message": result["solver_message"],
            "active_matches": len(result.get("active_matches", [])),
            "total_process_heat_recovery_kW": result.get("total_process_heat_recovery_kW"),
            "max_terminal_gap_violation_C": result.get("max_terminal_gap_violation_C"),
            "max_branch_energy_residual_kW": result.get("max_branch_energy_residual_kW"),
            "max_parent_enthalpy_residual_kW": result.get("max_parent_enthalpy_residual_kW"),
            "max_mandatory_branch_residual_kW": result.get("max_mandatory_branch_residual_kW"),
            "matches": result.get("active_matches", []),
            "branch_balances": result.get("branch_balances", []),
            "parent_balances": result.get("parent_balances", []),
        })
    return results


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\\n")
        writer.writeheader()
        writer.writerows([{k: (json.dumps(v, ensure_ascii=False, sort_keys=True)
                                if isinstance(v, (list, dict)) else v)
                           for k, v in row.items()} for row in rows])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--branches", type=int, default=3)
    parser.add_argument("--stages", type=int, default=9)
    parser.add_argument("--time-limit", type=int, default=120)
    args = parser.parse_args()
    segments = load_segments(DEFAULT_INPUT)
    results = solve_zone_subproblems(segments, args.branches, args.stages, args.time_limit)
    summary_fields = [k for k in results[0] if k not in {
        "matches", "branch_balances", "parent_balances"}]
    write_csv(OUT / "EXP-21E-CDU-PINCH-ZONE-SUMMARY-2026-12-18.csv",
              [{k: r[k] for k in summary_fields} for r in results], summary_fields)
    for zone, key, fields in (
        ("matches", "matches", ["zone", "stage", "hot_stream_id", "hot_segment_id",
         "hot_branch", "cold_stream_id", "cold_segment_id", "cold_branch", "duty_kW",
         "hot_in_shifted_C", "hot_out_shifted_C", "cold_in_shifted_C",
         "cold_out_shifted_C", "hot_in_cold_out_shifted_gap_C",
         "hot_out_cold_in_shifted_gap_C"]),
        ("branch-balances", "branch_balances", ["segment_id", "branch", "role", "zone",
         "parent_CP_kW_per_K", "branch_fraction", "branch_CP_kW_per_K",
         "initial_shifted_C", "final_shifted_C", "allocated_process_duty_kW",
         "available_branch_duty_kW", "unallocated_branch_duty_kW"]),
        ("parent-balances", "parent_balances", ["segment_id", "role", "zone",
         "parent_CP_kW_per_K", "branch_count", "recombined_outlet_shifted_C",
         "parent_initial_shifted_C", "allocated_process_duty_kW",
         "available_parent_duty_kW", "unallocated_parent_duty_kW",
         "parent_enthalpy_residual_kW"]),
    ):
        rows = [item for r in results for item in r[key]]
        write_csv(OUT / f"EXP-21E-CDU-{zone.upper()}-2026-12-18.csv", rows, fields)
    payload = {
        "experiment_id": "EXP-21E",
        "method": "two independent fixed-equal-split serial-stage MILPs, one per pinch zone",
        "case_id": CASE_ID, "dtmin_C": DTMIN_C, "branches": args.branches,
        "stages": args.stages, "time_limit_seconds_per_subproblem": args.time_limit,
        "decomposition_basis": [
            "no cross-pinch exchanger edges",
            "fixed parent CP and fixed equal branch fractions",
            "no decision variables or constraints shared between above- and below-pinch subproblems",
        ],
        "interpretation": (
            "Subproblem feasibility is local to the declared zone-specific superstructure. "
            "Both zones feasible does not establish plant-wide feasibility beyond these "
            "assumptions; an infeasible zone is sufficient to reject this declared structure. "
            "NOT_SOLVED is not infeasible."
        ),
        "subproblems": [{k: v for k, v in r.items()
                         if k not in {"matches", "branch_balances", "parent_balances"}}
                        for r in results],
    }
    (OUT / "EXP-21E-CDU-PINCH-ZONE-2026-12-18.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False) + "\\n",
        encoding="utf-8")
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
