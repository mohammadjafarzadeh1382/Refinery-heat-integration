# EXP-21L — independent SCIP backend for the CDU above-pinch MILP

**Date:** 2026-12-18  
**Parent experiment:** EXP-21K  
**Case:** Zawiya CDU 2026, above pinch  
**Superstructure:** fixed 3-way equal-CP split, 9 serial stages, 90 candidate branch edges  
**Objective:** minimize active exchanger-stage assignments

## Research question

Does a second MILP backend (SCIP) find a primal incumbent or prove optimality for the same above-pinch formulation that timed out under SciPy/HiGHS in EXP-21K?

## Controlled comparison

EXP-21L calls the same model-construction function, with the same physical constraints, branch data, bounds, 15 mandatory-branch cover cuts, 14 branch-permutation symmetry constraints and active-match objective. Only the optimization backend changes. The implementation converts the exact sparse linear constraint matrix and variable bounds to PySCIPOpt/SCIP; it does not reconstruct or relax the physical model.

- EXP-21K: SciPy/HiGHS, 300 s, no primal solution.
- EXP-21L: PySCIPOpt/SCIP, 300 s initial limit; a finite incumbent is FEASIBLE but not optimal, and a timeout without an incumbent is NOT_SOLVED.
- Solver-proven infeasibility applies only to this declared superstructure, not to all possible CDU networks.

## Verification

A small analytical toy network is solved with SCIP and checked for:
- same integer objective and active assignment count;
- both terminal approaches;
- branch energy balances;
- parent enthalpy recombination;
- cover-cut and symmetry-constraint counts.

The full CDU result is archived separately. The output must include solver status, primal availability, optimality flag, objective, schedule and residuals when available. Missing primal values must remain null; they must never be represented as zero.

## Interpretation limits

- A feasible solution establishes feasibility only for the fixed equal-split, staged, above-pinch superstructure.
- A SCIP timeout is NOT_SOLVED, not infeasibility.
- A solver-proven infeasibility does not establish that no CDU HEN exists.
- This remains a published-table computational case, not an independent raw-historian or plant validation.
- SCIP is an independent solver backend, not an independent physical model or independent data source.

## Reproducibility

- Runner: `scripts/run_exp21l_cdu_above_pinch_scip.py`
- Tests: `tests/test_exp21l_cdu_above_pinch_scip.py`
- Output: `results/hen-screening/EXP-21L-CDU-ABOVE-PINCH-SCIP-2026-12-18.json`
- Python interface and binary package installation are documented by the PySCIPOpt project: https://pyscipopt.readthedocs.io/en/stable/install.html and https://pypi.org/project/PySCIPOpt/

