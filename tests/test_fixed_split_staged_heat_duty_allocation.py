import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "solve_fixed_split_staged_heat_duty_allocation.py"
SPEC = importlib.util.spec_from_file_location("exp21c", SCRIPT)
model = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(model)


def seg(stream_id, role, zone, cp, low, high):
    return {
        "case_id": "SYNTHETIC", "stream_id": stream_id,
        "segment_id": f"{stream_id}:{zone}", "role": role, "zone": zone,
        "parent_cp": float(cp), "low": float(low), "high": float(high),
    }


def test_equal_split_fractions_and_parent_cp_are_conserved():
    parents = [
        seg("H", "hot", "above", 12.0, 0.0, 100.0),
        seg("C", "cold", "above", 6.0, 0.0, 80.0),
    ]
    branches = model.expand_equal_branches(parents, "SYNTHETIC", 3)
    assert len(branches) == 6
    for parent in parents:
        children = [x for x in branches if x["segment_id"] == parent["segment_id"]]
        assert sum(x["branch_fraction"] for x in children) == pytest.approx(1.0)
        assert sum(x["cp"] for x in children) == pytest.approx(parent["parent_cp"])


def test_fixed_split_serial_train_satisfies_all_branch_endpoints():
    parents = [
        seg("H", "hot", "above", 1.0, 0.0, 100.0),
        seg("C_LOW", "cold", "above", 1.0, 0.0, 10.0),
        seg("C_HIGH", "cold", "above", 1.0, 10.0, 100.0),
    ]
    result = model.solve_case(parents, "SYNTHETIC", 20.0, branches=3, stages=3)
    assert result["status"] == "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
    assert result["total_process_heat_recovery_kW"] == pytest.approx(100.0)
    assert result["max_terminal_gap_violation_C"] <= 1e-8
    assert result["max_branch_energy_residual_kW"] <= 1e-7
    assert result["max_parent_enthalpy_residual_kW"] <= 1e-7
    assert result["max_mandatory_branch_residual_kW"] <= 1e-7
    assert len(result["branch_balances"]) == 9
    assert len(result["parent_balances"]) == 3


def test_each_branch_has_at_most_one_exchanger_per_stage():
    parents = [
        seg("H", "hot", "above", 2.0, 100.0, 150.0),
        seg("C1", "cold", "above", 2.0, 20.0, 45.0),
        seg("C2", "cold", "above", 2.0, 20.0, 45.0),
    ]
    result = model.solve_case(parents, "SYNTHETIC", 20.0, branches=3, stages=4)
    assert result["status"] == "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
    for stage in range(1, 5):
        for stream in ("H", "C1", "C2"):
            for branch in range(1, 4):
                count = sum(
                    1 for match in result["active_matches"]
                    if match["stage"] == stage and (
                        (match["hot_segment_id"] == stream + ":above" and match["hot_branch"] == branch) or
                        (match["cold_segment_id"] == stream + ":above" and match["cold_branch"] == branch)
                    )
                )
                assert count <= 1


def test_real_zawia_reformer_fixed_split_case():
    rows = model.load_segments(
        Path(__file__).parents[1] /
        "results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv"
    )
    result = model.solve_case(rows, "ZAWIA_REFORMER_2026", 25.0, branches=3, stages=5)
    assert result["status"] == "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE"
    assert result["max_terminal_gap_violation_C"] <= 1e-7
    assert result["max_branch_energy_residual_kW"] <= 1e-5
    assert result["max_parent_enthalpy_residual_kW"] <= 1e-5
    assert result["max_mandatory_branch_residual_kW"] <= 1e-5


def test_real_cdu_returns_explicit_solver_classification():
    rows = model.load_segments(
        Path(__file__).parents[1] /
        "results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv"
    )
    result = model.solve_case(rows, "ZAWIYA_CDU_2026", 20.0, branches=3, stages=5)
    assert result["status"] in {
        "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE",
        "INFEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE",
        "NOT_SOLVED",
    }
    if result["status"] == "FEASIBLE_FIXED_SPLIT_STAGED_SUPERSTRUCTURE":
        assert result["max_terminal_gap_violation_C"] <= 1e-7
        assert result["max_branch_energy_residual_kW"] <= 1e-5
        assert result["max_parent_enthalpy_residual_kW"] <= 1e-5
        assert result["max_mandatory_branch_residual_kW"] <= 1e-5
