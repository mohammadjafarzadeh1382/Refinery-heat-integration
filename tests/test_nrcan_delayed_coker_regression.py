"""Regression tests for the source-audited NRCan delayed-coker example."""
import pytest

from nrcan_benchmark import run_nrcan_regression


def test_nrcan_published_table_arithmetic_and_segmented_steam():
    result = run_nrcan_regression()
    assert result["status"] == "PASS"
    assert result["table_1"]["equipment_service_rows"] == 18
    assert result["table_1"]["existing_hot_utility_MW"] == pytest.approx(42.66)
    assert result["table_1"]["existing_cold_utility_MW"] == pytest.approx(69.04)
    assert result["table_4"]["target_cold_utility_MW"] == pytest.approx(65.89)
    assert result["table_5"]["steam_cross_pinch_MW"] == pytest.approx(8.88)
    assert result["table_5"]["air_cooling_cross_pinch_MW"] == pytest.approx(10.58)
    assert result["table_6"]["selected_project_duty_MW"] == pytest.approx(9.57)
    assert result["table_6"]["annual_credit_CAN"] == pytest.approx(1_293_000)
    assert result["table_6"]["investment_CAN"] == pytest.approx(1_640_000)
    steam = result["segmented_steam"]
    assert steam["BFW_sensible_preheat_MW"] + steam["latent_heat_MW"] == pytest.approx(14.27)
    assert steam["BFW_sensible_preheat_MW"] == pytest.approx(1.923, abs=0.01)


def test_nrcan_e2_pair_runs_through_pta_without_utility_demand():
    result = run_nrcan_regression()
    pair = result["pta_E2_local_pair"]
    assert pair["delta_T_min_C"] == 30.0
    assert pair["QHmin_kW"] == pytest.approx(0.0, abs=1e-6)
    assert pair["QCmin_kW"] == pytest.approx(0.0, abs=1e-6)
    assert pair["heat_recovery_kW"] == pytest.approx(7850.0, abs=1e-6)
    assert "not measured" in pair["CP_basis"]


def test_nrcan_benchmark_is_not_mislabeled_as_a_single_refinery():
    result = run_nrcan_regression()
    assert "amalgamation of four" in result["source_provenance"]
    assert "not a whole-network PTA reproduction" in result["scope"]
