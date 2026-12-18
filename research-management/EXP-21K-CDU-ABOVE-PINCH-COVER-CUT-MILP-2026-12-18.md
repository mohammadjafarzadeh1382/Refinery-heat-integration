# EXP-21K — CDU above-pinch MILP with cover cuts and symmetry breaking

**Date:** 2026-12-18  
**Parent experiments:** EXP-21G, EXP-21H and EXP-21J  
**Scope:** Zawiya CDU 2026 above pinch; fixed 3-branch / 9-stage superstructure; 300 s HiGHS limit.

## Research question

Does combining the integer-valid mandatory-branch cover cuts from EXP-21J with the branch-permutation symmetry reduction from EXP-21H produce a primal incumbent or an optimal integer solution for the previously unresolved CDU above-pinch MILP?

## Formulation

The objective remains minimization of active exchanger-stage binary variables. The physical data, equal branch CPs, candidate edges, temperature bounds, duty bounds, terminal-approach constraints and mandatory pinch endpoints are unchanged. The two optional formulation additions are enabled together:

1. EXP-21J mandatory-branch cover cuts.
2. EXP-21H branch-permutation symmetry constraints.

The experiment uses the production solver function and accepts a finite time-limit incumbent as FEASIBLE but not optimal. A solver timeout without a primal solution is NOT_SOLVED, never INFEASIBLE.

## Validation

- A toy model compares the strengthened formulation against the same MILP with symmetry breaking enabled but cover cuts disabled; the proven integer optimum must remain unchanged.
- The toy test checks active assignment count, both terminal approaches, branch energy balance and parent enthalpy balance.
- The real CDU run records solver status, primal/optimality flags, active schedule and residuals only when a primal solution is returned.
- The experiment output is JSON and is included in the hosted CI artifact.

## Interpretation limits

- This is a fixed equal-split, staged, above-pinch superstructure, not a global HEN optimizer.
- A feasible incumbent would establish feasibility only for this declared superstructure, not the physical refinery as a whole.
- An optimal active-match count is not minimum area, capital cost, operating cost or an economic optimum.
- A timeout is not infeasibility. No independent plant validation or fouling prediction is claimed.

## Files

- Runner: `scripts/run_exp21k_cdu_above_pinch_cover_cut_milp.py`
- Tests: `tests/test_exp21k_cdu_above_pinch_cover_cut_milp.py`
- Output: `results/hen-screening/EXP-21K-CDU-ABOVE-PINCH-COVER-CUT-MILP-2026-12-18.json`


## Hosted numerical result and reproducibility verification (18 December 2026)

- Hosted PR run [50362946351](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50362946351) completed successfully; all 33 workflow steps passed, including full tests, EXP-21K execution, result classification, deterministic experiment regeneration, JSON Schema validation and artifact upload. The parallel push run [50362937898](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50362937898) also completed successfully.
- Verified EXP-21K configuration: 5 mandatory above-pinch parent segments, 15 mandatory branches, 15 cover cuts, 7 parent segments / 21 branch segments, 90 candidate branch edges and 14 symmetry-breaking constraints.
- HiGHS reached the 300 s time limit (Status 13; `primal_status=None`). No primal solution, active schedule, objective value, process heat recovery, utility result or residuals are available. Classification: **NOT_SOLVED**, not INFEASIBLE.
- Combined cover cuts and symmetry constraints passed the configured CI/test checks but did not yield an integer incumbent within the time limit. No speedup, complete CDU HEN feasibility, infeasibility or global optimality is claimed.
- Artifact ID `17259437229`, name `pta-and-sensitivity-outputs-50362946351`; archive SHA-256 `ecacef8b2e8bae675905e1a97a8c201c6db5b2f086975ff6a9adc3642066f8f2`.
