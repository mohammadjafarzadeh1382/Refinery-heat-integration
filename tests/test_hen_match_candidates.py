import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "screen_hen_match_candidates.py"
SPEC = importlib.util.spec_from_file_location("hen_candidates", SCRIPT)
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


def test_candidates_are_same_zone_only_and_require_positive_overlap():
    rows = [
        {"case_id": "X", "stream_id": "H1", "role": "hot", "CP_kW_per_K": "2",
         "shifted_low_C": "0", "shifted_high_C": "100", "pinch_shifted_C": "50"},
        {"case_id": "X", "stream_id": "C1", "role": "cold", "CP_kW_per_K": "3",
         "shifted_low_C": "20", "shifted_high_C": "80", "pinch_shifted_C": "50"},
        {"case_id": "X", "stream_id": "C2", "role": "cold", "CP_kW_per_K": "1",
         "shifted_low_C": "110", "shifted_high_C": "120", "pinch_shifted_C": "50"},
    ]
    result = module.candidates(rows)
    pairs = {(r["zone"], r["hot_stream_id"], r["cold_stream_id"]) for r in result}
    assert pairs == {
        ("above", "H1", "C1"),
        ("below", "H1", "C1"),
    }
    assert all(r["screen_status"] == "CANDIDATE_ONLY_NOT_MATCH_ALLOCATION" for r in result)
    assert all(r["overlap_width_K"] > 0 for r in result)


def test_csv_numeric_serialization_is_canonical():
    assert module._csv_value(75.0) == "75"
    assert module._csv_value(19.4621) == "19.4621"
    assert module._csv_value("H-1") == "H-1"


def test_candidate_csv_uses_stable_lf_bytes(tmp_path):
    row = {"case_id": "X", "zone": "above", "overlap_width_K": 75.0}
    target = tmp_path / "candidates.csv"
    module.write_candidates([row], target)
    raw = target.read_bytes()
    assert b"75\\n" in raw
    assert b"\\r\\n" not in raw
