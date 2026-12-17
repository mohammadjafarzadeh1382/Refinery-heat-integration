import csv
import math
from pathlib import Path

import pytest

from pta import PTAInputError, Stream, analyze_streams, load_streams_csv


def test_hand_calculated_two_stream_case_targets_and_pinch_zone():
    # Hot: 200 -> 100, CP=2; Cold: 150 -> 250, CP=2; DTmin=20.
    # Only the 30 K shifted overlap can be recovered: 2*30=60 kW.
    # Remaining 140 kW on each side is supplied/rejected by utilities.
    streams = [
        Stream("H1", "hot", 200, 100, 2),
        Stream("C1", "cold", 150, 250, 2),
    ]
    result = analyze_streams(streams, 20, case_id="analytic-two-stream")
    targets = result["targets"]
    assert targets["total_hot_process_duty_kW"] == pytest.approx(200)
    assert targets["total_cold_process_duty_kW"] == pytest.approx(200)
    assert targets["minimum_hot_utility_QHmin_kW"] == pytest.approx(140)
    assert targets["minimum_cold_utility_QCmin_kW"] == pytest.approx(140)
    assert targets["maximum_process_heat_recovery_kW"] == pytest.approx(60)
    assert targets["energy_identity_residual_kW"] == pytest.approx(0, abs=1e-10)
    assert targets["adjusted_cascade_nonnegative"] is True
    assert result["pinch"]["pinch_zones"] == [{
        "shifted_high_C": 190.0, "shifted_low_C": 160.0,
        "hot_actual_high_C": 200.0, "hot_actual_low_C": 170.0,
        "cold_actual_high_C": 180.0, "cold_actual_low_C": 150.0,
    }]


def test_single_hot_stream_requires_cooling_utility_only():
    result = analyze_streams([Stream("H", "hot", 100, 50, 2)], 10)
    assert result["targets"]["minimum_hot_utility_QHmin_kW"] == pytest.approx(0)
    assert result["targets"]["minimum_cold_utility_QCmin_kW"] == pytest.approx(100)
    assert result["targets"]["maximum_process_heat_recovery_kW"] == pytest.approx(0)
    assert result["pinch"]["pinch_points"] == []


def test_single_cold_stream_requires_hot_utility_only():
    result = analyze_streams([Stream("C", "cold", 10, 60, 2)], 10)
    assert result["targets"]["minimum_hot_utility_QHmin_kW"] == pytest.approx(100)
    assert result["targets"]["minimum_cold_utility_QCmin_kW"] == pytest.approx(0)
    assert result["targets"]["maximum_process_heat_recovery_kW"] == pytest.approx(0)


def test_empty_and_zero_duty_inputs_are_safe():
    empty = analyze_streams([], 10)
    assert empty["counts"]["interval_count"] == 0
    assert empty["targets"]["minimum_hot_utility_QHmin_kW"] == 0
    zero = analyze_streams([Stream("H0", "hot", 100, 100, 5)], 10)
    assert zero["targets"]["total_hot_process_duty_kW"] == 0
    assert zero["targets"]["minimum_cold_utility_QCmin_kW"] == 0


def test_stream_order_invariance():
    rows = [
        Stream("H1", "hot", 320, 120, 3.2),
        Stream("H2", "hot", 240, 80, 1.1),
        Stream("C1", "cold", 30, 210, 2.4),
        Stream("C2", "cold", 90, 260, 1.7),
    ]
    forward = analyze_streams(rows, 15)
    reverse = analyze_streams(list(reversed(rows)), 15)
    for field in ("minimum_hot_utility_QHmin_kW", "minimum_cold_utility_QCmin_kW",
                  "maximum_process_heat_recovery_kW"):
        assert forward["targets"][field] == pytest.approx(reverse["targets"][field], abs=1e-9)
    assert forward["intervals"] == reverse["intervals"]


