"""Independent published numerical benchmarks for the PTA engine.

Sources:
- NPTEL, Tutorial-02: Problem Table Analysis, Problem 1, Tables 1 and 4.
- Cornell Process Design, Pinch analysis, Example problem (Towler & Sinnott stream data).
These are educational numerical benchmarks, not refinery validation datasets.
"""
import pytest

from pta import Stream, analyze_streams


def test_nptel_problem_table_tutorial_problem_1():
    # NPTEL Tutorial-02, Problem 1, Table 1; ΔTmin=10 °C.
    streams = [
        Stream("C1", "cold", 10, 45, 120),
        Stream("H1", "hot", 45, 15, 110),
        Stream("C2", "cold", 50, 85, 5),
        Stream("H2", "hot", 85, 15, 5),
        Stream("C3", "cold", 10, 75, 25),
        Stream("C4", "cold", 45, 80, 20),
        Stream("H3", "hot", 40, 10, 120),
    ]
    result = analyze_streams(streams, 10, case_id="NPTEL_TUTORIAL_02_PROBLEM_1")
    targets = result["targets"]
    assert targets["minimum_hot_utility_QHmin_kW"] == pytest.approx(3025.0, abs=1e-8)
    assert targets["minimum_cold_utility_QCmin_kW"] == pytest.approx(3575.0, abs=1e-8)
    assert result["pinch"]["pinch_points"] == [{
        "shifted_temperature_C": 35.0,
        "hot_actual_temperature_C": 40.0,
        "cold_actual_temperature_C": 30.0,
    }]


def test_cornell_process_design_towler_sinnott_example():
    # Cornell Process Design example, attributed to Towler & Sinnott; ΔTmin=20 °C.
    streams = [
        Stream("H1", "hot", 180, 40, 40.0),
        Stream("H2", "hot", 150, 60, 30.0),
        Stream("C1", "cold", 30, 180, 60.0),
        Stream("C2", "cold", 80, 160, 20.0),
    ]
    result = analyze_streams(streams, 20, case_id="CORNELL_TOWLER_SINNOTT_EXAMPLE")
    targets = result["targets"]
    assert targets["minimum_hot_utility_QHmin_kW"] == pytest.approx(2900.0, abs=1e-8)
    assert targets["minimum_cold_utility_QCmin_kW"] == pytest.approx(600.0, abs=1e-8)
    assert result["pinch"]["pinch_points"] == [{
        "shifted_temperature_C": 90.0,
        "hot_actual_temperature_C": 100.0,
        "cold_actual_temperature_C": 80.0,
    }]
