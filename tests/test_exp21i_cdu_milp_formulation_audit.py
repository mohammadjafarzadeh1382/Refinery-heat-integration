import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "run_exp21i_cdu_milp_formulation_audit.py"
SPEC = importlib.util.spec_from_file_location("exp21i", SCRIPT)
audit = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(audit)


def test_big_m_covers_worst_inactive_terminal_gap_tightly():
    hot = {"cp": 2.0, "low": 10.0, "high": 100.0}
    cold = {"cp": 3.0, "low": 20.0, "high": 80.0}
    qmax, big_m = audit.edge_bounds(hot, cold)
    assert big_m == 70.0
    assert qmax > 0.0
    # The most negative bounded terminal gap is hot.low - cold.high = -M.
    assert hot["low"] - cold["high"] == -big_m


def test_qmax_does_not_exceed_any_stream_or_temperature_headroom():
    hot = {"cp": 2.0, "low": 10.0, "high": 100.0}
    cold = {"cp": 3.0, "low": 20.0, "high": 80.0}
    qmax, _ = audit.edge_bounds(hot, cold)
    headroom = hot["high"] - cold["low"]
    assert qmax <= hot["cp"] * (hot["high"] - hot["low"])
    assert qmax <= cold["cp"] * (cold["high"] - cold["low"])
    assert qmax <= hot["cp"] * headroom
    assert qmax <= cold["cp"] * headroom
