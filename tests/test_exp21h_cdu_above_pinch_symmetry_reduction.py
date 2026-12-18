from pathlib import Path
import importlib.util
import sys

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "run_exp21h_cdu_above_pinch_symmetry_reduction.py"
SPEC = importlib.util.spec_from_file_location("exp21h", SCRIPT)
model = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(model)
sys.path.insert(0, str(SCRIPT.parents[1] / "scripts"))
from solve_fixed_split_staged_heat_duty_allocation import solve_case

def seg(stream, role, zone, cp, low, high):
    return {"case_id": model.CASE_ID, "stream_id": stream,
            "segment_id": f"{stream}:{zone}", "role": role, "zone": zone,
            "parent_cp": float(cp), "low": float(low), "high": float(high)}

def test_symmetry_breaking_preserves_toy_feasibility_and_objective():
    rows = [
        seg("HA", "hot", "above", 1, 100, 200),
        seg("CA", "cold", "above", 1, 100, 200),
        seg("HB", "hot", "below", 1, 0, 100),
        seg("CB", "cold", "below", 1, 0, 100),
    ]
    r = model.run(rows, branches=2, stages=2, time_limit=10)
    above_rows = [row for row in rows if row["zone"] == "above"]
    baseline = solve_case(
        above_rows, model.CASE_ID, model.DTMIN_C, branches=2, stages=2,
        time_limit=10, objective_mode="minimize_active_matches",
        accept_time_limit_incumbent=True, symmetry_breaking=False,
    )
    assert r["status"] == "FEASIBLE"
    assert baseline["status"] == "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
    assert r["objective_value"] == baseline["objective_value"]
    assert r["active_match_count"] == len(baseline["active_matches"])
    assert r["symmetry_breaking"] == "non-increasing total active-stage count across exchangeable branches of each parent segment"
    assert r["symmetry_breaking_constraints"] == 2
    assert r["primal_solution_available"] is True
    assert r["optimality_proven"] is True
    assert r["active_match_count"] == 2
    assert r["max_terminal_gap_violation_C"] <= 1e-8
    assert r["max_branch_energy_residual_kW"] <= 1e-7
    assert r["max_parent_enthalpy_residual_kW"] <= 1e-7

def test_missing_above_zone_is_rejected():
    try:
        model.run([seg("HB", "hot", "below", 1, 0, 100)], time_limit=5)
    except ValueError as exc:
        assert "above-pinch" in str(exc)
    else:
        raise AssertionError("Missing above-pinch inputs must be rejected")
