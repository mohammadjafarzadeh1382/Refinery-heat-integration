# EXP-21J — CDU above-pinch branch-cover cut diagnostic

**Date:** 2026-12-18  
**Parent:** EXP-21I  
**Scope:** Zawiya CDU 2026 above pinch; fixed 3-branch / 9-stage superstructure.

## Research question

Can valid integer cover inequalities strengthen the continuous root relaxation that EXP-21I solved with an objective lower bound of 15.664909, while preserving the original integer feasible set?

## Cut derivation

For each mandatory above-pinch hot branch, the final temperature is fixed at its lower segment bound. Its required heat removal is D_i = CP_i (T_i,high - T_i,low).

Every active exchanger-stage assignment incident to that branch can transfer at most the largest incident pairwise bound Q_i_max. Thus every integer-feasible schedule must satisfy:

sum over incident edges and stages y_e,t >= ceil(D_i / Q_i_max).

The inequality is valid because each branch can participate in at most one exchanger per stage and each edge-stage duty is bounded by its own qmax. It is redundant for integer-feasible solutions but can strengthen the LP relaxation. If no eligible edge exists, the branch cannot meet its mandatory endpoint.

## Execution

The production MILP builder receives an optional mandatory_branch_cover_cuts flag, defaulting to false. EXP-21J enables it only for the diagnostic capture; existing experiments retain their prior formulation. The runner captures the exact augmented matrix and solves its continuous LP relaxation, comparing the bound with EXP-21I.

## Interpretation limits

- A stronger root-LP bound is not a feasible integer solution.
- The cover cuts do not alter the physical data or relax terminal approach constraints.
- No MIP optimality, HEN topology, plant validation, or fouling prediction is claimed.

## Audit correction before accepting the numerical result

A post-implementation review found that the report-side incident-edge lookup compared Python object identity across two separately expanded branch lists. That could incorrectly report zero incident edges even though the MILP builder had created eligible edges. The diagnostic now joins edge endpoints to report branches by stable `branch_id`, records the number of eligible incident edges and an explicit `no_eligible_edge` flag, and includes regression tests using distinct dictionary objects with the same branch ID. The MILP builder itself uses a single shared branch list when constructing its cuts; its identity-based endpoint lookup is therefore internally consistent. Numerical EXP-21J output is not accepted until the corrected workflow execution and deterministic regeneration pass.
