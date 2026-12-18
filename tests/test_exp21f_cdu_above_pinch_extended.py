from pathlib import Path
import importlib.util

SCRIPT=Path(__file__).resolve().parents[1]/"scripts"/"run_exp21f_cdu_above_pinch_extended.py"
SPEC=importlib.util.spec_from_file_location("exp21f",SCRIPT)
model=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(model)

def seg(stream,role,zone,cp,low,high):
    return {"case_id":model.CASE_ID,"stream_id":stream,"segment_id":f"{stream}:{zone}",
            "role":role,"zone":zone,"parent_cp":float(cp),"low":float(low),"high":float(high)}

def test_exp21f_isolates_above_zone_and_preserves_solver_classification():
    rows=[
      seg("HA","hot","above",1,100,200),
      seg("CA","cold","above",1,100,200),
      seg("HB","hot","below",1,0,100),
      seg("CB","cold","below",1,0,100),
    ]
    r=model.run(rows,branches=2,stages=2,time_limit=10)
    assert r["zone"]=="above"
    assert r["parent_segments"]==2
    assert r["branch_segments"]==4
    assert r["status"]=="FEASIBLE"
    assert r["baseline_comparison"]["baseline_status"]=="NOT_SOLVED"

def test_exp21f_rejects_missing_above_zone():
    try:
        model.run([seg("HB","hot","below",1,0,100)],time_limit=5)
    except ValueError as exc:
        assert "above-pinch" in str(exc)
    else:
        raise AssertionError("Missing above-pinch inputs must be rejected")
