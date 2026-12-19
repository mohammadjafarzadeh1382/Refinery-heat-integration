import math

import pytest

from pta import Stream, analyze_streams
from pta_segments import EnthalpySegment, SegmentInputError, analyze_enthalpy_segments


def _independent_reference(segments, dt):
    """Small test oracle: explicit event/interval sweep, independent of engine output."""
    half = dt / 2
    sensible, events, bounds = [], {}, set()
    hot_total = cold_total = 0.0
    for s in segments:
        if s.role == "hot":
            hot_total += s.duty_kW
        else:
            cold_total += s.duty_kW
        if s.isothermal:
            t = s.supply_temperature_C + (half if s.role == "cold" else -half)
            events[t] = events.get(t, 0.0) + (s.duty_kW if s.role == "hot" else -s.duty_kW)
            bounds.add(t)
        else:
            cp = s.duty_kW / abs(s.target_temperature_C - s.supply_temperature_C)
            hi, lo = ((s.supply_temperature_C-half, s.target_temperature_C-half)
                      if s.role == "hot" else
                      (s.target_temperature_C+half, s.supply_temperature_C+half))
            sensible.append((s, hi, lo, cp))
            bounds.update((hi, lo))
    levels = [0.0]
    running = 0.0
    ordered = sorted(bounds, reverse=True)
    for i, t in enumerate(ordered):
        running += events.get(t, 0.0)
        levels.append(running)
        if i + 1 < len(ordered):
            low = ordered[i+1]
            mid = (t + low) / 2
            cp_h = sum(cp for s, hi, lo, cp in sensible if s.role == "hot" and lo < mid < hi)
            cp_c = sum(cp for s, hi, lo, cp in sensible if s.role == "cold" and lo < mid < hi)
            running += (cp_h - cp_c) * (t-low)
            levels.append(running)
    qh = max(0.0, -min(levels))
    qc = running + qh
    return qh, qc, hot_total, cold_total


def test_sensible_segments_match_legacy_pta_api():
    streams = [
        Stream("H1", "hot", 200, 100, 2),
        Stream("C1", "cold", 150, 250, 2),
        Stream("H2", "hot", 320, 120, 1.2),
    ]
    segments = [
        EnthalpySegment(s.stream_id, s.role, s.supply_temperature_C, s.target_temperature_C, s.duty_kW)
        for s in streams
    ]
    legacy = analyze_streams(streams, 20)["targets"]
    modern = analyze_enthalpy_segments(segments, 20)["targets"]
    assert modern["minimum_hot_utility_QHmin_kW"] == pytest.approx(legacy["minimum_hot_utility_QHmin_kW"])
    assert modern["minimum_cold_utility_QCmin_kW"] == pytest.approx(legacy["minimum_cold_utility_QCmin_kW"])
    assert modern["maximum_process_heat_recovery_kW"] == pytest.approx(legacy["maximum_process_heat_recovery_kW"])


def test_native_isothermal_steam_latent_segment_closes_enthalpy_balance():
    segments = [
        EnthalpySegment("BFW_SENSIBLE", "cold", 107, 180, 1923.0, "utility", "9_barg_steam"),
        EnthalpySegment("STEAM_LATENT", "cold", 180, 180, 12347.0, "utility", "9_barg_steam"),
    ]
    result = analyze_enthalpy_segments(segments, 10, case_id="NRCan-9barg-steam")
    targets = result["targets"]
    assert result["counts"]["isothermal_segment_count"] == 1
    assert result["counts"]["utility_segment_count"] == 2
    assert targets["total_cold_enthalpy_kW"] == pytest.approx(14270.0)
    assert targets["minimum_hot_utility_QHmin_kW"] == pytest.approx(14270.0)
    assert targets["minimum_cold_utility_QCmin_kW"] == pytest.approx(0.0)
    assert targets["energy_identity_residual_kW"] == pytest.approx(0.0, abs=1e-8)
    assert result["segments"][1]["effective_cp_kW_per_K"] is None


def test_mixed_sensible_and_isothermal_segments_match_independent_oracle():
    segments = [
        EnthalpySegment("H_SENS", "hot", 220, 180, 800.0),
        EnthalpySegment("H_LATENT", "hot", 180, 180, 200.0),
        EnthalpySegment("C_LATENT", "cold", 180, 180, 1000.0),
    ]
    expected = _independent_reference(segments, 20)
    result = analyze_enthalpy_segments(segments, 20)
    targets = result["targets"]
    assert targets["minimum_hot_utility_QHmin_kW"] == pytest.approx(expected[0])
    assert targets["minimum_cold_utility_QCmin_kW"] == pytest.approx(expected[1])
    assert targets["total_hot_enthalpy_kW"] == pytest.approx(expected[2])
    assert targets["total_cold_enthalpy_kW"] == pytest.approx(expected[3])
    assert targets["energy_identity_residual_kW"] == pytest.approx(0.0, abs=1e-8)
    assert targets["minimum_hot_utility_QHmin_kW"] == pytest.approx(600.0)
    assert targets["minimum_cold_utility_QCmin_kW"] == pytest.approx(600.0)
    assert targets["maximum_process_heat_recovery_kW"] == pytest.approx(400.0)


def test_zero_approach_isothermal_hot_and_cold_events_at_same_temperature():
    segments = [
        EnthalpySegment("HOT_LATENT", "hot", 100, 100, 50.0),
        EnthalpySegment("COLD_LATENT", "cold", 100, 100, 50.0),
    ]
    result = analyze_enthalpy_segments(segments, 0)
    assert result["targets"]["minimum_hot_utility_QHmin_kW"] == pytest.approx(50.0)
    assert result["targets"]["minimum_cold_utility_QCmin_kW"] == pytest.approx(50.0)


def test_invalid_segment_direction_and_duplicate_ids_are_rejected():
    with pytest.raises(SegmentInputError):
        EnthalpySegment("BAD", "hot", 100, 110, 20)
    with pytest.raises(SegmentInputError):
        analyze_enthalpy_segments([
            EnthalpySegment("DUP", "hot", 100, 50, 20),
            EnthalpySegment("DUP", "cold", 10, 60, 20),
        ], 10)
    with pytest.raises(SegmentInputError):
        analyze_enthalpy_segments([], -1)
