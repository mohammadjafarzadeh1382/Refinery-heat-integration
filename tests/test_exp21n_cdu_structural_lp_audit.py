from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import run_exp21n_cdu_structural_lp_audit as exp


def test_exp21n_cover_cuts_add_exactly_fifteen_rows_without_new_variables():
    base = exp.dimensions(exp.capture_model(False))
    strengthened = exp.dimensions(exp.capture_model(True))

    assert base["variables_total"] == 1830
    assert base["variables_binary"] == 810
    assert base["constraint_rows"] == 2858

    assert strengthened["variables_total"] == base["variables_total"]
    assert strengthened["variables_binary"] == base["variables_binary"]
    assert strengthened["constraint_rows"] == 2873
    assert strengthened["constraint_rows"] - base["constraint_rows"] == 15


def test_exp21n_cover_cuts_add_valid_sparse_rows():
    base = exp.dimensions(exp.capture_model(False))
    strengthened = exp.dimensions(exp.capture_model(True))

    assert strengthened["matrix_nonzeros"] > base["matrix_nonzeros"]
    assert strengthened["matrix_density"] < 0.01
