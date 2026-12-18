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

## Results — hosted solver run

The PR workflow 50288105221 completed successfully on code commit c854d6021081c4cdaee0ef663234bc1e6e4387e4. All 40 repository tests passed; the EXP-21C solver execution and regeneration command completed successfully.

| Case | Candidate branch edges | Status | Active exchanger-stage assignments | Process heat recovery | Hot utility above pinch | Cooling utility below pinch |
|---|---:|---|---:|---:|---:|---:|
| Zawia Reformer 2026 | 90 | FEASIBLE | 17 | 4,177.4669 kW | 4,450.035 kW | 3,932.7767 kW |
| Zawiya CDU 2026 | 180 | INFEASIBLE in this structure | — | — | — | — |

For the feasible Zawia solution, maximum shifted terminal-gap violation was 0 °C; maximum branch energy residual was 8.53e-13 kW; maximum parent enthalpy residual was 1.14e-12 kW; and mandatory-branch residual was 0 kW. These are numerical balance checks, not independent physical validation.

The CDU result remains infeasible even with three fixed equal branches and five serial stages. This only rules out the declared fixed-split superstructure. It does not establish that no CDU HEN exists.

CI artifact: ID 17223700239; SHA-256 e0665c5900fe850750c025e42b9c6565ec2e9edf8c953db4749bac88454025a6 (22 files). The solver outputs are committed as tracked files. Follow-up PR workflow 50289137429 passed on HEAD 10d8a8c0cb0823063e649e4a1b0f16312f075102, including byte-for-byte deterministic regeneration checks against the committed EXP-21C CSV/JSON outputs and the existing EXP-21 outputs. All 40 tests passed; the full workflow and artifact upload succeeded. Artifact ID 17221608853; SHA-256 6ef7d5208357c00a174683b119eebe11941e250b0b6c69363cdabe52d7692cbf.

A first CI attempt exposed a branch-balance audit bug: the residual check grouped by stream ID and branch number, inadvertently combining above- and below-pinch segments of a stream crossing the pinch. The check was corrected to use the exact segment ID plus branch number. The corrected revision passed all 40 tests and the model run.

## Interpretation gate

Compare EXP-21C against EXP-21 and EXP-21B without treating their different superstructures as equivalent. Report:
1. exact status for each case;
2. number of candidate branch edges and active exchanger-stage assignments;
3. process heat recovery and utility residuals only when a feasible solution exists;
4. maximum terminal, branch-energy, parent-enthalpy and mandatory-endpoint residuals;
5. the precise fixed split/stage restrictions.

No industrial historian validation, independent physical validation, or global HEN optimality claim follows from this experiment.
