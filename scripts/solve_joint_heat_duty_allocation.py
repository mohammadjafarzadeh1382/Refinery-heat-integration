#!/usr/bin/env python3
"""Joint pinch-zone heat-duty allocation on a continuous parallel-branch superstructure.

Each stream segment is split into parallel branches; each active branch is assigned
to at most one counter-current exchanger. Branch CP fractions are continuous LP
variables. This is a declared restricted superstructure, not a general HEN synthesis.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv"
OUT = ROOT / "results/hen-screening"
TOL = 1e-8


def load_segments(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    required = {"case_id", "stream_id", "role", "CP_kW_per_K",
                "shifted_low_C", "shifted_high_C", "pinch_shifted_C"}
    if not rows or not required.issubset(rows[0]):
        raise ValueError(f"Input must contain columns {sorted(required)} and at least one row")
    seen = set()
    result = []
    for r in rows:
        key = (r["case_id"], r["stream_id"])
        if key in seen:
            raise ValueError(f"Duplicate stream row: {key}")
        seen.add(key)
        role = r["role"].strip().lower()
        cp, low, high, pinch = (float(r[k]) for k in
            ("CP_kW_per_K", "shifted_low_C", "shifted_high_C", "pinch_shifted_C"))
        if role not in {"hot", "cold"} or cp <= 0 or high < low:
            raise ValueError(f"Invalid stream row: {key}")
        for zone, a, b in (("above", max(low, pinch), high),
                           ("below", low, min(high, pinch))):
            if b - a > TOL:
                result.append({"case_id": key[0], "stream_id": key[1],
                    "segment_id": f"{key[1]}:{zone}", "role": role, "zone": zone,
                    "cp": cp, "low": a, "high": b, "pinch": pinch})
    return result


def mandatory_capacity_diagnostics(segs: list[dict], edges: list[dict],
                                     tolerance: float = TOL) -> list[dict]:
    """Necessary local capacity checks for pinch-mandatory stream segments.

    A mandatory segment can reach its full endpoint only through branches whose
    terminal headroom is at least that segment's full shifted temperature span.
    The summed counterpart capacity is a necessary (not sufficient) condition.
    """
    diagnostics = []
    for seg in segs:
        mandatory = (seg["zone"] == "above" and seg["role"] == "hot") or (
                    seg["zone"] == "below" and seg["role"] == "cold")
        if not mandatory:
            continue
        span = seg["high"] - seg["low"]
        required = seg["cp"] * span
        compatible_capacity = 0.0
        compatible_ids = []
        for edge in edges:
            if edge["headroom"] + tolerance < span:
                continue
            if seg["role"] == "hot" and edge["hot"] is seg:
                other = edge["cold"]
            elif seg["role"] == "cold" and edge["cold"] is seg:
                other = edge["hot"]
            else:
                continue
            other_span = other["high"] - other["low"]
            compatible_capacity += other["cp"] * min(other_span, edge["headroom"])
            compatible_ids.append(other["segment_id"])
        if compatible_capacity + tolerance < required:
            diagnostics.append({
                "segment_id": seg["segment_id"],
                "role": seg["role"],
                "zone": seg["zone"],
                "required_duty_kW": required,
                "compatible_counterpart_capacity_kW": compatible_capacity,
                "compatible_counterpart_segments": sorted(compatible_ids),
                "deficit_kW": required - compatible_capacity,
                "diagnostic": "NECESSARY_FULL_SPAN_COUNTERPART_CAPACITY_DEFICIT"
            })
    return diagnostics


def solve_case(segments: list[dict], case_id: str, dtmin: float,
               tolerance: float = TOL) -> dict:
    segs = [s for s in segments if s["case_id"] == case_id]
    edges = []
    for h in (s for s in segs if s["role"] == "hot"):
        for c in (s for s in segs if s["role"] == "cold" and s["zone"] == h["zone"]):
            head = h["high"] - c["low"]
            if head > tolerance:
                edges.append({"hot": h, "cold": c, "headroom": head})
    n = len(edges)
    diagnostics = mandatory_capacity_diagnostics(segs, edges, tolerance)
    if n == 0:
        return {"case_id": case_id, "status": "INFEASIBLE",
                "solver_message": "No same-zone hot/cold pair has positive terminal headroom",
                "candidate_edges": 0, "infeasibility_diagnostics": diagnostics,
                "matches": [], "streams": []}

    # Variables per candidate edge: hot split fraction, cold split fraction, exchanger duty.
    def ih(k): return 3 * k
    def ic(k): return 3 * k + 1
    def iq(k): return 3 * k + 2
    nv = 3 * n
    # Pinch-side equalities fix total process duty; this is a feasibility LP,
    # not a meaningful heat-recovery optimization objective.
    objective = np.zeros(nv)

    a_ub, b_ub = [], []
    for k, e in enumerate(edges):
        h, c, head = e["hot"], e["cold"], e["headroom"]
        for alpha_idx, s in ((ih(k), h), (ic(k), c)):
            # Q <= alpha * CP * segment temperature span
            # Q <= alpha * CP * shifted terminal headroom
            limit = min(s["high"] - s["low"], head)
            row = np.zeros(nv); row[iq(k)] = 1; row[alpha_idx] = -s["cp"] * limit
            a_ub.append(row); b_ub.append(0.0)

    a_eq, b_eq = [], []
    # Every parent segment's CP is conserved across its candidate branches.
    for s in segs:
        row = np.zeros(nv)
        for k, e in enumerate(edges):
            if e["hot"] is s: row[ih(k)] = 1
            if e["cold"] is s: row[ic(k)] = 1
        if row.any():
            a_eq.append(row); b_eq.append(1.0)

    # Pinch rules: above pinch, all hot process duty must be recovered;
    # below pinch, all cold process demand must be supplied by process heat.
    # The opposite-side residuals are utilities (hot above / cooling below).
    for s in segs:
        mandatory = (s["zone"] == "above" and s["role"] == "hot") or (
                    s["zone"] == "below" and s["role"] == "cold")
        if mandatory:
            row = np.zeros(nv)
            for k, e in enumerate(edges):
                if e["hot"] is s or e["cold"] is s: row[iq(k)] = 1
            a_eq.append(row)
            b_eq.append(s["cp"] * (s["high"] - s["low"]))

    result = linprog(objective, A_ub=np.asarray(a_ub), b_ub=np.asarray(b_ub),
        A_eq=np.asarray(a_eq) if a_eq else None, b_eq=np.asarray(b_eq) if b_eq else None,
        bounds=[(0, 1), (0, 1), (0, None)] * n, method="highs")

    if not result.success:
        return {"case_id": case_id, "status": "INFEASIBLE",
            "solver_message": result.message, "solver": "SciPy linprog / HiGHS",
            "candidate_edges": n, "infeasibility_diagnostics": diagnostics,
            "matches": [], "streams": []}

    dt_half = dtmin / 2.0
    active, allocations = [], {s["segment_id"]: [] for s in segs}
    max_terminal_violation = 0.0
    for k, e in enumerate(edges):
        h, c = e["hot"], e["cold"]
        ah, ac, q = float(result.x[ih(k)]), float(result.x[ic(k)]), float(result.x[iq(k)])
        if q <= tolerance:
            continue
        if ah <= tolerance or ac <= tolerance:
            raise RuntimeError("Positive duty returned with a zero-CP branch")
        cph, cpc = ah * h["cp"], ac * c["cp"]
        th_in = h["high"] + dt_half
        tc_in = c["low"] - dt_half
        th_out = th_in - q / cph
        tc_out = tc_in + q / cpc
        approach_1 = th_in - tc_out
        approach_2 = th_out - tc_in
        violation = max(0.0, dtmin - approach_1, dtmin - approach_2)
        max_terminal_violation = max(max_terminal_violation, violation)
        item = {"case_id": case_id, "zone": h["zone"],
            "hot_stream_id": h["stream_id"], "cold_stream_id": c["stream_id"],
            "hot_split_fraction": ah, "cold_split_fraction": ac,
            "hot_branch_CP_kW_per_K": cph, "cold_branch_CP_kW_per_K": cpc,
            "duty_kW": q, "hot_in_C": th_in, "hot_out_C": th_out,
            "cold_in_C": tc_in, "cold_out_C": tc_out,
            "hot_in_cold_out_approach_C": approach_1,
            "hot_out_cold_in_approach_C": approach_2,
            "status": "ACTIVE_MATCH"}
        active.append(item)
        allocations[h["segment_id"]].append(("hot", ah, q, th_out))
        allocations[c["segment_id"]].append(("cold", ac, q, tc_out))

    stream_rows = []
    max_split_residual = 0.0
    max_parent_energy_residual = 0.0
    qh_utility = qc_utility = 0.0
    for s in segs:
        branches = allocations[s["segment_id"]]
        active_fraction = sum(x[1] for x in branches)
        bypass_fraction = max(0.0, 1.0 - active_fraction)
        total_q = sum(x[2] for x in branches)
        cp = s["cp"]
        if s["role"] == "hot":
            inlet = s["high"] + dt_half
            target = s["low"] + dt_half
            mixed = (sum((x[1] * cp) * x[3] for x in branches) +
                     bypass_fraction * cp * inlet) / cp
            energy_residual = cp * (inlet - mixed) - total_q
        else:
            inlet = s["low"] - dt_half
            target = s["high"] - dt_half
            mixed = (sum((x[1] * cp) * x[3] for x in branches) +
                     bypass_fraction * cp * inlet) / cp
            energy_residual = cp * (mixed - inlet) - total_q
        split_residual = active_fraction + bypass_fraction - 1.0
        max_split_residual = max(max_split_residual, abs(split_residual))
        max_parent_energy_residual = max(max_parent_energy_residual, abs(energy_residual))
        available = cp * (s["high"] - s["low"])
        if s["zone"] == "above" and s["role"] == "cold":
            qh_utility += max(0.0, available - total_q)
        if s["zone"] == "below" and s["role"] == "hot":
            qc_utility += max(0.0, available - total_q)
        stream_rows.append({"case_id": case_id, "segment_id": s["segment_id"],
            "stream_id": s["stream_id"], "zone": s["zone"], "role": s["role"],
            "parent_CP_kW_per_K": cp, "active_split_fraction": active_fraction,
            "bypass_split_fraction": bypass_fraction,
            "branch_CP_sum_kW_per_K": active_fraction * cp + bypass_fraction * cp,
            "available_duty_kW": available, "allocated_process_duty_kW": total_q,
            "mixed_outlet_temperature_C": mixed, "segment_inlet_temperature_C": inlet,
            "segment_target_temperature_C": target,
            "parent_energy_balance_residual_kW": energy_residual,
            "split_fraction_residual": split_residual})

    total_q = sum(m["duty_kW"] for m in active)
    if max_terminal_violation > 1e-6 or max_split_residual > 1e-8 or max_parent_energy_residual > 1e-6:
        raise RuntimeError("Post-solve physical balance/terminal validation failed")
    return {"case_id": case_id, "status": "FEASIBLE_RESTRICTED_SUPERSTRUCTURE",
        "solver_message": result.message, "solver": "SciPy linprog / HiGHS",
        "candidate_edges": n, "active_matches": len(active), "total_process_heat_recovery_kW": total_q,
        "minimum_hot_utility_above_pinch_kW": qh_utility,
        "minimum_cold_utility_below_pinch_kW": qc_utility,
        "max_terminal_approach_violation_C": max_terminal_violation,
        "max_split_fraction_residual": max_split_residual,
        "max_parent_energy_balance_residual_kW": max_parent_energy_residual,
        "infeasibility_diagnostics": [],
        "matches": active, "streams": stream_rows}


def write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", encoding="utf-8", newline="") as f:
        fields = list(dict.fromkeys(key for row in rows for key in row))
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows([{k: (format(v, ".12g") if isinstance(v, float) else v)
                           for k, v in row.items()} for row in rows])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--dtmin-zawia", type=float, default=25.0)
    parser.add_argument("--dtmin-cdu", type=float, default=20.0)
    args = parser.parse_args()
    segments = load_segments(args.input)
    dts = {"ZAWIA_REFORMER_2026": args.dtmin_zawia, "ZAWIYA_CDU_2026": args.dtmin_cdu}
    summaries, matches, streams = [], [], []
    for case_id in sorted({s["case_id"] for s in segments}):
        if case_id not in dts:
            raise ValueError(f"No declared ΔTmin for case {case_id}")
        result = solve_case(segments, case_id, dts[case_id])
        summaries.append({k: v for k, v in result.items() if k not in {"matches", "streams"}})
        matches.extend(result["matches"])
        streams.extend(result["streams"])
    write_csv(OUT / "EXP-21-JOINT-HEAT-DUTY-ALLOCATION-SUMMARY-2026-12-18.csv", summaries)
    write_csv(OUT / "EXP-21-JOINT-HEAT-DUTY-ALLOCATION-MATCHES-2026-12-18.csv", matches)
    write_csv(OUT / "EXP-21-PARENT-STREAM-BALANCES-2026-12-18.csv", streams)
    payload = {"experiment_id": "EXP-21", "method": "continuous LP on parallel one-exchanger-per-branch superstructure",
        "solver": "SciPy linprog / HiGHS", "dtmin_C": dts,
        "assumptions": ["constant CP", "sensible heat only", "counter-current exchangers",
            "parallel stream splitting; one exchanger per active branch", "enthalpy-conserving branch recombination",
            "no cross-pinch matches", "no area, pressure-drop, hydraulics, controllability or economics"],
        "cases": summaries}
    (OUT / "EXP-21-JOINT-HEAT-DUTY-ALLOCATION-2026-12-18.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({"experiment_id": "EXP-21",
        "cases": [{"case_id": x["case_id"], "status": x["status"],
                   "active_matches": x.get("active_matches", 0),
                   "candidate_edges": x["candidate_edges"],
                   "QHmin_model_kW": x.get("minimum_hot_utility_above_pinch_kW"),
                   "QCmin_model_kW": x.get("minimum_cold_utility_below_pinch_kW")}
                  for x in summaries]}, indent=2))
    # Infeasibility is a valid scientific result; it is recorded, not converted to a fake solution.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
