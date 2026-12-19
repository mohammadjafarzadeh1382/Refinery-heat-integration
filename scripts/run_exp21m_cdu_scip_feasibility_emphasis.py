#!/usr/bin/env python3
"""EXP-21M: SCIP feasibility-emphasis attempt for the Zawiya CDU above-pinch MILP.

This is a solver-strategy experiment on the existing fixed equal-split,
nine-stage superstructure. It does not change the physical model.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from solve_fixed_split_staged_heat_duty_allocation import (
    DEFAULT_INPUT,
    load_segments,
    solve_case,
)

ROOT = Path(__file__).resolve().parents[1]
CASE_ID = "ZAWIYA_CDU_2026"
DTMIN_C = 20.0


def run(time_limit: int = 300) -> dict:
    if time_limit < 1:
        raise ValueError("time_limit must be positive")
    result = solve_case(
        load_segments(DEFAULT_INPUT),
        CASE_ID,
        DTMIN_C,
        branches=3,
        stages=9,
        time_limit=time_limit,
        objective_mode="feasibility",
        accept_time_limit_incumbent=True,
        symmetry_breaking=True,
        mandatory_branch_cover_cuts=True,
        solver_backend="scip",
        scip_emphasis="feasibility",
    )
    if result["status"] == "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE":
        status = "FEASIBLE"
    elif result["status"] == "INFEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE":
        status = "INFEASIBLE"
    else:
        status = "NOT_SOLVED"

    return {
        "experiment_id": "EXP-21M",
        "case_id": CASE_ID,
        "zone": "above",
        "branches_per_parent_segment": 3,
        "stages": 9,
        "time_limit_seconds": time_limit,
        "objective": "feasibility (zero objective); accept a validated time-limit incumbent",
        "solver_emphasis": "SCIP_PARAMEMPHASIS.FEASIBILITY",
        "solver": result["solver"],
        "solver_message": result["solver_message"],
        "solver_version": result.get("solver_version"),
        "solver_interface_version": result.get("solver_interface_version"),
        "model_variable_count": result.get("model_variable_count"),
        "model_binary_variable_count": result.get("model_binary_variable_count"),
        "model_constraint_count": result.get("model_constraint_count"),
        "parent_segments": 7,
        "branch_segments": 21,
        "candidate_branch_edges": result["candidate_branch_edges"],
        "mandatory_branch_cover_cuts": 15,
        "symmetry_breaking_constraints": result.get("symmetry_breaking_constraints"),
        "objective_value": result.get("objective_value"),
        "optimality_proven": result.get("optimality_proven", False),
        "primal_solution_available": result.get("primal_solution_available", False),
        "time_limit_incumbent_accepted": result.get("time_limit_incumbent_accepted", False),
        "status": status,
        "solver_status": result["status"],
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
            "EXP-21L": "SCIP default emphasis, minimize active matches, 300 s: NOT_SOLVED without a primal solution",
            "EXP-21M": "same physical MILP and superstructure; only SCIP search emphasis and zero-objective feasibility mode differ",
            "interpretation": "A feasible incumbent is not an optimality proof. NOT_SOLVED after a time limit is not infeasible. Any feasible result is local to the fixed equal-split above-pinch superstructure, not a complete refinery HEN or independent industrial validation.",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--time-limit", type=int, default=300)
    args = parser.parse_args()
    result = run(args.time_limit)
    out = ROOT / "results/hen-screening/EXP-21M-CDU-ABOVE-PINCH-SCIP-FEASIBILITY-2026-12-19.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items()
                      if k not in {"active_matches", "branch_balances", "parent_balances"}}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