def test_splitting_a_stream_at_an_intermediate_temperature_preserves_targets():
    unsplit = [Stream("H", "hot", 200, 100, 2), Stream("C", "cold", 150, 250, 2)]
    split = [Stream("H-a", "hot", 200, 150, 2), Stream("H-b", "hot", 150, 100, 2),
             Stream("C", "cold", 150, 250, 2)]
    a = analyze_streams(unsplit, 20)
    b = analyze_streams(split, 20)
    for field in ("minimum_hot_utility_QHmin_kW", "minimum_cold_utility_QCmin_kW",
                  "maximum_process_heat_recovery_kW"):
        assert a["targets"][field] == pytest.approx(b["targets"][field], abs=1e-9)


def test_terminal_zero_cascade_is_not_misreported_as_pinch():
    # Balanced streams with a 40 C approach: cascade closes at its terminal
    # boundary, but the specified DTmin=20 C is not active anywhere.
    streams = [Stream("H", "hot", 180, 60, 2), Stream("C", "cold", 20, 140, 2)]
    result = analyze_streams(streams, 20)
    assert result["targets"]["minimum_hot_utility_QHmin_kW"] == pytest.approx(0)
    assert result["targets"]["minimum_cold_utility_QCmin_kW"] == pytest.approx(0)
    assert result["pinch"]["pinch_points"] == []
    assert result["pinch"]["pinch_zones"] == []


def test_capacity_scaling_scales_duties_but_not_pinch_temperatures():
    base = [Stream("H1", "hot", 200, 100, 2), Stream("C1", "cold", 150, 250, 2)]
    scaled = [Stream(x.stream_id, x.role, x.supply_temperature_C, x.target_temperature_C,
                     x.CP_kW_per_K * 7.5) for x in base]
    a = analyze_streams(base, 20)
    b = analyze_streams(scaled, 20)
    assert b["targets"]["minimum_hot_utility_QHmin_kW"] == pytest.approx(7.5 * a["targets"]["minimum_hot_utility_QHmin_kW"])
    assert b["targets"]["minimum_cold_utility_QCmin_kW"] == pytest.approx(7.5 * a["targets"]["minimum_cold_utility_QCmin_kW"])
    assert b["pinch"]["pinch_zones"] == a["pinch"]["pinch_zones"]


def test_invalid_stream_direction_negative_cp_and_duplicate_ids_fail():
    with pytest.raises(PTAInputError):
        Stream("H", "hot", 50, 100, 1)
    with pytest.raises(PTAInputError):
        Stream("H", "hot", 100, 50, -1)
    with pytest.raises(PTAInputError):
        analyze_streams([Stream("H", "hot", 100, 50, 1), Stream("H", "hot", 90, 40, 1)], 10)


def test_negative_dtmin_fails():
    with pytest.raises(PTAInputError):
        analyze_streams([], -1)


def test_csv_alias_mapping_and_sha256(tmp_path: Path):
    file = tmp_path / "input.csv"
    file.write_text(
        "stream_id,stream_type,supply_temperature_C,target_temperature_C,heat_capacity_flow_kW_per_K\n"
        "H1,hot,100,50,2\nC1,cold,10,60,2\n", encoding="utf-8"
    )
    streams, meta = load_streams_csv(file)
    assert len(streams) == 2
    assert meta["sha256"] and len(meta["sha256"]) == 64
    result = analyze_streams(streams, 10, input_metadata=meta)
    assert result["input"]["sha256"] == meta["sha256"]


def test_csv_missing_cp_is_rejected_without_imputation(tmp_path: Path):
    file = tmp_path / "bad.csv"
    file.write_text(
        "stream_id,stream_type,supply_temperature_C,target_temperature_C,FCP_kW_per_K\n"
        "H1,hot,100,50,\n", encoding="utf-8"
    )
    with pytest.raises(PTAInputError, match="no imputation"):
        load_streams_csv(file)
