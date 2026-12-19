#!/usr/bin/env python3
"""EXP-21N: compare exact CDU MILP matrices with and without branch-cover cuts.

The script intercepts model.milp before optimization, exports structural counts,
and solves the continuous relaxation of the cover-cut model. It never runs the
full integer CDU solve.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import OptimizeResult, linprog
from scipy.sparse import vstack

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import solve_fixed_split_staged_heat_duty_allocation as model

CASE_ID = "ZAWIYA_CDU_2026"
STAGES = 9
BRANCHES = 3
TIME_LIMIT = 60


def capture_model(with_cover_cuts: bool) -> dict:
    rows = model.load_segments(model.DEFAULT_INPUT)
    selected = [s for s in rows if s["case_id"] == CASE_ID and s["zone"] == "above"]
    captured = {}

    def intercept_milp(c, integrality, bounds, constraints, options=None):
        captured.update({
            "c": np.asarray(c, dtype=float),
            "integrality": np.asarray(integrality, dtype=int),
            "lower": np.asarray(bounds.lb, dtype=float),
            "upper": np.asarray(bounds.ub, dtype=float),
            "matrix": constraints.A.tocsr(),
            "row_lower": np.asarray(constraints.lb, dtype=float),
            "row_upper": np.asarray(constraints.ub, dtype=float),
        })
        return OptimizeResult(x=None, success=False, status=1, fun=None,
                              message="Intercepted for structural audit")

    original = model.milp
    try:
        model.milp = intercept_milp
        model.solve_case(
            selected, CASE_ID, 20.0, branches=BRANCHES, stages=STAGES,
            time_limit=1, objective_mode="minimize_active_matches",
            symmetry_breaking=True,
            mandatory_branch_cover_cuts=with_cover_cuts,
        )
    finally:
        model.milp = original
    if not captured:
        raise RuntimeError("Could not intercept assembled MILP")
    return captured


def solve_root_lp(snapshot: dict) -> dict:
    a = snapshot["matrix"].tocsr()
    lo, hi = snapshot["lower"], snapshot["upper"]
    row_lo, row_hi = snapshot["row_lower"], snapshot["row_upper"]
    equality = np.isfinite(row_lo) & np.isfinite(row_hi) & np.isclose(
        row_lo, row_hi, rtol=0.0, atol=1e-12
    )
    upper = np.isfinite(row_hi) & ~equality
    lower = np.isfinite(row_lo) & ~equality
    blocks, rhs = [], []
    if np.any(upper):
        blocks.append(a[upper])
        rhs.append(row_hi[upper])
    if np.any(lower):
        blocks.append(-a[lower])
        rhs.append(-row_lo[lower])
    a_ub = vstack(blocks, format="csr") if blocks else None
    b_ub = np.concatenate(rhs) if rhs else None
    a_eq = a[equality] if np.any(equality) else None
    b_eq = row_lo[equality] if np.any(equality) else None
    bounds = [
        (None if not np.isfinite(l) else float(l),
         None if not np.isfinite(u) else float(u))
        for l, u in zip(lo, hi)
    ]
    result = linprog(
        snapshot["c"], A_ub=a_ub, b_ub=b_ub,
        A_eq=a_eq, b_eq=b_eq, bounds=bounds, method="highs",
        options={"time_limit": TIME_LIMIT, "presolve": True},
    )
    n_temp = 21 * (STAGES + 1)
    n_duty = 90 * STAGES
    fractional = []
    active_sum = None
    if result.x is not None:
        y = result.x[n_temp + n_duty:]
        active_sum = float(np.sum(y))
        fractional = [float(v) for v in y if min(abs(v), abs(v - 1)) > 1e-6]
    return {
        "status": "OPTIMAL" if result.status == 0 else
                  "INFEASIBLE" if result.status == 2 else
                  "UNBOUNDED" if result.status == 3 else "NOT_SOLVED",
        "message": str(result.message),
        "objective_lower_bound": float(result.fun) if result.fun is not None else None,
        "active_binary_sum": active_sum,
        "fractional_binary_count": len(fractional),
        "time_limit_seconds": TIME_LIMIT,
        "interpretation": "Continuous relaxation only; not an integer-feasible exchanger network.",
    }


def dimensions(snapshot: dict) -> dict:
    a = snapshot["matrix"]
    integ = snapshot["integrality"]
    return {
        "variables_total": int(len(snapshot["c"])),
        "variables_binary": int(np.count_nonzero(integ)),
        "variables_continuous": int(len(integ) - np.count_nonzero(integ)),
        "constraint_rows": int(a.shape[0]),
        "matrix_nonzeros": int(a.nnz),
        "matrix_density": float(a.nnz / (a.shape[0] * a.shape[1])),
    }


def run() -> dict:
    base = capture_model(False)
    strengthened = capture_model(True)
    base_dims = dimensions(base)
    cut_dims = dimensions(strengthened)
    lp = solve_root_lp(strengthened)
    return {
        "experiment_id": "EXP-21N",
        "case_id": CASE_ID,
        "zone": "above",
        "branches_per_parent_segment": BRANCHES,
        "stages": STAGES,
        "baseline_without_cover_cuts": base_dims,
        "strengthened_with_cover_cuts": cut_dims,
        "delta_from_cover_cuts": {
            "constraint_rows": cut_dims["constraint_rows"] - base_dims["constraint_rows"],
            "matrix_nonzeros": cut_dims["matrix_nonzeros"] - base_dims["matrix_nonzeros"],
        },
        "root_lp_with_cover_cuts": lp,
        "checks": {
            "same_variable_count": base_dims["variables_total"] == cut_dims["variables_total"],
            "same_binary_count": base_dims["variables_binary"] == cut_dims["variables_binary"],
            "exactly_15_cover_cut_rows": cut_dims["constraint_rows"] - base_dims["constraint_rows"] == 15,
            "expected_baseline_rows": base_dims["constraint_rows"] == 2858,
            "expected_strengthened_rows": cut_dims["constraint_rows"] == 2873,
        },
        "scope": "Structural and LP-relaxation diagnostic only. No full MILP optimization is run; LP feasibility does not prove integer feasibility.",
    }


def main() -> int:
    result = run()
    out = ROOT / "results/hen-screening/EXP-21N-CDU-ABOVE-PINCH-STRUCTURAL-LP-AUDIT-2026-12-19.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if not all(result["checks"].values()):
        raise SystemExit("EXP-21N structural checks failed")
    if result["root_lp_with_cover_cuts"]["status"] != "OPTIMAL":
        raise SystemExit("EXP-21N root LP did not solve to optimality")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
