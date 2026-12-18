# EXP-21I — CDU above-pinch MILP formulation audit

**Date:** 2026-12-18  
**Parent:** EXP-21H  
**Scope:** Zawiya CDU 2026, above pinch, 3 equal-CP branches, 9 stages, 90 candidate branch edges.

## Purpose

EXP-21F/G/H reached the 300 s limit without a primal MIP solution. EXP-21I inspects the exact assembled matrix and solves its continuous root relaxation, without running branch-and-bound. It is diagnostic only; the LP relaxation is not a physical exchanger network.

## Checks performed

1. Capture the exact objective, variable bounds, integrality vector and two-sided constraint matrix assembled by the production solver.
2. Report dimensions, matrix sparsity, row nonzeros and coefficient magnitudes.
3. Recalculate each edge's duty upper bound and terminal-gap deactivation Big-M from the branch temperature bounds.
4. Relax binary variables to continuous [0,1] and solve the resulting LP with HiGHS, reporting the LP objective and fractionality.
5. Keep all conclusions scoped to the fixed equal-split staged superstructure.

## Numerical results (CI run 50336395679)

The captured model contains 1,830 variables (1,020 continuous and 810 binary), 2,858 two-sided constraint rows and 12,132 matrix nonzeros (density 0.00231963). Row nonzeros range from 1 to 270, with median 3; absolute matrix coefficients range from 0.0125753 to 4,191.371.

The 90 candidate edges have Big-M values from 0 to 226°C (median 85°C; largest-to-smallest positive ratio 22.6). Edge duty upper bounds range from 509.243 to 4,191.371 kW (median 670.420 kW). The M values are valid and tight with respect to the current temperature bounds; this does not imply the formulation is otherwise strong.

HiGHS solved the continuous root relaxation to OPTIMAL within the 60 s limit. The LP objective lower bound is 15.664909 active-match units. Thirty of the 810 relaxed binary variables are fractional, ranging from 0.054645 to 0.938272. This confirms a non-integral root relaxation, but does not quantify an LP/MIP gap because no MIP incumbent exists.

## Mathematical observations before numerical execution

For a candidate hot/cold branch pair, the current deactivation value is
`M=max(0,T_{c,high}-T_{h,low})`. Since each temperature variable is bounded by its segment interval, the smallest possible inactive terminal gap is exactly `T_{h,low}-T_{c,high}=-M`. Thus this M is sufficient and tight with respect to the current variable bounds; it is not an obviously oversized global constant.

The current `qmax` is the minimum of four valid upper bounds: hot branch duty availability, cold branch duty availability, and the two corresponding bounds induced by the maximum inlet-temperature headroom. It cannot exceed the duty available from either branch.

The LP relaxation is a lower bound on the integer objective only if HiGHS proves it optimal. Fractional binary values are diagnostic and must not be interpreted as physical exchanger assignments.

## Interpretation rules

- An optimal LP relaxation does not prove that the MILP is feasible.
- A large LP/MIP objective gap cannot be reported until a valid MIP incumbent exists.
- A timeout in the LP relaxation is `NOT_SOLVED`, not infeasible.
- No result in this experiment constitutes independent industrial validation, global HEN optimization, or fouling prediction.

## Files

- Runner: `scripts/run_exp21i_cdu_milp_formulation_audit.py`
- Tests: `tests/test_exp21i_cdu_milp_formulation_audit.py`
- Machine-readable result: `results/hen-screening/EXP-21I-CDU-ABOVE-PINCH-MILP-FORMULATION-AUDIT-2026-12-18.json`
