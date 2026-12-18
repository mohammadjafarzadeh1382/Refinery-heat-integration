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

def test_incident_edges_match_stable_branch_ids_not_object_identity():
    segment_for_report={"branch_id":"H1"}
    segment_for_edges={"branch_id":"H1"}
    other_hot={"branch_id":"H2"}
    cold={"branch_id":"C1"}
    assert segment_for_report is not segment_for_edges
    edges=[(segment_for_edges,cold,75.0),(other_hot,cold,20.0)]
    assert exp.incident_qmax_for_branch(segment_for_report,edges)==[75.0]

def test_incident_edge_list_is_empty_only_when_branch_id_is_absent():
    segment={"branch_id":"H3"}
    edges=[({"branch_id":"H1"},{"branch_id":"C1"},75.0)]
    assert exp.incident_qmax_for_branch(segment,edges)==[]
