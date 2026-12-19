#!/usr/bin/env python3
"""EXP-21C: fixed equal parallel split with serial staged exchanger branches.

This is a deliberately restricted MILP. Every parent segment is divided into
N equal-CP branches before the staged network; branch CP is fixed data, not a
decision variable. Branches exchange heat sequentially and recombine only at
the parent outlet. This avoids any split-fraction * duty bilinear products.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv"
OUT = ROOT / "results/hen-screening"
TOL = 1e-8


def load_segments(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    required = {"case_id", "stream_id", "role", "CP_kW_per_K",
                "shifted_low_C", "shifted_high_C", "pinch_shifted_C"}
    if not rows or not required.issubset(rows[0]):
        raise ValueError(f"Input must contain {sorted(required)}")
    segments = []
    for row in rows:
        cp = float(row["CP_kW_per_K"])
        low = float(row["shifted_low_C"])
        high = float(row["shifted_high_C"])
        pinch = float(row["pinch_shifted_C"])
        role = row["role"].strip().lower()
        if role not in {"hot", "cold"} or cp <= 0 or high < low:
            raise ValueError(f"Invalid stream row: {row}")
        for zone, a, b in (("above", max(low, pinch), high),
                           ("below", low, min(high, pinch))):
            if b - a > TOL:
                segments.append({
                    "case_id": row["case_id"], "stream_id": row["stream_id"],
                    "segment_id": f"{row['stream_id']}:{zone}", "role": role,
                    "zone": zone, "parent_cp": cp, "low": a, "high": b,
                })
    return segments


def expand_equal_branches(segments: list[dict], case_id: str, branches: int) -> list[dict]:
    if branches < 2:
        raise ValueError("EXP-21C requires at least two parallel branches")
    expanded = []
    for segment in segments:
        if segment["case_id"] != case_id:
            continue
        for branch in range(branches):
            expanded.append({
                **segment,
                "branch_id": f"{segment['segment_id']}#B{branch + 1}",
                "branch_number": branch + 1,
                "branch_fraction": 1.0 / branches,
                "cp": segment["parent_cp"] / branches,
            })
    return expanded


def solve_case(segments: list[dict], case_id: str, dtmin: float,
               branches: int = 3, stages: int = 5, time_limit: int = 120,
               objective_mode: str = "feasibility",
               accept_time_limit_incumbent: bool = False,
               symmetry_breaking: bool = False,
               mandatory_branch_cover_cuts: bool = False,
               solver_backend: str = "highs", scip_emphasis: str = "default") -> dict:
    if stages < 1:
        raise ValueError("stages must be positive")
    if time_limit < 1:
        raise ValueError("time_limit must be positive")
    if objective_mode not in {"feasibility", "minimize_active_matches"}:
        raise ValueError("objective_mode must be feasibility or minimize_active_matches")
    branch_segments = expand_equal_branches(segments, case_id, branches)
    edges = []
    hot = [s for s in branch_segments if s["role"] == "hot"]
    cold = [s for s in branch_segments if s["role"] == "cold"]
    for h in hot:
        for c in cold:
            if h["zone"] != c["zone"]:
                continue
            headroom = h["high"] - c["low"]
            qmax = min(
                h["cp"] * (h["high"] - h["low"]),
                c["cp"] * (c["high"] - c["low"]),
                h["cp"] * headroom,
                c["cp"] * headroom,
            )
            if headroom > TOL and qmax > TOL:
                edges.append({"hot": h, "cold": c, "qmax": qmax})

    ns, ne, stage_count = len(branch_segments), len(edges), stages
    n_temp = ns * (stage_count + 1)
    n_duty = ne * stage_count
    n_active = ne * stage_count
    nvar = n_temp + n_duty + n_active

    def it(i, t):
        return i * (stage_count + 1) + t

    def iq(e, t):
        return n_temp + e * stage_count + t

    def iy(e, t):
        return n_temp + n_duty + e * stage_count + t

    lower = np.full(nvar, -np.inf)
    upper = np.full(nvar, np.inf)
    integrality = np.zeros(nvar, dtype=int)
    for i, segment in enumerate(branch_segments):
        for t in range(stage_count + 1):
            lower[it(i, t)] = segment["low"]
            upper[it(i, t)] = segment["high"]
    for e, edge in enumerate(edges):
        for t in range(stage_count):
            lower[iq(e, t)] = 0.0
            upper[iq(e, t)] = edge["qmax"]
            lower[iy(e, t)] = 0.0
            upper[iy(e, t)] = 1.0
            integrality[iy(e, t)] = 1

    rows, row_lower, row_upper = [], [], []

    def add(coefficients, lo=-np.inf, hi=np.inf):
        rows.append(coefficients)
        row_lower.append(lo)
        row_upper.append(hi)

    index = {s["branch_id"]: i for i, s in enumerate(branch_segments)}

    # Initial temperatures and stage-wise enthalpy balances.
    for i, segment in enumerate(branch_segments):
        initial = segment["high"] if segment["role"] == "hot" else segment["low"]
        add({it(i, 0): 1.0}, initial, initial)
        for t in range(stage_count):
            coefficients = {it(i, t + 1): 1.0, it(i, t): -1.0}
            for e, edge in enumerate(edges):
                if edge["hot"] is segment:
                    coefficients[iq(e, t)] = 1.0 / segment["cp"]
                elif edge["cold"] is segment:
                    coefficients[iq(e, t)] = -1.0 / segment["cp"]
            add(coefficients, 0.0, 0.0)

            # A physical branch has at most one exchanger in each stage.
            active_coefficients = {}
            for e, edge in enumerate(edges):
                if edge["hot"] is segment or edge["cold"] is segment:
                    active_coefficients[iy(e, t)] = 1.0
            if active_coefficients:
                add(active_coefficients, hi=1.0)

    # Exchanger duty activation and both counter-current terminal approaches.
    for e, edge in enumerate(edges):
        hi = index[edge["hot"]["branch_id"]]
        ci = index[edge["cold"]["branch_id"]]
        h, c = edge["hot"], edge["cold"]
        big_m = max(0.0, c["high"] - h["low"])
        for t in range(stage_count):
            add({iq(e, t): 1.0, iy(e, t): -edge["qmax"]}, hi=0.0)
            # T_hot,in >= T_cold,out; shifted coordinates encode DeltaTmin.
            add({it(hi, t): 1.0, it(ci, t + 1): -1.0,
                 iy(e, t): -big_m}, lo=-big_m)
            # T_hot,out >= T_cold,in.
            add({it(hi, t + 1): 1.0, it(ci, t): -1.0,
                 iy(e, t): -big_m}, lo=-big_m)

    # Pinch-mandatory branch endpoints must be reached on every equal-flow branch.
    for i, segment in enumerate(branch_segments):
        mandatory = ((segment["zone"] == "above" and segment["role"] == "hot") or
                     (segment["zone"] == "below" and segment["role"] == "cold"))
        if mandatory:
            target = segment["low"] if segment["role"] == "hot" else segment["high"]
            add({it(i, stage_count): 1.0}, target, target)

    # Valid integer cover cuts for pinch-mandatory branches. Each such
    # branch must transfer its full available duty; with at most one match
    # per stage and q_e,t <= qmax_e*y_e,t, at least
    # ceil(required_duty / max_incident_qmax) active assignments are needed.
    if mandatory_branch_cover_cuts:
        for i, segment in enumerate(branch_segments):
            mandatory = ((segment["zone"] == "above" and segment["role"] == "hot") or
                         (segment["zone"] == "below" and segment["role"] == "cold"))
            if not mandatory:
                continue
            incident = [
                (e, edge) for e, edge in enumerate(edges)
                if edge["hot"] is segment or edge["cold"] is segment
            ]
            max_qmax = max((edge["qmax"] for _, edge in incident), default=0.0)
            required_duty = segment["cp"] * (segment["high"] - segment["low"])
            if max_qmax <= TOL:
                add({}, lo=1.0)
                continue
            minimum_active = int(np.ceil(required_duty / max_qmax - 1e-10))
            if minimum_active > 0:
                coefficients = {
                    iy(e, t): 1.0
                    for e, _ in incident for t in range(stage_count)
                }
                add(coefficients, lo=minimum_active)

    # Symmetry breaking: branches created from one parent segment are
    # physically interchangeable. Sort their total active-stage counts in
    # non-increasing order; this retains at least one representative of every
    # branch-permutation orbit without removing any physical network.
    symmetry_constraint_count = 0
    if symmetry_breaking:
        active_terms = {s["branch_id"]: {} for s in branch_segments}
        for e, edge in enumerate(edges):
            for t in range(stage_count):
                active_terms[edge["hot"]["branch_id"]][iy(e, t)] = 1.0
                active_terms[edge["cold"]["branch_id"]][iy(e, t)] = 1.0
        groups = {}
        for segment in branch_segments:
            groups.setdefault(segment["segment_id"], []).append(segment)
        for group in groups.values():
            group.sort(key=lambda s: s["branch_number"])
            for left, right in zip(group, group[1:]):
                coefficients = dict(active_terms[left["branch_id"]])
                for column, value in active_terms[right["branch_id"]].items():
                    coefficients[column] = coefficients.get(column, 0.0) - value
                if coefficients:
                    add(coefficients, lo=0.0)
                    symmetry_constraint_count += 1

    matrix = lil_matrix((len(rows), nvar), dtype=float)
    for r, coefficients in enumerate(rows):
        for column, value in coefficients.items():
            matrix[r, column] = value

    objective = np.zeros(nvar)
    if objective_mode == "minimize_active_matches":
        objective[n_temp + n_duty:] = 1.0

    solver_metadata = {}
    if solver_backend == "highs":
        result = milp(
            objective, integrality=integrality,
            bounds=Bounds(lower, upper),
            constraints=LinearConstraint(matrix.tocsr(),
                                         np.asarray(row_lower), np.asarray(row_upper)),
            options={"time_limit": time_limit, "mip_rel_gap": 0.0},
        )
    elif solver_backend == "scip":
        try:
            import pyscipopt
            from pyscipopt import Model, quicksum, SCIP_PARAMEMPHASIS
        except ImportError as exc:
            raise RuntimeError(
                "SCIP backend requires PySCIPOpt; install the optional pyscipopt dependency"
            ) from exc
        scip = Model("fixed_split_staged_heat_duty_allocation")
        if scip_emphasis not in {"default", "feasibility"}:
            raise ValueError("scip_emphasis must be 'default' or 'feasibility'")
        if scip_emphasis == "feasibility":
            scip.setEmphasis(SCIP_PARAMEMPHASIS.FEASIBILITY)
        solver_metadata = {
            "scip_emphasis": scip_emphasis,
            "solver_version": f"{scip.getMajorVersion()}.{scip.getMinorVersion()}.{scip.getTechVersion()}",
            "solver_interface_version": getattr(pyscipopt, "__version__", "unknown"),
        }
        scip.setParam("display/verblevel", 0)
        scip.setParam("limits/time", float(time_limit))
        scip.setParam("limits/gap", 0.0)
        scip.setParam("parallel/maxnthreads", 1)
        variables = []
        for i in range(nvar):
            lb = float(lower[i]) if np.isfinite(lower[i]) else -scip.infinity()
            ub = float(upper[i]) if np.isfinite(upper[i]) else scip.infinity()
            vtype = "B" if integrality[i] else "C"
            variables.append(scip.addVar(name=f"x_{i}", vtype=vtype, lb=lb, ub=ub))
        csr = matrix.tocsr()
        for row in range(csr.shape[0]):
            start, end = csr.indptr[row], csr.indptr[row + 1]
            expression = quicksum(
                float(csr.data[k]) * variables[int(csr.indices[k])]
                for k in range(start, end)
            )
            lo, hi = float(row_lower[row]), float(row_upper[row])
            if np.isfinite(lo) and np.isfinite(hi) and abs(lo - hi) <= 1e-12:
                scip.addCons(expression == lo)
            else:
                if np.isfinite(lo):
                    scip.addCons(expression >= lo)
                if np.isfinite(hi):
                    scip.addCons(expression <= hi)
        scip.setObjective(quicksum(
            float(objective[i]) * variables[i]
            for i in range(nvar) if objective[i] != 0.0
        ), "minimize")
        scip.optimize()
        scip_status = str(scip.getStatus()).lower()
        solution = scip.getBestSol()
        has_solution = solution is not None
        values = (np.asarray([scip.getSolVal(solution, variable) for variable in variables], dtype=float)
                  if has_solution else None)
        optimal = scip_status == "optimal"
        infeasible = scip_status == "infeasible"
        result = SimpleNamespace(
            x=values,
            fun=float(scip.getSolObjVal(solution)) if has_solution else None,
            success=optimal,
            status=0 if optimal else 2 if infeasible else 1,
            message=f"SCIP status: {scip_status}",
        )
    else:
        raise ValueError("solver_backend must be 'highs' or 'scip'")
    has_primal = result.x is not None and bool(np.all(np.isfinite(result.x)))
    accepted_incumbent = bool(accept_time_limit_incumbent and has_primal and result.status == 1)
    status = ("FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE" if result.success or accepted_incumbent else
              "INFEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE" if result.status == 2 else
              "NOT_SOLVED")
    output = {
        "case_id": case_id, "branches_per_parent_segment": branches,
        "stages": stage_count, "dtmin_C": dtmin,
        "candidate_branch_edges": ne, "status": status,
        "solver": ("SciPy milp / HiGHS" if solver_backend == "highs" else "PySCIPOpt / SCIP"), "solver_message": str(result.message),
        "active_matches": [], "branch_balances": [], "parent_balances": [],
        "symmetry_breaking": bool(symmetry_breaking),
        "symmetry_breaking_constraints": symmetry_constraint_count,
        **solver_metadata,
    }
    if solver_backend == "scip":
        output.update({
            "model_variable_count": nvar,
            "model_binary_variable_count": int(np.sum(integrality)),
            "model_constraint_count": len(rows),
        })
    if objective_mode != "feasibility" or accept_time_limit_incumbent:
        output.update({
            "objective_mode": objective_mode,
            "objective_value": (float(result.fun) if has_primal else None),
            "optimality_proven": bool(result.success),
            "primal_solution_available": has_primal,
            "time_limit_incumbent_accepted": accepted_incumbent,
        })
    if not result.success and not accepted_incumbent:
        return output

    active_matches = []
    max_terminal_violation = 0.0
    for e, edge in enumerate(edges):
        hi = index[edge["hot"]["branch_id"]]
        ci = index[edge["cold"]["branch_id"]]
        for t in range(stage_count):
            duty = float(result.x[iq(e, t)])
            active = int(round(result.x[iy(e, t)]))
            if not active or duty <= TOL:
                continue
            hot_in, hot_out = float(result.x[it(hi, t)]), float(result.x[it(hi, t + 1)])
            cold_in, cold_out = float(result.x[it(ci, t)]), float(result.x[it(ci, t + 1)])
            gap1, gap2 = hot_in - cold_out, hot_out - cold_in
            max_terminal_violation = max(max_terminal_violation, 0.0, -gap1, -gap2)
            active_matches.append({
                "stage": t + 1, "zone": edge["hot"]["zone"],
                "hot_stream_id": edge["hot"]["stream_id"],
                "hot_segment_id": edge["hot"]["segment_id"],
                "hot_branch": edge["hot"]["branch_number"],
                "cold_stream_id": edge["cold"]["stream_id"],
                "cold_segment_id": edge["cold"]["segment_id"],
                "cold_branch": edge["cold"]["branch_number"],
                "duty_kW": duty, "hot_in_shifted_C": hot_in,
                "hot_out_shifted_C": hot_out, "cold_in_shifted_C": cold_in,
                "cold_out_shifted_C": cold_out,
                "hot_in_cold_out_shifted_gap_C": gap1,
                "hot_out_cold_in_shifted_gap_C": gap2,
            })

    branch_balances = []
    by_parent = {}
    max_branch_residual = 0.0
    max_mandatory_residual = 0.0
    for i, segment in enumerate(branch_segments):
        initial = float(result.x[it(i, 0)])
        final = float(result.x[it(i, stage_count)])
        duty = ((initial - final) if segment["role"] == "hot" else
                (final - initial)) * segment["cp"]
        available = segment["cp"] * (segment["high"] - segment["low"])
        residual = available - duty
        mandatory = ((segment["zone"] == "above" and segment["role"] == "hot") or
                     (segment["zone"] == "below" and segment["role"] == "cold"))
        if mandatory:
            max_mandatory_residual = max(max_mandatory_residual, abs(residual))
        max_branch_residual = max(max_branch_residual, abs(
            duty - sum(m["duty_kW"] for m in active_matches
                       if ((m["hot_segment_id"] == segment["segment_id"] and
                            m["hot_branch"] == segment["branch_number"]) or
                           (m["cold_segment_id"] == segment["segment_id"] and
                            m["cold_branch"] == segment["branch_number"])))
        ))
        branch_balances.append({
            "segment_id": segment["segment_id"], "branch": segment["branch_number"],
            "role": segment["role"], "zone": segment["zone"],
            "parent_CP_kW_per_K": segment["parent_cp"],
            "branch_fraction": segment["branch_fraction"],
            "branch_CP_kW_per_K": segment["cp"],
            "initial_shifted_C": initial, "final_shifted_C": final,
            "allocated_process_duty_kW": duty, "available_branch_duty_kW": available,
            "unallocated_branch_duty_kW": residual,
        })
        by_parent.setdefault(segment["segment_id"], []).append({
            "segment": segment, "initial": initial, "final": final,
            "duty": duty, "residual": residual,
        })

    parent_balances = []
    for parent_id, branch_rows in sorted(by_parent.items()):
        first = branch_rows[0]["segment"]
        parent_cp = first["parent_cp"]
        recombined = sum(x["segment"]["cp"] * x["final"] for x in branch_rows) / parent_cp
        initial = first["high"] if first["role"] == "hot" else first["low"]
        parent_duty = sum(x["duty"] for x in branch_rows)
        parent_available = parent_cp * (first["high"] - first["low"])
        parent_balances.append({
            "segment_id": parent_id, "role": first["role"], "zone": first["zone"],
            "parent_CP_kW_per_K": parent_cp, "branch_count": branches,
            "recombined_outlet_shifted_C": recombined,
            "parent_initial_shifted_C": initial,
            "allocated_process_duty_kW": parent_duty,
            "available_parent_duty_kW": parent_available,
            "unallocated_parent_duty_kW": parent_available - parent_duty,
            "parent_enthalpy_residual_kW": (
                parent_cp * (initial - recombined) - parent_duty
                if first["role"] == "hot" else
                parent_cp * (recombined - initial) - parent_duty
            ),
        })

    total_recovery = sum(m["duty_kW"] for m in active_matches)
    qh_utility = sum(x["unallocated_parent_duty_kW"] for x in parent_balances
                     if x["zone"] == "above" and x["role"] == "cold")
    qc_utility = sum(x["unallocated_parent_duty_kW"] for x in parent_balances
                     if x["zone"] == "below" and x["role"] == "hot")
    max_parent_residual = max([abs(x["parent_enthalpy_residual_kW"])
                               for x in parent_balances] or [0.0])
    output.update({
        "active_exchanger_stage_assignments": len(active_matches),
        "total_process_heat_recovery_kW": total_recovery,
        "minimum_hot_utility_above_pinch_kW": qh_utility,
        "minimum_cold_utility_below_pinch_kW": qc_utility,
        "max_terminal_gap_violation_C": max_terminal_violation,
        "max_branch_energy_residual_kW": max_branch_residual,
        "max_parent_enthalpy_residual_kW": max_parent_residual,
        "max_mandatory_branch_residual_kW": max_mandatory_residual,
        "active_matches": active_matches,
        "branch_balances": branch_balances,
        "parent_balances": parent_balances,
    })
    if (max_terminal_violation > 1e-7 or max_branch_residual > 1e-5 or
            max_parent_residual > 1e-5 or max_mandatory_residual > 1e-5):
        raise RuntimeError("EXP-21C post-solve terminal/branch/parent validation failed")
    return output


def write_outputs(results: list[dict], outdir: Path) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    summary, matches, branches, parents = [], [], [], []
    for result in results:
        summary.append({k: v for k, v in result.items()
                        if k not in {"active_matches", "branch_balances", "parent_balances"}})
        matches.extend(result["active_matches"])
        branches.extend(result["branch_balances"])
        parents.extend(result["parent_balances"])

    def write_csv(path: Path, rows: list[dict]) -> None:
        if not rows:
            path.write_text("", encoding="utf-8")
            return
        fields = list(dict.fromkeys(k for row in rows for k in row))
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            for row in rows:
                writer.writerow({k: (format(v, ".12g") if isinstance(v, (float, np.floating)) else v)
                                 for k, v in row.items()})

    write_csv(outdir / "EXP-21C-FIXED-SPLIT-STAGED-SUMMARY-2026-12-18.csv", summary)
    write_csv(outdir / "EXP-21C-FIXED-SPLIT-STAGED-MATCHES-2026-12-18.csv", matches)
    write_csv(outdir / "EXP-21C-FIXED-SPLIT-STAGED-BRANCH-BALANCES-2026-12-18.csv", branches)
    write_csv(outdir / "EXP-21C-FIXED-SPLIT-STAGED-PARENT-BALANCES-2026-12-18.csv", parents)
    payload = {
        "experiment_id": "EXP-21C",
        "method": "MILP with fixed equal-CP parallel branches and serial staged exchangers",
        "split_policy": "Every pinch-zone parent segment is divided into the same fixed number of equal-CP branches; branch fractions are parameters, not optimization variables.",
        "stage_policy": "Each branch may participate in at most one exchanger per stage and may pass through multiple stages; branches recombine only after the final stage.",
        "temperature_note": "EXP-18 shifted-temperature coordinates are used; nonnegative terminal gaps enforce the specified actual DeltaTmin.",
        "assumptions": [
            "constant CP and sensible heat only", "counter-current exchangers",
            "fixed equal branch fractions; no continuous split optimization",
            "no inter-stage mixing or recombination", "same-pinch-zone matches only",
            "one exchanger per branch per stage", "no area, UA, pressure drop, hydraulics, controllability, fouling or economics",
            "feasibility model only; no global HEN optimality claim"
        ],
        "cases": summary,
    }
    (outdir / "EXP-21C-FIXED-SPLIT-STAGED-2026-12-18.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--branches", type=int, default=3)
    parser.add_argument("--stages", type=int, default=5)
    parser.add_argument("--time-limit", type=int, default=120)
    args = parser.parse_args()
    segments = load_segments(DEFAULT_INPUT)
    results = [
        solve_case(segments, "ZAWIA_REFORMER_2026", 25.0, args.branches, args.stages, args.time_limit),
        solve_case(segments, "ZAWIYA_CDU_2026", 20.0, args.branches, args.stages, args.time_limit),
    ]
    write_outputs(results, OUT)
    print(json.dumps([
        {"case_id": r["case_id"], "status": r["status"],
         "candidate_branch_edges": r["candidate_branch_edges"],
         "active_assignments": r.get("active_exchanger_stage_assignments"),
         "process_heat_recovery_kW": r.get("total_process_heat_recovery_kW")}
        for r in results
    ], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
