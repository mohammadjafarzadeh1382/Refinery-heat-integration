#!/usr/bin/env python3
"""EXP-21L: rerun the CDU above-pinch MILP with the independent SCIP backend."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from solve_fixed_split_staged_heat_duty_allocation import DEFAULT_INPUT, load_segments, solve_case

CASE_ID, ZONE, DTMIN_C = "ZAWIYA_CDU_2026", "above", 20.0


def run(segments, branches=3, stages=9, time_limit=300):
    if time_limit < 1:
        raise ValueError("time_limit must be positive")
    selected = [s for s in segments if s["case_id"] == CASE_ID and s["zone"] == ZONE]
    if not selected:
        raise ValueError("No Zawiya CDU above-pinch segments found")
    result = solve_case(
        selected, CASE_ID, DTMIN_C, branches=branches, stages=stages,
        time_limit=time_limit, objective_mode="minimize_active_matches",
        accept_time_limit_incumbent=True, symmetry_breaking=True,
        mandatory_branch_cover_cuts=True, solver_backend="scip",
    )
    status = (
        "FEASIBLE" if result["status"] == "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
        else "INFEASIBLE" if result["status"] == "INFEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
        else "NOT_SOLVED"
    )
    mandatory = [
        s for s in selected
        if ((s["zone"] == "above" and s["role"] == "hot") or
            (s["zone"] == "below" and s["role"] == "cold"))
    ]
    return {
        "experiment_id": "EXP-21L", "case_id": CASE_ID, "zone": ZONE,
        "branches_per_parent_segment": branches, "stages": stages,
        "time_limit_seconds": time_limit,
        "objective": "minimize sum of active exchanger-stage binary variables",
        "solver": result["solver"], "solver_message": result["solver_message"],
        "solver_version": result.get("solver_version"),
        "solver_interface_version": result.get("solver_interface_version"),
        "formulation_additions": [
            "mandatory_branch_cover_cuts", "branch_permutation_symmetry_breaking",
            "independent_SCIP_MILP_backend",
        ],
        "mandatory_parent_segments": len(mandatory),
        "mandatory_branches": len(mandatory) * branches,
        "cover_cut_count": len(mandatory) * branches,
        "symmetry_breaking_constraints": result.get("symmetry_breaking_constraints", 0),
        "parent_segments": len(selected), "branch_segments": len(selected) * branches,
        "candidate_branch_edges": result["candidate_branch_edges"],
        "objective_value": result.get("objective_value"),
        "optimality_proven": result.get("optimality_proven", False),
        "primal_solution_available": result.get("primal_solution_available", False),
        "time_limit_incumbent_accepted": result.get("time_limit_incumbent_accepted", False),
        "status": status, "solver_status": result["status"],
        "active_matches": result.get("active_matches", []),
        "active_match_count": len(result.get("active_matches", [])),
        "process_heat_recovery_kW": result.get("total_process_heat_recovery_kW"),
        "minimum_hot_utility_above_pinch_kW": result.get("minimum_hot_utility_above_pinch_kW"),
        "max_terminal_gap_violation_C": result.get("max_terminal_gap_violation_C"),
        "max_branch_energy_residual_kW": result.get("max_branch_energy_residual_kW"),
        "max_parent_enthalpy_residual_kW": result.get("max_parent_enthalpy_residual_kW"),
        "max_mandatory_branch_residual_kW": result.get("max_mandatory_branch_residual_kW"),
        "branch_balances": result.get("branch_balances", []),
        "parent_balances": result.get("parent_balances", []),
        "comparison": {
            "EXP-21K": "same MILP formulation, SciPy/HiGHS backend; NOT_SOLVED at 300 s with no primal solution",
            "interpretation": "Backend comparison only. A timeout is NOT_SOLVED, not infeasible. A feasible incumbent is local to the fixed equal-split above-pinch superstructure and is not a complete refinery HEN or independent industrial validation.",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--time-limit", type=int, default=300)
    parser.add_argument("--branches", type=int, default=3)
    parser.add_argument("--stages", type=int, default=9)
    args = parser.parse_args()
    result = run(load_segments(DEFAULT_INPUT), args.branches, args.stages, args.time_limit)
    out = ROOT / "results/hen-screening/EXP-21L-CDU-ABOVE-PINCH-SCIP-2026-12-18.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items()
                      if k not in {"active_matches", "branch_balances", "parent_balances"}}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
