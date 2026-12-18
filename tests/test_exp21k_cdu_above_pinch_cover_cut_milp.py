from pathlib import Path
import importlib.util
import sys

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "run_exp21k_cdu_above_pinch_cover_cut_milp.py"
SPEC = importlib.util.spec_from_file_location("exp21k", SCRIPT)
exp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(exp)
sys.path.insert(0, str(ROOT / "scripts"))
import solve_fixed_split_staged_heat_duty_allocation as solver

def seg(stream, role, zone, cp, low, high):
    return {"case_id": exp.CASE_ID, "stream_id": stream,
            "segment_id": f"{stream}:{zone}", "role": role, "zone": zone,
            "parent_cp": float(cp), "low": float(low), "high": float(high)}

def test_cover_cut_and_symmetry_formulation_preserves_toy_integer_optimum():
    rows = [seg("H", "hot", "above", 1, 100, 200),
            seg("C", "cold", "above", 1, 100, 200)]
    baseline = solver.solve_case(rows, exp.CASE_ID, 20, branches=2, stages=2,
                                 time_limit=10, objective_mode="minimize_active_matches",
                                 accept_time_limit_incumbent=True, symmetry_breaking=True,
                                 mandatory_branch_cover_cuts=False)
    strengthened = exp.run(rows, branches=2, stages=2, time_limit=10)
    assert baseline["status"] == "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
    assert strengthened["status"] == "FEASIBLE"
    assert strengthened["objective_value"] == baseline["objective_value"]
    assert strengthened["active_match_count"] == 2
    assert strengthened["cover_cut_count"] == 2
    assert strengthened["symmetry_breaking_constraints"] == 2
    assert strengthened["max_terminal_gap_violation_C"] <= 1e-8
    assert strengthened["max_branch_energy_residual_kW"] <= 1e-7
    assert strengthened["max_parent_enthalpy_residual_kW"] <= 1e-7

def test_missing_above_pinch_inputs_are_rejected():
    rows = [seg("H", "hot", "below", 1, 0, 100)]
    try:
        exp.run(rows, time_limit=5)
    except ValueError as exc:
        assert "above-pinch" in str(exc)
    else:
        raise AssertionError("Missing above-pinch inputs must be rejected")

def test_time_limit_must_be_positive():
    rows = [seg("H", "hot", "above", 1, 100, 200),
            seg("C", "cold", "above", 1, 100, 200)]
    try:
        exp.run(rows, time_limit=0)
    except ValueError as exc:
        assert "positive" in str(exc)
    else:
        raise AssertionError("Non-positive time limits must be rejected")
