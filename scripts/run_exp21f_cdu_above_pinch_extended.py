#!/usr/bin/env python3
"""EXP-21F: extended-time baseline solve of the unresolved CDU above-pinch MILP."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from solve_fixed_split_staged_heat_duty_allocation import DEFAULT_INPUT, load_segments, solve_case

CASE_ID = "ZAWIYA_CDU_2026"
ZONE = "above"
DTMIN_C = 20.0

def run(segments, branches=3, stages=9, time_limit=300):
    if time_limit < 1:
        raise ValueError("time_limit must be positive")
    selected = [s for s in segments if s["case_id"] == CASE_ID and s["zone"] == ZONE]
    if not selected:
        raise ValueError("No Zawiya CDU above-pinch segments found")
    result = solve_case(selected, CASE_ID, DTMIN_C, branches, stages, time_limit)
    status = ("FEASIBLE" if result["status"] == "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
              else "INFEASIBLE" if result["status"] == "INFEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
              else "NOT_SOLVED")
    return {
        "experiment_id": "EXP-21F", "case_id": CASE_ID, "zone": ZONE,
        "branches_per_parent_segment": branches, "stages": stages,
        "time_limit_seconds": time_limit,
        "parent_segments": len(selected), "branch_segments": len(selected) * branches,
        "candidate_branch_edges": result["candidate_branch_edges"],
        "status": status, "solver_status": result["status"],
        "solver": result["solver"], "solver_message": result["solver_message"],
        "active_matches": result.get("active_matches", []),
        "branch_balances": result.get("branch_balances", []),
        "parent_balances": result.get("parent_balances", []),
        "process_heat_recovery_kW": result.get("total_process_heat_recovery_kW"),
        "max_terminal_gap_violation_C": result.get("max_terminal_gap_violation_C"),
        "max_branch_energy_residual_kW": result.get("max_branch_energy_residual_kW"),
        "max_parent_enthalpy_residual_kW": result.get("max_parent_enthalpy_residual_kW"),
        "max_mandatory_branch_residual_kW": result.get("max_mandatory_branch_residual_kW"),
        "baseline_comparison": {
            "experiment": "EXP-21E above-pinch",
            "branches": 3, "stages": 9, "time_limit_seconds": 120,
            "baseline_status": "NOT_SOLVED",
            "baseline_solver_message": "Time limit reached; no primal solution"
        },
        "interpretation": (
            "This is a longer-time rerun of the same above-pinch mathematical formulation. "
            "FEASIBLE/INFEASIBLE are limited to this fixed-split staged superstructure. "
            "NOT_SOLVED remains neither feasible nor infeasible. No complete CDU network "
            "conclusion follows from this isolated zone experiment."
        )
    }

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--time-limit",type=int,default=300)
    p.add_argument("--branches",type=int,default=3)
    p.add_argument("--stages",type=int,default=9)
    a=p.parse_args()
    result=run(load_segments(DEFAULT_INPUT),a.branches,a.stages,a.time_limit)
    out=ROOT/"results/hen-screening/EXP-21F-CDU-ABOVE-PINCH-EXTENDED-2026-12-18.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k not in {"active_matches","branch_balances","parent_balances"}},indent=2,ensure_ascii=False))
    return 0
if __name__=="__main__":
    raise SystemExit(main())
