import pytest

from nynas_pta_benchmark import load_nynas_segments, run_nynas_pta


def _reference_sweep(segments, dt):
    half = dt / 2.0
    sensible, events, bounds = [], {}, set()
    hot_total = cold_total = 0.0
    for segment in segments:
        if segment.role == "hot":
            hot_total += segment.duty_kW
        else:
            cold_total += segment.duty_kW
        if segment.isothermal:
            temperature = segment.supply_temperature_C + (half if segment.role == "cold" else -half)
            events[temperature] = events.get(temperature, 0.0) + (
                segment.duty_kW if segment.role == "hot" else -segment.duty_kW
            )
            bounds.add(temperature)
        else:
            cp = segment.duty_kW / abs(segment.target_temperature_C - segment.supply_temperature_C)
            if segment.role == "hot":
                high, low = segment.supply_temperature_C-half, segment.target_temperature_C-half
            else:
                high, low = segment.target_temperature_C+half, segment.supply_temperature_C+half
            sensible.append((segment, high, low, cp))
            bounds.update((high, low))
    running = 0.0
    levels = [0.0]
    ordered = sorted(bounds, reverse=True)
    for index, temperature in enumerate(ordered):
        running += events.get(temperature, 0.0)
        levels.append(running)
        if index + 1 < len(ordered):
            lower = ordered[index+1]
            midpoint = (temperature + lower) / 2.0
            cp_hot = sum(cp for seg, hi, lo, cp in sensible if seg.role == "hot" and lo < midpoint < hi)
            cp_cold = sum(cp for seg, hi, lo, cp in sensible if seg.role == "cold" and lo < midpoint < hi)
            running += (cp_hot - cp_cold) * (temperature-lower)
            levels.append(running)
    qh = max(0.0, -min(levels))
    return qh, running + qh, hot_total, cold_total


def test_full_nynas_22_segment_table_matches_independent_cascade_oracle():
    segments, audit, digest = load_nynas_segments()
    assert len(segments) == 22
    assert len(digest) == 64
    expected = _reference_sweep(segments, 10.0)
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
