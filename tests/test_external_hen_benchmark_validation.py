import pytest

from scripts.external_hen_benchmark_validation import run


def test_tjoe_linnhoff_modified_case1_reproduces_published_utility_targets():
    report = run()
    assert report["status"] == "PASS"
    assert report["stream_count"] == 5
    assert report["delta_T_min_C"] == 19.0
    assert report["independently_reproduced_targets_kW"]["QHmin_kW"] == pytest.approx(12410.1, abs=1e-7)
    assert report["independently_reproduced_targets_kW"]["QCmin_kW"] == pytest.approx(10323.3, abs=1e-7)
    assert report["absolute_differences_kW"]["QHmin"] <= 1.0
    assert report["absolute_differences_kW"]["QCmin"] <= 1.0
    assert len(report["input_sha256"]) == 64
