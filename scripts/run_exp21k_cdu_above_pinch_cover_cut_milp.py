#!/usr/bin/env python3
"""EXP-21K: solve the CDU above-pinch MILP with cover cuts and symmetry breaking."""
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
        mandatory_branch_cover_cuts=True,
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
        "experiment_id": "EXP-21K", "case_id": CASE_ID, "zone": ZONE,
        "branches_per_parent_segment": branches, "stages": stages,
        "time_limit_seconds": time_limit,
        "objective": "minimize sum of active exchanger-stage binary variables",
        "formulation_additions": ["mandatory_branch_cover_cuts", "branch_permutation_symmetry_breaking"],
        "mandatory_parent_segments": len(mandatory),
        "mandatory_branches": len(mandatory) * branches,
        "cover_cut_count": len(mandatory) * branches,
        "symmetry_breaking_constraints": result.get("symmetry_breaking_constraints", 0),
        "objective_value": result.get("objective_value"),
        "optimality_proven": result.get("optimality_proven", False),
        "primal_solution_available": result.get("primal_solution_available", False),
        "time_limit_incumbent_accepted": result.get("time_limit_incumbent_accepted", False),
        "parent_segments": len(selected), "branch_segments": len(selected) * branches,
        "candidate_branch_edges": result["candidate_branch_edges"],
        "status": status, "solver_status": result["status"],
        "solver": result["solver"], "solver_message": result["solver_message"],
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
        "baseline_comparison": {
            "EXP-21G": "same active-match objective without cover cuts or symmetry breaking; NOT_SOLVED at 300 s",
            "EXP-21H": "same active-match objective with symmetry breaking but without cover cuts; NOT_SOLVED at 300 s",
            "EXP-21J": "cover cuts strengthened root-LP bound to 24.0, but did not run branch-and-bound",
        },
        "interpretation": (
            "This experiment tests the combined use of valid mandatory-branch cover cuts and "
            "branch-permutation symmetry breaking in the integer MILP. A time-limit incumbent "
            "is feasible but not proven optimal. NOT_SOLVED is not infeasibility. Any result "
            "remains local to the fixed equal-split above-pinch superstructure and does not "
            "establish a complete CDU HEN or independent industrial validation."
        ),
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--time-limit", type=int, default=300)
    parser.add_argument("--branches", type=int, default=3)
    parser.add_argument("--stages", type=int, default=9)
    args = parser.parse_args()
    result = run(load_segments(DEFAULT_INPUT), args.branches, args.stages, args.time_limit)
    out = ROOT / "results/hen-screening/EXP-21K-CDU-ABOVE-PINCH-COVER-CUT-MILP-2026-12-18.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items()
                      if k not in {"active_matches", "branch_balances", "parent_balances"}}, indent=2, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
