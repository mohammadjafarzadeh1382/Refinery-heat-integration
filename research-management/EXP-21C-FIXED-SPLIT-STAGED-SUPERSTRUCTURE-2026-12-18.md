# EXP-21C — Fixed Equal-Split and Serial Staged HEN Superstructure

**Date:** 2026-12-18  
**Status:** Implemented; hosted CI and numerical case outcomes pending at report creation.  
**Scope:** Restricted computational feasibility experiment, not plant validation or global HEN synthesis.

## Research question

Does a fixed equal parallel split, followed by sequential exchanger stages on each branch, admit a feasible pinch-constrained heat-duty allocation for the Zawia reformer and Zawiya CDU cases where EXP-21B's no-split three-stage superstructure was restrictive?

## Why this formulation is linear

A variable split fraction multiplied by a variable exchanger duty creates bilinear terms in common heat-duty formulations. EXP-21C does not pretend those terms are linear. Instead, every pinch-zone parent segment is divided into a declared fixed number of equal-CP branches (default: three). Each branch CP is therefore a constant parameter, and stage-wise enthalpy balances remain linear.

The model is a mixed-integer linear feasibility problem:
- branch temperature states at each stage;
- continuous exchanger duties;
- binary exchanger activation;
- one exchanger at most per branch per stage;
- sequential passage through up to five stages;
- both counter-current terminal inequalities in EXP-18 shifted-temperature coordinates;
- same-pinch-zone matching only;
- pinch-mandatory endpoint attainment for every branch of every mandatory parent segment;
- branch recombination only after the final stage, with parent enthalpy balance checked.

## Fixed design choices

| Parameter | Default |
|---|---:|
| Equal branches per parent segment | 3 |
| Sequential stages | 5 |
| Zawia reformer ΔTmin | 25 °C |
| Zawiya CDU ΔTmin | 20 °C |
| Solver | SciPy milp / HiGHS |
| Objective | Zero; feasibility only |

The ΔTmin is already embedded in EXP-18 shifted-temperature coordinates. The solver enforces nonnegative shifted terminal gaps; it does not apply ΔTmin a second time.

## Explicit exclusions

This is not a continuous split optimization. It does not choose branch fractions, branch counts, exchanger topology globally, or stage count optimally. It excludes inter-stage mixing, branch recombination before the final stage, cross-pinch transfer, area/UA, pressure drop, hydraulics, controllability, fouling, cleaning, economics and plant constraints. Infeasibility applies only to this exact fixed-split, fixed-stage superstructure. A feasible result is not proof of industrial operability or global optimality.

## Implementation and outputs

- Model: `scripts/solve_fixed_split_staged_heat_duty_allocation.py`
- Tests: `tests/test_fixed_split_staged_heat_duty_allocation.py`
- Summary: `results/hen-screening/EXP-21C-FIXED-SPLIT-STAGED-SUMMARY-2026-12-18.csv`
- Active matches: `results/hen-screening/EXP-21C-FIXED-SPLIT-STAGED-MATCHES-2026-12-18.csv`
- Branch balances: `results/hen-screening/EXP-21C-FIXED-SPLIT-STAGED-BRANCH-BALANCES-2026-12-18.csv`
- Parent balances: `results/hen-screening/EXP-21C-FIXED-SPLIT-STAGED-PARENT-BALANCES-2026-12-18.csv`
- Machine-readable record: `results/hen-screening/EXP-21C-FIXED-SPLIT-STAGED-2026-12-18.json`

Post-solve acceptance checks cover terminal gaps, branch energy residuals, parent enthalpy residuals and mandatory branch endpoint residuals. The CI workflow rebuilds all outputs and requires a clean deterministic diff.

## Results

Numerical results are intentionally not stated until the hosted workflow has completed and the generated outputs have been inspected. A solver timeout or other non-optimal termination is reported as `NOT_SOLVED`, not mislabeled infeasible.

## Interpretation gate

Compare EXP-21C against EXP-21 and EXP-21B without treating their different superstructures as equivalent. Report:
1. exact status for each case;
2. number of candidate branch edges and active exchanger-stage assignments;
3. process heat recovery and utility residuals only when a feasible solution exists;
4. maximum terminal, branch-energy, parent-enthalpy and mandatory-endpoint residuals;
5. the precise fixed split/stage restrictions.

No industrial historian validation, independent physical validation, or global HEN optimality claim follows from this experiment.
