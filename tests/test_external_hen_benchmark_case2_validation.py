import pytest

from scripts.external_hen_benchmark_case2_validation import run


def test_xu_2022_case2_reproduces_published_utility_targets():
    report = run()
    assert report["status"] == "PASS"
    assert report["stream_count"] == 6
    assert report["delta_T_min_C"] == 10.0
    assert report["independently_reproduced_targets_kW"]["QHmin_kW"] == pytest.approx(10956.8, abs=1e-7)
    assert report["independently_reproduced_targets_kW"]["QCmin_kW"] == pytest.approx(0.0, abs=1e-7)
    assert report["absolute_differences_kW"]["QHmin"] <= 2.0
    assert report["absolute_differences_kW"]["QCmin"] <= 2.0
    assert len(report["input_sha256"]) == 64
