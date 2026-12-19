"""Tests for the independent interval-integration cross-check."""
import random

import pytest

from pta import Stream, analyze_streams, load_streams_csv
from scripts.independent_pta_validation import CASES, ROOT, independent_interval_targets, run


def test_all_published_refinery_case_executions_crosscheck():
    result = run()
    assert result["status"] == "PASS"
    assert result["case_count"] == 3
    assert result["execution_count"] == 7
    assert all(row["status"] == "PASS" for row in result["results"])
    assert max(row["max_absolute_difference_kW"] for row in result["results"]) <= 1e-7


def test_independent_algorithm_matches_engine_on_seeded_random_networks():
    rng = random.Random(20261219)
    for case_index in range(100):
        streams = []
        for i in range(rng.randint(2, 18)):
            role = "hot" if rng.random() < 0.5 else "cold"
            low = rng.uniform(10.0, 100.0)
            high = low + rng.uniform(5.0, 180.0)
            cp = rng.uniform(0.05, 250.0)
            if role == "hot":
                streams.append(Stream(f"S{i}", role, high, low, cp))
            else:
                streams.append(Stream(f"S{i}", role, low, high, cp))
        dtmin = rng.choice((0.0, 5.0, 10.0, 15.0, 20.0, 30.0))
        independent = independent_interval_targets(streams, dtmin)
        engine = analyze_streams(streams, dtmin)["targets"]
        assert independent["QHmin_kW"] == pytest.approx(
            engine["minimum_hot_utility_QHmin_kW"], abs=1e-7
        ), f"QH mismatch in seeded case {case_index}"
        assert independent["QCmin_kW"] == pytest.approx(
            engine["minimum_cold_utility_QCmin_kW"], abs=1e-7
        ), f"QC mismatch in seeded case {case_index}"
        assert independent["heat_recovery_kW"] == pytest.approx(
            engine["maximum_process_heat_recovery_kW"], abs=1e-7
        ), f"recovery mismatch in seeded case {case_index}"


def test_source_inputs_are_hash_identified_and_no_data_is_imputed():
    for _, relative_path, _ in CASES:
        streams, metadata = load_streams_csv(ROOT / relative_path)
        assert streams
        assert len(metadata["sha256"]) == 64



def _reference_network():
    return [
        Stream("H1", "hot", 240.0, 120.0, 12.0),
        Stream("H2", "hot", 180.0, 80.0, 8.0),
        Stream("C1", "cold", 40.0, 170.0, 10.0),
        Stream("C2", "cold", 90.0, 210.0, 6.0),
    ]


def _targets(streams, dtmin=20.0):
    return independent_interval_targets(streams, dtmin)


def test_metamorphic_permutation_does_not_change_targets():
    streams = _reference_network()
    baseline = _targets(streams)
    permuted = _targets(list(reversed(streams)))
    for key in ("QHmin_kW", "QCmin_kW", "heat_recovery_kW",
                "total_hot_duty_kW", "total_cold_duty_kW"):
        assert permuted[key] == pytest.approx(baseline[key], abs=1e-9)


def test_metamorphic_uniform_temperature_translation_preserves_utilities():
    streams = _reference_network()
    baseline = _targets(streams)
    shifted = [
        Stream(s.stream_id, s.role, s.supply_temperature_C + 37.5,
               s.target_temperature_C + 37.5, s.CP_kW_per_K)
        for s in streams
    ]
    translated = _targets(shifted)
    for key in ("QHmin_kW", "QCmin_kW", "heat_recovery_kW",
                "total_hot_duty_kW", "total_cold_duty_kW"):
        assert translated[key] == pytest.approx(baseline[key], abs=1e-9)
    assert translated["internal_pinch_shifted_temperatures_C"] == pytest.approx(
        [x + 37.5 for x in baseline["internal_pinch_shifted_temperatures_C"]], abs=1e-9
    )


def test_metamorphic_cp_scaling_scales_all_duties_linearly():
    streams = _reference_network()
    baseline = _targets(streams)
    factor = 3.25
    scaled = [
        Stream(s.stream_id, s.role, s.supply_temperature_C, s.target_temperature_C,
               s.CP_kW_per_K * factor)
        for s in streams
    ]
    result = _targets(scaled)
    for key in ("QHmin_kW", "QCmin_kW", "heat_recovery_kW",
                "total_hot_duty_kW", "total_cold_duty_kW"):
        assert result[key] == pytest.approx(baseline[key] * factor, rel=1e-10, abs=1e-8)


def test_metamorphic_splitting_stream_cp_preserves_targets():
    streams = _reference_network()
    baseline = _targets(streams)
    split = []
    for s in streams:
        split.extend([
            Stream(s.stream_id + "_A", s.role, s.supply_temperature_C,
                   s.target_temperature_C, s.CP_kW_per_K * 0.4),
            Stream(s.stream_id + "_B", s.role, s.supply_temperature_C,
                   s.target_temperature_C, s.CP_kW_per_K * 0.6),
        ])
    result = _targets(split)
    for key in ("QHmin_kW", "QCmin_kW", "heat_recovery_kW",
                "total_hot_duty_kW", "total_cold_duty_kW"):
        assert result[key] == pytest.approx(baseline[key], abs=1e-8)
