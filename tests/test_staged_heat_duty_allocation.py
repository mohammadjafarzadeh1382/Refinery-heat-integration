import importlib.util
from pathlib import Path
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "solve_staged_heat_duty_allocation.py"
SPEC = importlib.util.spec_from_file_location("exp21b", SCRIPT)
model = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(model)

def seg(stream_id, role, zone, cp, low, high):
    return {"case_id":"X","stream_id":stream_id,"segment_id":f"{stream_id}:{zone}",
            "role":role,"zone":zone,"cp":float(cp),"low":float(low),"high":float(high)}

def test_two_stage_serial_train_resolves_sequential_temperature_match():
    rows=[seg("H","hot","above",1,0,100),seg("C_LOW","cold","above",1,0,10),seg("C_HIGH","cold","above",1,10,100)]
    r=model.solve_case(rows,"X",20,stages=2)
    assert r["status"]=="FEASIBLE_STAGED_RESTRICTED_SUPERSTRUCTURE"
    assert r["total_process_heat_recovery_kW"]==pytest.approx(100)
    assert len(r["active_matches"])==2
    assert {m["stage"] for m in r["active_matches"]}=={1,2}
    assert r["max_terminal_gap_violation_C"]<=1e-8
    assert r["max_mandatory_terminal_residual_kW"]<=1e-8

def test_no_stream_segment_has_two_exchangers_in_one_stage():
    rows=[seg("H","hot","above",2,100,150),seg("C1","cold","above",2,20,45),seg("C2","cold","above",2,20,45)]
    r=model.solve_case(rows,"X",20,stages=3)
    assert r["status"]=="FEASIBLE_STAGED_RESTRICTED_SUPERSTRUCTURE"
    for stage in range(1,4):
        for stream in ("H","C1","C2"):
            count=sum(1 for m in r["active_matches"] if m["stage"]==stage and stream in (m["hot_stream_id"],m["cold_stream_id"]))
            assert count<=1

def test_real_zawia_reformer_remains_feasible():
    rows=model.load_segments(Path(__file__).parents[1]/"results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv")
    r=model.solve_case(rows,"ZAWIA_REFORMER_2026",25,stages=3)
    assert r["status"]=="FEASIBLE_STAGED_RESTRICTED_SUPERSTRUCTURE"
    assert r["total_process_heat_recovery_kW"]==pytest.approx(4177.4669,abs=1e-6)
    assert r["max_terminal_gap_violation_C"]<=1e-8
    assert r["max_mandatory_terminal_residual_kW"]<=1e-6

def test_real_cdu_is_infeasible_in_three_stage_no_split_structure():
    rows=model.load_segments(Path(__file__).parents[1]/"results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv")
    r=model.solve_case(rows,"ZAWIYA_CDU_2026",20,stages=3)
    assert r["status"]=="INFEASIBLE_STAGED_RESTRICTED_SUPERSTRUCTURE"
    assert r["candidate_edges"]==20
