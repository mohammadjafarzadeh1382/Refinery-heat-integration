# EXP-21M — SCIP feasibility-emphasis experiment (2026-12-19)

## Motivation

EXP-21L used PySCIPOpt / SCIP with the same fixed equal-split, staged above-pinch CDU superstructure, minimized the number of active exchanger-stage assignments, and reached the 300-second time limit without a primal solution. EXP-21G with HiGHS and the same active-match objective also produced no primal solution.

The next controlled experiment changes the solver search strategy, not the physical formulation:

- retain the same 3 equal-CP branches per parent segment;
- retain 9 stages and the same 90 candidate branch edges;
- retain mandatory branch-cover cuts and branch-permutation symmetry breaking;
- retain the same terminal approach and branch/parent energy-balance constraints;
- change SCIP to `SCIP_PARAMEMPHASIS.FEASIBILITY`;
- use a zero objective (feasibility mode) and accept a time-limit incumbent only if SCIP actually returns a primal solution.

PySCIPOpt documents `Model.setEmphasis(SCIP_PARAMEMPHASIS.FEASIBILITY)` as its feasibility-detection emphasis. This is a solver strategy, not a mathematical guarantee of faster solution.

## New implementation

- Solver API: optional `scip_emphasis` parameter, defaulting to `default` so existing experiments retain their prior behavior.
- Model-size metadata: variable, binary-variable and constraint counts are included in solver output.
- Experiment runner: `scripts/run_exp21m_cdu_scip_feasibility_emphasis.py`.
- Result path: `results/hen-screening/EXP-21M-CDU-ABOVE-PINCH-SCIP-FEASIBILITY-2026-12-19.json`.
- Regression test: the toy problem is solved with feasibility emphasis and the same terminal-gap, branch-energy and parent-enthalpy checks.

## Run protocol

1. Sync the feature branch.
2. Run the focused SCIP test file.
3. Check current available memory. Do not start the full CDU solve if available memory is below 512 MiB; the self-hosted host has no swap and previously reported low headroom.
4. If the memory gate passes, run EXP-21M with a 300-second limit.
5. Preserve the full JSON and terminal log. If a primal incumbent exists, validate every physical residual before classifying it FEASIBLE. If there is no primal, classify NOT_SOLVED. Only a solver proof may classify INFEASIBLE.

## Interpretation boundaries

- A FEASIBLE incumbent is not an optimality proof.
- A time limit without a primal solution is NOT_SOLVED, not INFEASIBLE.
- Even a feasible result applies only to the fixed equal-CP split, 9-stage, above-pinch superstructure. It is not a complete CDU HEN design, economic optimum, fouling model, or independent industrial validation.
- EXP-21M is an exploratory solver-strategy comparison. It must not be presented as a change in process physics or as proof of model novelty.

## Status

**IMPLEMENTED; local regression and full-CDU execution pending.** No EXP-21M numerical result is claimed in this document.
