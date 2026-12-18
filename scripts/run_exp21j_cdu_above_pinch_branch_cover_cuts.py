#!/usr/bin/env python3
"""EXP-21J: strengthen the CDU above-pinch root LP with valid branch-cover cuts."""
from __future__ import annotations
import importlib.util
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import OptimizeResult
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import solve_fixed_split_staged_heat_duty_allocation as model
AUDIT_PATH = ROOT / "scripts/run_exp21i_cdu_milp_formulation_audit.py"
SPEC = importlib.util.spec_from_file_location("exp21i_audit", AUDIT_PATH)
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)
CASE_ID, ZONE, BRANCHES, STAGES = "ZAWIYA_CDU_2026", "above", 3, 9

def cover_lower_bound(required_duty: float, incident_qmax: list[float]) -> int:
    """Integer-valid minimum count when each active assignment carries <= max qmax."""
    maximum = max(incident_qmax, default=0.0)
    if maximum <= model.TOL:
        return 1
    return int(np.ceil(required_duty / maximum - 1e-10))

def incident_qmax_for_branch(segment: dict, edge_qmax: list[tuple[dict, dict, float]]) -> list[float]:
    """Match branch records by stable ID, not Python object identity."""
    branch_id = segment["branch_id"]
    return [q for hot, cold, q in edge_qmax
            if hot["branch_id"] == branch_id or cold["branch_id"] == branch_id]

def run() -> dict:
    segments = model.load_segments(model.DEFAULT_INPUT)
    selected = [s for s in segments if s["case_id"] == CASE_ID and s["zone"] == ZONE]
    if not selected:
        raise ValueError("No CDU above-pinch segments found")
    captured = {}
    def intercept_milp(c, integrality, bounds, constraints, options=None):
        captured.update({
            "c": np.asarray(c, dtype=float), "integrality": np.asarray(integrality, dtype=int),
            "lower": np.asarray(bounds.lb, dtype=float), "upper": np.asarray(bounds.ub, dtype=float),
            "matrix": constraints.A.tocsr(), "row_lower": np.asarray(constraints.lb, dtype=float),
            "row_upper": np.asarray(constraints.ub, dtype=float),
        })
        return OptimizeResult(x=None, success=False, status=1, fun=None,
                              message="MIP intercepted for EXP-21J root-LP audit")
    original = model.milp
    try:
        model.milp = intercept_milp
        model.solve_case(selected, CASE_ID, 20.0, branches=BRANCHES, stages=STAGES,
                         time_limit=1, objective_mode="minimize_active_matches",
                         symmetry_breaking=True, mandatory_branch_cover_cuts=True)
    finally:
        model.milp = original
    if not captured:
        raise RuntimeError("MILP matrix capture failed")
    branch_segments = model.expand_equal_branches(selected, CASE_ID, BRANCHES)
    hot = [x for x in branch_segments if x["role"] == "hot"]
    cold = [x for x in branch_segments if x["role"] == "cold"]
    edge_qmax = []
    for h in hot:
        for c in cold:
            headroom = h["high"] - c["low"]
            qmax = min(h["cp"]*(h["high"]-h["low"]), c["cp"]*(c["high"]-c["low"]),
                       h["cp"]*headroom, c["cp"]*headroom)
            if h["zone"] == c["zone"] and headroom > model.TOL and qmax > model.TOL:
                edge_qmax.append((h, c, qmax))
    cover_rows = []
    for segment in branch_segments:
        if not (segment["zone"] == "above" and segment["role"] == "hot"):
            continue
        incident = incident_qmax_for_branch(segment, edge_qmax)
        required = segment["cp"] * (segment["high"] - segment["low"])
        cover_rows.append({
            "branch_id": segment["branch_id"], "required_duty_kW": float(required),
            "eligible_incident_edges": len(incident),
            "no_eligible_edge": not incident,
            "max_incident_edge_qmax_kW": float(max(incident)) if incident else None,
            "minimum_active_assignments": cover_lower_bound(required, incident),
        })
    cvec, a = captured["c"], captured["matrix"]
    lo, hi = captured["lower"], captured["upper"]
    bounds = [(None if not np.isfinite(l) else float(l), None if not np.isfinite(u) else float(u))
              for l,u in zip(lo,hi)]
    lp = audit.as_linprog(cvec, a, captured["row_lower"], captured["row_upper"], bounds)
    base_path = ROOT / "results/hen-screening/EXP-21I-CDU-ABOVE-PINCH-MILP-FORMULATION-AUDIT-2026-12-18.json"
    baseline = json.loads(base_path.read_text(encoding="utf-8"))
    base_obj = baseline["root_lp_relaxation"]["objective_lower_bound"]
    return {
        "experiment_id":"EXP-21J","case_id":CASE_ID,"zone":ZONE,
        "branches_per_parent_segment":BRANCHES,"stages":STAGES,
        "cut_type":"mandatory-branch active-assignment cover cuts",
        "validity":"Each mandatory branch must transfer its full required duty; each active assignment carries at most the largest incident edge qmax. Therefore the integer assignment count is at least ceil(required_duty/max_incident_qmax).",
        "mandatory_branches":len(cover_rows),"cover_cut_count":len(cover_rows),
        "sum_of_individual_integer_lower_bounds":sum(x["minimum_active_assignments"] for x in cover_rows),
        "branch_cover_bounds":cover_rows,"baseline_EXP_21I_root_LP_objective":base_obj,
        "strengthened_root_LP":{
            "status":"OPTIMAL" if lp.status==0 else "INFEASIBLE" if lp.status==2 else "UNBOUNDED" if lp.status==3 else "NOT_SOLVED",
            "solver_message":str(lp.message),"objective_lower_bound":float(lp.fun) if lp.fun is not None else None,
            "improvement_over_EXP_21I":float(lp.fun-base_obj) if lp.fun is not None and base_obj is not None else None},
        "model_dimensions":{"variables":int(len(cvec)),"binary_variables":int(np.count_nonzero(captured["integrality"])),
            "constraint_rows_including_cover_cuts":int(a.shape[0]),"matrix_nonzeros_including_cover_cuts":int(a.nnz)},
        "interpretation":"This is a root-LP strengthening diagnostic. It does not solve the integer MILP, establish a feasible HEN, or prove infeasibility."
    }

def main():
    result=run()
    out=ROOT/"results/hen-screening/EXP-21J-CDU-ABOVE-PINCH-BRANCH-COVER-CUTS-2026-12-18.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+"\\n",encoding="utf-8")
    print(json.dumps(result,indent=2,ensure_ascii=False))
    return 0
if __name__=="__main__":
    raise SystemExit(main())
