# EXP-21D — CDU Nine-Stage Exploratory Test and Mandatory-Pass Diagnostic

**Date:** 2026-12-18  
**Status:** Implemented; hosted solver result pending.  
**Case:** Zawiya CDU 2026, ΔTmin = 20 °C.  
**Superstructure:** Three fixed equal-CP branches per pinch-zone segment; nine serial exchanger stages.

## Motivation

EXP-21C was infeasible for the CDU under three equal branches and five stages. A necessary-condition audit of the above-pinch mandatory hot branches explains why five stages are structurally insufficient in this specific architecture.

The only above-pinch cold sink in the canonical CDU segmentation is C-2. Its parent CP and temperature span are sufficient in aggregate, but the terminal-headroom bound limits the maximum duty transferable in a single exchanger pass for several mandatory hot branches.

## Analytical pass-count lower bound and correction

For each equal-CP hot branch, the required duty is:

[
Q_{req}=CP_{branch}(T_{high}-T_{low})
]

For each possible above-pinch cold-branch counterpart, the maximum isolated exchanger duty is bounded by the hot and cold branch capacities and the available shifted-temperature terminal headroom. The minimum number of exchanger passes for a hot branch is the ceiling of required duty divided by the largest single-pass duty available to it.

| Hot segment | Shifted span | C-1 / C-2 headroom | Minimum passes per hot branch |
|---|---:|---:|---:|
| H-1 above | 193 °C | C-1: 193 °C; C-2: 183 °C | 2 |
| H-2 above | 172 °C | C-1: 172 °C; C-2: 162 °C | 2 |
| H-3 above | 69 °C | C-1: 135 °C; C-2: 125 °C | 1 |
| H-4 above | 105 °C | C-1: 105 °C; C-2: 95 °C | 2 |
| H-5 above | 47 °C | C-1: 47 °C; C-2: 37 °C | 1 |

The corrected audit includes both above-pinch cold sinks: C-1 (three branches) and C-2 (three branches), for six cold branches in total. The maximum isolated duty calculation gives 2, 2, 1, 2 and 1 passes per branch for H-1 through H-5, respectively. With three equal branches per hot segment, the necessary minimum is 24 exchanger passes. At five stages, the six cold branches provide 30 branch-stage slots. Thus the aggregate slot-count bound does **not** explain EXP-21C's five-stage infeasibility; it is a necessary-condition diagnostic only and leaves a five-stage model structurally possible on this count.

The nine-stage run is therefore an exploratory depth extension, not a threshold deduced from this lower bound. Nine stages provide 54 cold-branch stage slots, but this count alone says nothing sufficient about stage ordering, temperature progression, simultaneous match compatibility or below-pinch feasibility.

## EXP-21D numerical test

The model tests the same three-branch architecture at nine serial stages as an exploratory attempt to add sequencing flexibility after EXP-21C's five-stage infeasibility. It uses EXP-21C's MILP implementation, keeps branch fractions fixed at one third, and does not add inter-stage mixing or continuous split optimization.

- Script: `scripts/run_exp21d_cdu_stage_depth.py`
- Tests: `tests/test_exp21d_cdu_stage_depth.py`
- Summary: `results/hen-screening/EXP-21D-CDU-STAGE-DEPTH-SUMMARY-2026-12-18.csv`
- Pass lower bound: `results/hen-screening/EXP-21D-CDU-ABOVE-PINCH-PASS-LOWER-BOUND-2026-12-18.csv`
- Matches: `results/hen-screening/EXP-21D-CDU-STAGE-DEPTH-MATCHES-2026-12-18.csv`
- Branch balances: `results/hen-screening/EXP-21D-CDU-STAGE-DEPTH-BRANCH-BALANCES-2026-12-18.csv`
- Parent balances: `results/hen-screening/EXP-21D-CDU-STAGE-DEPTH-PARENT-BALANCES-2026-12-18.csv`
- JSON: `results/hen-screening/EXP-21D-CDU-STAGE-DEPTH-2026-12-18.json`

A solver timeout or other non-optimal termination is recorded as NOT_SOLVED, not mislabeled infeasible. A feasible result would establish feasibility only for this exact three-branch/nine-stage superstructure.

## Scope limits

No continuous branch-fraction optimization, inter-stage mixing, early recombination, cross-pinch transfer, exchanger area/UA, pressure drop, hydraulics, controllability, fouling, cleaning, economics or plant validation is represented. No global HEN optimality is claimed.
