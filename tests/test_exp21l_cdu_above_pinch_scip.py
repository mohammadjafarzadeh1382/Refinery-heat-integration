from pathlib import Path
import importlib.util
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "run_exp21l_cdu_above_pinch_scip.py"
SPEC = importlib.util.spec_from_file_location("exp21l", SCRIPT)
exp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(exp)


def seg(stream, role, zone, cp, low, high):
    return {"case_id": exp.CASE_ID, "stream_id": stream,
            "segment_id": f"{stream}:{zone}", "role": role, "zone": zone,
            "parent_cp": float(cp), "low": float(low), "high": float(high)}


def test_scip_backend_solves_toy_and_preserves_physical_balances():
    pytest.importorskip("pyscipopt")
    rows = [seg("H", "hot", "above", 1, 100, 200),
            seg("C", "cold", "above", 1, 100, 200)]
    result = exp.run(rows, branches=2, stages=2, time_limit=20)
    assert result["solver"] == "PySCIPOpt / SCIP"
    assert result["solver_version"]
    assert result["solver_interface_version"] == "6.3.0"
    assert result["status"] == "FEASIBLE"
    assert result["primal_solution_available"] is True
    assert result["optimality_proven"] is True
    assert result["objective_value"] == pytest.approx(2.0)
    assert result["active_match_count"] == 2
    assert result["cover_cut_count"] == 2
    assert result["symmetry_breaking_constraints"] == 2
    assert result["max_terminal_gap_violation_C"] <= 1e-8
    assert result["max_branch_energy_residual_kW"] <= 1e-7
    assert result["max_parent_enthalpy_residual_kW"] <= 1e-7



def test_scip_feasibility_emphasis_solves_toy_and_preserves_balances():
    pytest.importorskip("pyscipopt")
    rows = [seg("H", "hot", "above", 1, 100, 200),
            seg("C", "cold", "above", 1, 100, 200)]
    result = exp.solve_case(
        rows, exp.CASE_ID, exp.DTMIN_C, branches=2, stages=2,
        time_limit=20, objective_mode="feasibility",
        accept_time_limit_incumbent=True, symmetry_breaking=True,
        mandatory_branch_cover_cuts=True, solver_backend="scip",
        scip_emphasis="feasibility",
    )
    assert result["status"] == "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
    assert result["primal_solution_available"] is True
    assert result["scip_emphasis"] == "feasibility"
    assert result["max_terminal_gap_violation_C"] <= 1e-8
    assert result["max_branch_energy_residual_kW"] <= 1e-7
    assert result["max_parent_enthalpy_residual_kW"] <= 1e-7


def test_scip_runner_rejects_missing_above_pinch_inputs():
    rows = [seg("H", "hot", "below", 1, 0, 100)]
    with pytest.raises(ValueError, match="above-pinch"):
        exp.run(rows, time_limit=5)


def test_scip_runner_rejects_nonpositive_time_limit():
    rows = [seg("H", "hot", "above", 1, 100, 200),
            seg("C", "cold", "above", 1, 100, 200)]
    with pytest.raises(ValueError, match="positive"):
        exp.run(rows, time_limit=0)
