# EXP-21J — CDU above-pinch branch-cover cut diagnostic

**Date:** 2026-12-18  
**Parent:** EXP-21I  
**Scope:** Zawiya CDU 2026 above pinch; fixed 3-branch / 9-stage superstructure.

## Research question

Can valid integer cover inequalities strengthen the continuous root relaxation that EXP-21I solved with an objective lower bound of 15.664909, while preserving the original integer feasible set?

## Cut derivation

For each mandatory above-pinch hot branch, the final temperature is fixed at its lower segment bound. Its required heat removal is (D_i=CP_i(T_{i,high}-T_{i,low})).

Every active exchanger-stage assignment incident to that branch can transfer at most the largest incident pairwise bound (Q_{i,max}). Therefore every integer-feasible schedule must satisfy:

`sum( y[e,t] for incident edges e and stages t ) >= ceil(D_i / Q_i,max)`.

The inequality is valid because each branch can participate in at most one exchanger per stage and each edge-stage duty is bounded by its own qmax. It is redundant for integer-feasible solutions but can strengthen the LP relaxation. If no eligible edge exists, the branch cannot meet its mandatory endpoint.

## Execution and numerical results

The production MILP builder receives an optional `mandatory_branch_cover_cuts` flag, defaulting to false. EXP-21J enables it only for this diagnostic; existing experiments retain their prior formulation. The runner captures the exact augmented matrix and solves its continuous LP relaxation, comparing the bound with EXP-21I.

**Hosted CI run:** [50355042777](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50355042777), completed successfully. All 33 workflow steps passed, including unit tests, EXP-21J execution, deterministic regeneration, JSON Schema validation and artifact upload.

- 15 mandatory above-pinch hot branches; 15 cover cuts generated.
- All 15 branches have 6 eligible incident edges; no branch is falsely classified as having no eligible edge.
- Sum of per-branch integer assignment lower bounds: **24**.
- EXP-21I baseline root-LP lower bound: **15.664909** active-match units.
- EXP-21J strengthened root-LP optimum: **24.000000** active-match units.
- Absolute improvement: **8.335091** active-match units (approximately 53.2% over the baseline lower bound).
- Augmented matrix: 1,830 variables (810 binary), 2,873 constraint rows and 12,942 nonzero coefficients.

The 24 lower bound matches the sum of branch-level cover requirements. This result is an optimal **continuous root-LP relaxation** with valid strengthening cuts; it is not an integer-feasible exchanger schedule. It does not establish a feasible HEN, MIP optimality, or infeasibility.

## Audit correction

A post-implementation review found that the report-side incident-edge lookup compared Python object identity across two separately expanded branch lists. That could incorrectly report zero incident edges even though the MILP builder had created eligible edges. The diagnostic now joins edge endpoints to report branches by stable `branch_id`, records the number of eligible incident edges and an explicit `no_eligible_edge` flag, and includes regression tests using distinct dictionary objects with the same branch ID. The corrected run above confirms six eligible incident edges for each of the 15 mandatory branches. The MILP builder itself uses a single shared branch list when constructing its cuts; its identity-based endpoint lookup is internally consistent.

## Interpretation limits

- A stronger root-LP bound is not a feasible integer solution.
- The cover cuts do not alter physical data or relax terminal approach constraints.
- No MIP optimality, HEN topology, plant validation, or fouling prediction is claimed.
- The 24 value is a sum of individual valid lower bounds; it is not a proven minimum exchanger count for the full network.

## Files and provenance

- Runner: `scripts/run_exp21j_cdu_above_pinch_branch_cover_cuts.py`
- Tests: `tests/test_exp21j_cdu_above_pinch_branch_cover_cuts.py`
- Machine-readable result: `results/hen-screening/EXP-21J-CDU-ABOVE-PINCH-BRANCH-COVER-CUTS-2026-12-18.json`
- Workflow artifact: `pta-and-sensitivity-outputs-50355042777` (artifact ID `17254703563`; SHA-256 `7bfd4c47c81d5a1fc81759f0d61844c366a3cb025057f438458eadbfcbb44a31`).
