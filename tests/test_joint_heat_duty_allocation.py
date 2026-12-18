import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "solve_joint_heat_duty_allocation.py"
SPEC = importlib.util.spec_from_file_location("joint_heat_allocation", SCRIPT)
model = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(model)


def seg(stream_id, role, zone, cp, low, high, pinch=0):
    return {"case_id": "X", "stream_id": stream_id, "segment_id": f"{stream_id}:{zone}",
            "role": role, "zone": zone, "cp": float(cp), "low": float(low),
            "high": float(high), "pinch": float(pinch)}


def test_single_exchanger_exact_duty_and_terminal_approaches():
    rows = [seg("H", "hot", "above", 2, 100, 150),
            seg("C", "cold", "above", 2, 20, 70)]
    result = model.solve_case(rows, "X", 20)
    assert result["status"] == "FEASIBLE_RESTRICTED_SUPERSTRUCTURE"
    assert result["total_process_heat_recovery_kW"] == 100
    match = result["matches"][0]
    assert match["duty_kW"] == 100
    assert match["hot_in_cold_out_approach_C"] >= 20
    assert match["hot_out_cold_in_approach_C"] >= 20


def test_parent_stream_split_and_recombination_conserve_cp_and_energy():
    rows = [seg("H", "hot", "above", 2, 100, 150),
            seg("C1", "cold", "above", 2, 20, 45),
            seg("C2", "cold", "above", 2, 20, 45)]
    result = model.solve_case(rows, "X", 20)
    assert result["status"] == "FEASIBLE_RESTRICTED_SUPERSTRUCTURE"
    hot_matches = [m for m in result["matches"] if m["hot_stream_id"] == "H"]
    assert len(hot_matches) == 2
    assert sum(m["hot_split_fraction"] for m in hot_matches) == pytest.approx(1.0)
    assert sum(m["hot_branch_CP_kW_per_K"] for m in hot_matches) == pytest.approx(2.0)
    hrow = next(s for s in result["streams"] if s["segment_id"] == "H:above")
    assert hrow["mixed_outlet_temperature_C"] == pytest.approx(hrow["segment_target_temperature_C"])
    assert hrow["parent_energy_balance_residual_kW"] == pytest.approx(0, abs=1e-8)


def test_below_pinch_matches_cold_demand_and_reports_cooling_residual():
    rows = [seg("H", "hot", "below", 4, 0, 50),
            seg("C", "cold", "below", 2, 0, 50)]
    result = model.solve_case(rows, "X", 20)
    assert result["status"] == "FEASIBLE_RESTRICTED_SUPERSTRUCTURE"
    assert result["total_process_heat_recovery_kW"] == pytest.approx(100)
    assert result["minimum_cold_utility_below_pinch_kW"] == pytest.approx(100)


def test_cross_pinch_pair_is_structurally_excluded():
    rows = [seg("H", "hot", "above", 2, 50, 100),
            seg("C", "cold", "below", 2, 0, 50)]
    result = model.solve_case(rows, "X", 20)
    assert result["status"] == "INFEASIBLE"
    assert result["candidate_edges"] == 0


def test_terminal_approach_infeasibility_is_reported_not_repaired():
    rows = [seg("H", "hot", "above", 2, 40, 100),
            seg("C", "cold", "above", 2, 30, 80)]
    # headroom = 100 - 30 = 70; this is feasible. A negative headroom
    # pair cannot be created; instead use a narrow headroom below full hot duty.
    rows = [seg("H", "hot", "above", 2, 0, 100),
            seg("C", "cold", "above", 2, 90, 100)]
    result = model.solve_case(rows, "X", 20)
    assert result["status"] == "INFEASIBLE"
    assert "infeasible" in result["solver_message"].lower()


def test_no_shifted_overlap_pair_is_not_excluded():
    rows = [seg("H", "hot", "above", 2, 100, 150),
            seg("C", "cold", "above", 2, 20, 70)]
    result = model.solve_case(rows, "X", 20)
    assert result["status"] == "FEASIBLE_RESTRICTED_SUPERSTRUCTURE"
    assert result["matches"][0]["duty_kW"] == pytest.approx(100)


def test_input_permutation_does_not_change_feasibility_or_utilities():
    rows = [seg("H", "hot", "above", 2, 100, 150),
            seg("C1", "cold", "above", 2, 20, 45),
            seg("C2", "cold", "above", 2, 20, 45)]
    a = model.solve_case(rows, "X", 20)
    b = model.solve_case(list(reversed(rows)), "X", 20)
    assert a["status"] == b["status"]
    assert a["total_process_heat_recovery_kW"] == pytest.approx(b["total_process_heat_recovery_kW"])
    assert a["minimum_hot_utility_above_pinch_kW"] == pytest.approx(b["minimum_hot_utility_above_pinch_kW"])


def test_stream_split_fractions_and_parent_energy_residuals_are_bounded():
    rows = [seg("H", "hot", "above", 2, 100, 150),
            seg("C1", "cold", "above", 2, 20, 45),
            seg("C2", "cold", "above", 2, 20, 45)]
    result = model.solve_case(rows, "X", 20)
    assert result["max_split_fraction_residual"] <= 1e-8
    assert result["max_parent_energy_balance_residual_kW"] <= 1e-6
    assert result["max_terminal_approach_violation_C"] <= 1e-6


import pytest

def test_infeasibility_diagnostic_identifies_mandatory_segment_sink_capacity_deficit():
    rows = [seg("H", "hot", "above", 2, 0, 100),
            seg("C1", "cold", "above", 2, 0, 10),
            seg("C2", "cold", "above", 2, 90, 100)]
    result = model.solve_case(rows, "X", 20)
    assert result["status"] == "INFEASIBLE"
    diag = next(d for d in result["infeasibility_diagnostics"] if d["segment_id"] == "H:above")
    assert diag["required_duty_kW"] == pytest.approx(200)
    assert diag["compatible_counterpart_capacity_kW"] == pytest.approx(20)
    assert diag["deficit_kW"] == pytest.approx(180)

