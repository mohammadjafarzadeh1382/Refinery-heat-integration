from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "run_exp21e_cdu_pinch_zone.py"
SPEC = importlib.util.spec_from_file_location("exp21e", SCRIPT)
model = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(model)


def seg(stream, role, zone, cp, low, high):
    return {"case_id": model.CASE_ID, "stream_id": stream,
            "segment_id": f"{stream}:{zone}", "role": role, "zone": zone,
            "parent_cp": float(cp), "low": float(low), "high": float(high)}


def test_above_and_below_subproblems_are_separated_and_feasible():
    rows = [
        seg("HA", "hot", "above", 1, 100, 200),
        seg("CA", "cold", "above", 1, 100, 200),
        seg("HB", "hot", "below", 1, 0, 100),
        seg("CB", "cold", "below", 1, 0, 100),
    ]
    results = model.solve_zone_subproblems(rows, branches=2, stages=2, time_limit=10)
    assert [r["zone"] for r in results] == ["above", "below"]
    assert [r["status"] for r in results] == ["FEASIBLE", "FEASIBLE"]
    assert all(r["candidate_branch_edges"] > 0 for r in results)
    assert all(r["max_branch_energy_residual_kW"] <= 1e-7 for r in results)


def test_missing_zone_is_rejected_instead_of_silently_combined():
    rows = [seg("HA", "hot", "above", 1, 100, 200),
            seg("CA", "cold", "above", 1, 100, 200)]
    try:
        model.solve_zone_subproblems(rows, branches=2, stages=2, time_limit=10)
    except ValueError as exc:
        assert "below" in str(exc)
    else:
        raise AssertionError("Missing pinch zone must be explicit")
