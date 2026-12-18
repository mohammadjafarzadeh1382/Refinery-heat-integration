import importlib.util
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "run_exp21d_cdu_stage_depth.py"
SPEC = importlib.util.spec_from_file_location("exp21d", SCRIPT)
model = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(model)


def test_cdu_pass_lower_bound_does_not_explain_five_stage_infeasibility():
    root = Path(__file__).resolve().parents[1]
    segments = model.load_segments(
        root / "results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv"
    )
    five = model.above_pinch_pass_lower_bound(
        segments, "ZAWIYA_CDU_2026", branches=3, stages=5
    )
    nine = model.above_pinch_pass_lower_bound(
        segments, "ZAWIYA_CDU_2026", branches=3, stages=9
    )
    assert five["minimum_required_exchanger_passes"] == 24
    assert five["available_cold_branch_stage_slots"] == 30
    assert five["slot_bound_infeasibility_at_tested_depth"] is False
    assert five["minimum_stages_from_slot_bound"] == 4
    assert nine["available_cold_branch_stage_slots"] == 54
    assert nine["slot_bound_infeasibility_at_tested_depth"] is False
    assert sum(x["minimum_exchanger_passes"] for x in nine["details"]) == 24


def test_cdu_pass_lower_bound_has_fifteen_mandatory_hot_branches():
    root = Path(__file__).resolve().parents[1]
    segments = model.load_segments(
        root / "results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv"
    )
    result = model.above_pinch_pass_lower_bound(
        segments, "ZAWIYA_CDU_2026", branches=3, stages=9
    )
    assert result["mandatory_above_pinch_hot_branches"] == 15
    assert result["above_pinch_cold_branches"] == 6
