import importlib.util
from pathlib import Path
SCRIPT=Path(__file__).resolve().parents[1]/"scripts"/"run_exp21j_cdu_above_pinch_branch_cover_cuts.py"
SPEC=importlib.util.spec_from_file_location("exp21j",SCRIPT)
exp=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(exp)

def test_cover_bound_rounds_up_to_integer_number_of_assignments():
    assert exp.cover_lower_bound(200.0,[80.0,70.0,65.0])==3

def test_cover_bound_uses_largest_incident_edge_capacity():
    assert exp.cover_lower_bound(100.0,[60.0,40.0])==2

def test_cover_bound_handles_no_eligible_edge_as_one_required_assignment():
    assert exp.cover_lower_bound(10.0,[])==1
