# EXP-21B — Serial staged exchanger superstructure (18 December 2026)

## Research question

Does allowing a stream segment to pass through multiple exchangers in sequence remove the Zawiya CDU infeasibility observed in EXP-21, without introducing stream splitting or mixing?

## Model

EXP-21B is a mixed-integer linear feasibility model implemented with SciPy milp / HiGHS. It uses the EXP-18 pinch-segment table and the same ΔTmin values: 25 °C for Zawia Reformer and 20 °C for Zawiya CDU.

For each pinch-zone stream segment, the model tracks its shifted temperature at the beginning and end of each of three stages. A binary variable activates a hot/cold match in a stage, and a continuous variable assigns its duty. Each segment may participate in at most one exchanger per stage, but may pass through different exchangers in successive stages. Stage energy balances update each segment temperature using its fixed parent CP. Both counter-current terminal constraints are enforced in shifted-temperature coordinates; nonnegative shifted terminal gaps correspond to actual approaches meeting ΔTmin. Pinch-mandatory segment duties are enforced at the final stage. Cross-pinch matches are excluded.

This is a fixed-CP serial-stage superstructure with no stream splitting, bypass, branch recombination or intermediate mixing. The model tests feasibility, not an objective-based optimum. The zero objective does not minimize exchanger count, area, cost or utility consumption.

## Reproducible outputs

- scripts/solve_staged_heat_duty_allocation.py
- tests/test_staged_heat_duty_allocation.py
- results/hen-screening/EXP-21B-STAGED-SUPERSTRUCTURE-SUMMARY-2026-12-18.csv
- results/hen-screening/EXP-21B-STAGED-SUPERSTRUCTURE-MATCHES-2026-12-18.csv
- results/hen-screening/EXP-21B-STAGED-SUPERSTRUCTURE-STREAM-BALANCES-2026-12-18.csv
- results/hen-screening/EXP-21B-STAGED-SUPERSTRUCTURE-2026-12-18.json

## Results

| Case | Stages | Candidate edges | Result | Active exchanger-stage assignments | Process heat recovery |
|---|---:|---:|---|---:|---:|
| Zawia Reformer 2026 | 3 | 10 | FEASIBLE_STAGED_RESTRICTED_SUPERSTRUCTURE | 4 | 4,177.4669 kW |
| Zawiya CDU 2026 | 3 | 20 | INFEASIBLE_STAGED_RESTRICTED_SUPERSTRUCTURE | — | — |

For the feasible Zawia Reformer result, maximum shifted terminal-gap violation is 0 °C and the maximum mandatory-duty residual is 0 kW. The process recovery and utility residuals reproduce the EXP-21 values. This is a consistency check against the same source streams, not independent validation.

The Zawiya CDU remains infeasible in this three-stage, no-splitting serial structure. This does not establish that the CDU has no feasible heat-exchanger network. The model excludes split streams, branch mixing, bypass, exchanger area/UA, pressure drop, hydraulics, controllability, fouling, economics and plant constraints.

## Verification

The local exact-branch test set for this experiment passed 4 tests, including a hand-checkable two-stage serial-train example, per-stage stream exclusivity, reproduction of the Zawia Reformer result and the CDU infeasibility status. Compilation also passed. Hosted PR workflow [50281700183](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50281700183) passed all 35 repository tests, compilation, EXP-19/20A/21/21B rebuilds, deterministic EXP-21 and EXP-21B output checks, EXP-12/13, PTA JSON Schema validation and artifact upload. Artifact ID: 17220516749; SHA-256: 8c145b6ae37d08f8a9902817a3280b709c280f86bb7ad0cbbe7b86555b2ce623.

## Interpretation and next step

EXP-21B shows that serial staging alone, under fixed full-stream CP and no splitting, is insufficient to resolve the CDU case. The next technically justified extension is a carefully bounded split-and-stage superstructure. Because variable split fractions multiplied by stage duties can create bilinear terms, the next model must use a defensible MILP linearization or an explicitly nonlinear formulation; it must not be presented as an LP without proof.
