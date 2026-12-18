import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "evaluate_single_exchanger_bounds.py"
SPEC = importlib.util.spec_from_file_location("single_exchanger_bounds", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


def row(stream_id, role, cp, low, high, pinch=0):
    return {
        "case_id": "X", "stream_id": stream_id, "role": role,
        "CP_kW_per_K": str(cp), "shifted_low_C": str(low),
        "shifted_high_C": str(high), "pinch_shifted_C": str(pinch),
    }


def test_nonoverlapping_shifted_ranges_can_still_have_feasible_pair_bound():
    rows = [row("H1", "hot", 2, 100, 150), row("C1", "cold", 3, 20, 70)]
    result = module.pairwise_bounds(rows)
    assert len(result) == 1
    assert result[0]["shifted_overlap_width_K"] == 0
    assert result[0]["single_exchanger_Qmax_kW"] == 100
    assert result[0]["status"] == "PAIRWISE_UPPER_BOUND_NOT_NETWORK_ALLOCATION"


def test_terminal_headroom_limits_pairwise_duty():
    rows = [row("H1", "hot", 2, 0, 100), row("C1", "cold", 3, 20, 90)]
    result = module.pairwise_bounds(rows)
    assert len(result) == 1
    assert result[0]["terminal_headroom_K"] == 80
    assert result[0]["terminal_hot_duty_bound_kW"] == 160
    assert result[0]["single_exchanger_Qmax_kW"] == 160


def test_cross_pinch_pairs_are_not_generated():
    rows = [
        row("H1", "hot", 2, 0, 100, 50),
        row("C1", "cold", 3, 0, 100, 50),
    ]
    result = module.pairwise_bounds(rows)
    assert all(r["zone"] in {"above", "below"} for r in result)
    assert all(not (r["hot_stream_id"] == "H1" and r["cold_stream_id"] == "C1"
                    and r["zone"] not in {"above", "below"}) for r in result)


def test_duty_bound_never_exceeds_either_stream_segment_availability():
    rows = [row("H1", "hot", 2, 80, 120), row("C1", "cold", 4, 20, 100)]
    result = module.pairwise_bounds(rows)
    assert len(result) == 1
    assert result[0]["single_exchanger_Qmax_kW"] <= result[0]["hot_available_duty_kW"]
    assert result[0]["single_exchanger_Qmax_kW"] <= result[0]["cold_available_duty_kW"]


def test_cold_terminal_constraint_can_be_binding():
    rows = [row("H1", "hot", 10, 0, 100), row("C1", "cold", 1.5, 0, 90)]
    result = module.pairwise_bounds(rows)
    assert len(result) == 1
    assert result[0]["terminal_cold_duty_bound_kW"] == 150
    assert result[0]["single_exchanger_Qmax_kW"] == 135
