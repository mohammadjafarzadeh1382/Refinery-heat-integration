# EXP-21L — SCIP alternative-backend diagnostic

**Date:** 2026-12-18  
**Case:** Zawiya CDU 2026, above-pinch subproblem  
**Hosted run:** [50373898795](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50373898795)  
**Artifact:** `exp21l-scip-cdu-above-pinch-50373898795` (ID `17261546606`; SHA-256 `3b6cd474ccdc863d1bafc3a1c08acff61161b80d639281117959bbb5ac862067`)

## Question

Does an independent MILP backend find a primal incumbent for the above-pinch CDU model that timed out under SciPy/HiGHS in EXP-21K?

## Fixed formulation

- Same Zawiya CDU 2026 above-pinch formulation as EXP-21K.
- 3 equal-CP branches per parent segment; 9 serial stages.
- 7 parent segments, 21 branch segments and 90 candidate branch edges.
- 15 mandatory-branch cover cuts and 14 branch-permutation symmetry constraints.
- Objective: minimize active exchanger-stage binary variables.
- Time limit: 300 s.
- Backend: PySCIPOpt 6.3.0 / SCIP 10.0.2.
- Physical model, objective, bounds and branch structure were not intentionally changed for this backend comparison.

## Hosted result

The independent SCIP job completed successfully as a software/experiment execution. Its analytical toy-network test passed, including optimality, terminal approach and energy-balance checks. The full CDU model returned:

- SCIP status: `timelimit`.
- Research classification: **NOT_SOLVED**.
- Primal incumbent: **not available**.
- Objective value / optimality proof: unavailable.
- Match schedule, heat recovery, utility and physical residuals: unavailable because no primal solution exists.

The hosted workflow validated the classification and uploaded the result artifact. Artifact digest: `sha256:3b6cd474ccdc863d1bafc3a1c08acff61161b80d639281117959bbb5ac862067`.

## Interpretation

This is a time-limit termination, **not an infeasibility proof**. SCIP did not resolve the difficulty left by EXP-21K, which used the same MILP formulation with SciPy/HiGHS and also produced no primal solution within 300 s. The result does not establish that the CDU network is physically infeasible, nor that a complete refinery heat-exchanger network has been synthesized.

The toy-network test demonstrates that the SCIP interface can translate and solve a small analytical instance; it does not validate the large industrial-case MILP.

## Next technical decision

Do not simply increase the time limit and report another timeout. First inspect root relaxation, branching behavior, presolve reductions, incumbent heuristics and the structure of the most restrictive branch constraints. Any subsequent formulation change must be separately registered and tested against the same physical constraints and objective. If the intended goal is a publishable feasible HEN, the current fixed equal-split / 9-stage superstructure may need a scientifically justified redesign rather than solver substitution alone.

## Reproducibility

- Runner: `scripts/run_exp21l_cdu_above_pinch_scip.py`
- Test: `tests/test_exp21l_cdu_above_pinch_scip.py`
- Solver core: `scripts/solve_fixed_split_staged_heat_duty_allocation.py`
- Machine-readable result: `results/hen-screening/EXP-21L-CDU-ABOVE-PINCH-SCIP-2026-12-18.json`
- Hosted run: `50373898795`
