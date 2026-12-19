from pathlib import Path

import pytest

from nynas_pta_benchmark import load_nynas_segments, run_nynas_pta
from test_pta_segments import _independent_reference


def test_full_nynas_22_segment_table_matches_independent_cascade_oracle():
    segments, audit, digest = load_nynas_segments()
    assert len(segments) == 22
    assert len(digest) == 64
    expected = _independent_reference(segments, 10.0)
    result = run_nynas_pta(10.0)
    targets = result["targets"]
    assert targets["minimum_hot_utility_QHmin_kW"] == pytest.approx(expected[0], abs=1e-8)
    assert targets["minimum_cold_utility_QCmin_kW"] == pytest.approx(expected[1], abs=1e-8)
    assert targets["total_hot_enthalpy_kW"] == pytest.approx(expected[2], abs=1e-8)
    assert targets["total_cold_enthalpy_kW"] == pytest.approx(expected[3], abs=1e-8)
    assert targets["energy_identity_residual_kW"] == pytest.approx(0.0, abs=1e-7)
    assert result["counts"]["isothermal_segment_count"] == 0


def test_nynas_source_label_conflict_and_phase_change_proxies_remain_visible():
    result = run_nynas_pta()
    audit = result["source_audit"]
    assert audit["source_row_count"] == 22
    assert audit["source_label_conflicts"] == ["9"]
    assert audit["phase_change_proxy_segments"] == ["5B", "10B", "11B"]
    assert "not an exact isothermal" in result["interpretation_limits"][3]


def test_nynas_full_table_source_hash_is_stable_and_declared():
    _, _, digest = load_nynas_segments()
    assert digest == run_nynas_pta()["input"]["source_sha256"]
