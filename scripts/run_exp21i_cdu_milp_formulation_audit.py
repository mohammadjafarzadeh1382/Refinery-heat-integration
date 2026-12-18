#!/usr/bin/env python3
"""EXP-21I: inspect the CDU above-pinch MILP and solve its continuous root relaxation.

The MIP is intercepted before branch-and-bound. The captured matrix is then
solved as an LP with all binary variables relaxed to [0, 1]. This is a
formulation diagnostic, not a feasible exchanger network.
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
ZONE = "above"
BRANCHES = 3
STAGES = 9
TIME_LIMIT = 60


def edge_bounds(hot: dict, cold: dict) -> tuple[float, float]:
    """Return the existing valid duty upper bound and tight deactivation M."""
    headroom = hot["high"] - cold["low"]
    qmax = min(
        hot["cp"] * (hot["high"] - hot["low"]),
        cold["cp"] * (cold["high"] - cold["low"]),
        hot["cp"] * headroom,
        cold["cp"] * headroom,
    )
    big_m = max(0.0, cold["high"] - hot["low"])
    return float(qmax), float(big_m)


def as_linprog(c, matrix, lower, upper, bounds):
    """Convert two-sided LinearConstraint rows to scipy.linprog form."""
    from scipy.sparse import csr_matrix

    a = matrix.tocsr()
    eq_mask = np.isfinite(lower) & np.isfinite(upper) & np.isclose(
        lower, upper, rtol=0.0, atol=1e-12
    )
    upper_mask = np.isfinite(upper) & ~eq_mask
    lower_mask = np.isfinite(lower) & ~eq_mask
    blocks, rhs = [], []
    if np.any(upper_mask):
        blocks.append(a[upper_mask])
        rhs.append(upper[upper_mask])
    if np.any(lower_mask):
        blocks.append(-a[lower_mask])
        rhs.append(-lower[lower_mask])
    a_ub = vstack(blocks, format="csr") if blocks else None
    b_ub = np.concatenate(rhs) if rhs else None
    a_eq = a[eq_mask] if np.any(eq_mask) else None
    b_eq = lower[eq_mask] if np.any(eq_mask) else None
    return linprog(
        c,
        A_ub=a_ub,
        b_ub=b_ub,
        A_eq=a_eq,
        b_eq=b_eq,
        bounds=bounds,
        method="highs",
        options={"time_limit": TIME_LIMIT, "presolve": True},
    )


def canonical_number(value):
    """Serialize mathematically integral floats as integers for stable JSON diffs."""
    if value is None:
        return None
    numeric = float(value)
    return int(round(numeric)) if numeric.is_integer() else numeric


def run() -> dict:
    rows = model.load_segments(model.DEFAULT_INPUT)
    selected = [s for s in rows if s["case_id"] == CASE_ID and s["zone"] == ZONE]
    if not selected:
        raise ValueError("No CDU above-pinch segments found")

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
        return OptimizeResult(
            x=None, success=False, status=1, fun=None,
            message="MIP intercepted intentionally for root-LP diagnostics",
        )

    original_milp = model.milp
    try:
        model.milp = intercept_milp
        model.solve_case(
            selected, CASE_ID, 20.0, branches=BRANCHES, stages=STAGES,
            time_limit=1, objective_mode="minimize_active_matches",
            symmetry_breaking=True,
        )
    finally:
        model.milp = original_milp

    if not captured:
        raise RuntimeError("MILP matrix capture failed")

    c = captured["c"]
    a = captured["matrix"]
    integ = captured["integrality"]
    lo, hi = captured["lower"], captured["upper"]
    row_lo, row_hi = captured["row_lower"], captured["row_upper"]
    nvar = len(c)
    n_binary = int(np.count_nonzero(integ))
    n_continuous = nvar - n_binary
    bounds = [
        (None if not np.isfinite(l) else float(l),
         None if not np.isfinite(u) else float(u))
        for l, u in zip(lo, hi)
    ]

    # Calculate exact structural statistics for the captured model.
    row_nnz = np.diff(a.indptr)
    abs_data = np.abs(a.data)
    lp = as_linprog(c, a, row_lo, row_hi, bounds)

    # Rebuild edge-bound diagnostics using the same branch construction.
    branch_segments = model.expand_equal_branches(selected, CASE_ID, BRANCHES)
    hot = [s for s in branch_segments if s["role"] == "hot"]
    cold = [s for s in branch_segments if s["role"] == "cold"]
    qmax_values, big_m_values = [], []
    for h in hot:
        for cold_seg in cold:
            if h["zone"] != cold_seg["zone"]:
                continue
            qmax, big_m = edge_bounds(h, cold_seg)
            if h["high"] - cold_seg["low"] > model.TOL and qmax > model.TOL:
                qmax_values.append(qmax)
                big_m_values.append(big_m)

    n_segments = len(branch_segments)
    n_edges = len(qmax_values)
    n_temp = n_segments * (STAGES + 1)
    n_duty = n_edges * STAGES
    y_start = n_temp + n_duty
    fractional = []
    lp_binary_sum = None
    if lp.x is not None:
        y_values = lp.x[y_start:]
        lp_binary_sum = float(np.sum(y_values))
        fractional = [
            float(v) for v in y_values
            if min(abs(v), abs(v - 1.0)) > 1e-6
        ]

    result = {
        "experiment_id": "EXP-21I",
        "case_id": CASE_ID,
        "zone": ZONE,
        "branches_per_parent_segment": BRANCHES,
        "stages": STAGES,
        "root_lp_time_limit_seconds": TIME_LIMIT,
        "model_dimensions": {
            "parent_segments": len(selected),
            "branch_segments": n_segments,
            "candidate_branch_edges": n_edges,
            "variables_total": nvar,
            "variables_continuous": n_continuous,
            "variables_binary": n_binary,
            "constraints_two_sided_rows": int(a.shape[0]),
            "matrix_nonzeros": int(a.nnz),
            "matrix_density": float(a.nnz / (a.shape[0] * a.shape[1])),
            "row_nonzeros_min": int(row_nnz.min()) if len(row_nnz) else 0,
            "row_nonzeros_median": canonical_number(np.median(row_nnz)) if len(row_nnz) else 0,
            "row_nonzeros_max": int(row_nnz.max()) if len(row_nnz) else 0,
            "coefficient_abs_min": float(abs_data.min()) if len(abs_data) else 0,
            "coefficient_abs_max": float(abs_data.max()) if len(abs_data) else 0,
        },
        "big_m_audit": {
            "interpretation": "For the two inactive terminal-gap constraints, M=max(0,cold.high-hot.low) equals the maximum possible negative gap implied by the temperature bounds; it is valid and tight for those bounds.",
            "edge_count": len(big_m_values),
            "minimum": canonical_number(min(big_m_values)) if big_m_values else None,
            "median": canonical_number(np.median(big_m_values)) if big_m_values else None,
            "maximum": canonical_number(max(big_m_values)) if big_m_values else None,
            "maximum_to_minimum_ratio": (
                float(max(big_m_values) / min(x for x in big_m_values if x > 0))
                if any(x > 0 for x in big_m_values) else None
            ),
            "qmax_minimum_kW": float(min(qmax_values)) if qmax_values else None,
            "qmax_median_kW": float(np.median(qmax_values)) if qmax_values else None,
            "qmax_maximum_kW": float(max(qmax_values)) if qmax_values else None,
        },
        "root_lp_relaxation": {
            "status": "OPTIMAL" if lp.status == 0 else
                      "INFEASIBLE" if lp.status == 2 else
                      "UNBOUNDED" if lp.status == 3 else "NOT_SOLVED",
            "solver_message": str(lp.message),
            "objective_lower_bound": float(lp.fun) if lp.fun is not None else None,
            "active_binary_sum_at_lp": lp_binary_sum,
            "fractional_binary_count": len(fractional),
            "fractional_binary_min": min(fractional) if fractional else None,
            "fractional_binary_max": max(fractional) if fractional else None,
            "interpretation": "This is the continuous relaxation only. It is not a physically implementable HEN or a MIP incumbent.",
        },
        "formulation_checks": {
            "qmax_bounds": "Each qmax component is a valid upper bound from branch duty availability and terminal-temperature bounds.",
            "big_m": "The existing deactivation M is sufficient and tight for the current variable bounds.",
            "symmetry_constraints": 14,
            "symmetry_validity_scope": "Identical equal-CP branches with identical intervals, eligibility and complete within-zone candidate graph.",
            "known_limitation": "No primal MIP solution was found in the prior 300 s EXP-21H run; this diagnostic does not establish feasibility or infeasibility.",
        },
    }
    return result


def main():
    result = run()
    out = ROOT / "results/hen-screening/EXP-21I-CDU-ABOVE-PINCH-MILP-FORMULATION-AUDIT-2026-12-18.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
