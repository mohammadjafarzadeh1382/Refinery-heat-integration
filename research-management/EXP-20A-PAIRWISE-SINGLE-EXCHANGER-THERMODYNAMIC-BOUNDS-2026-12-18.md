# EXP-20A — Pairwise single-exchanger thermodynamic duty bounds

**Date:** 2026-12-18  
**Branch:** `feature/pta-engine-v0.1`  
**Status:** IMPLEMENTED; hosted CI reproduction verified in run `50273732306` (success). Output CSV committed to the branch; the workflow artifact now also includes it.

## 1. Objective

Advance from EXP-19's overlap-only candidate screen to an isolated, pairwise thermodynamic upper-bound calculation for a single counter-current exchanger connecting one hot and one cold stream segment in the same pinch zone.

This is not a network synthesis or joint duty-allocation model. Every row is evaluated independently; the same parent stream may appear in many rows and its duty must not be summed across those rows.

## 2. Coordinate basis

EXP-18 stores shifted-temperature intervals. For hot streams, shifted temperature is (T_H^*=T_H-\Delta T_{min}/2); for cold streams, (T_C^*=T_C+\Delta T_{min}/2). Thus the minimum-approach requirement becomes a nonnegative shifted terminal difference.

For a hot segment with shifted bounds ([H_L,H_U]), cold segment ([C_L,C_U]), and constant heat-capacity flow rates (C_H,C_C>0), the counter-current terminal conditions at duty (Q) are:

[
H_U-(C_L+Q/C_C)\ge 0,
qquad
(H_U-Q/C_H)-C_L\ge 0.
]

Therefore:

[
Q\le C_C(H_U-C_L),\qquad Q\le C_H(H_U-C_L).
]

The segment energy-availability bounds are:

[
Q\le C_H(H_U-H_L),qquad
Q\le C_C(C_U-C_L).
]

The isolated single-exchanger upper bound is the minimum of these four nonnegative bounds:

[
Q_{max}^{pair}=\max\left(0,\min\left[
C_H(H_U-H_L), C_C(C_U-C_L),
C_H(H_U-C_L), C_C(H_U-C_L)
\right]\right).
]

This calculation is made in shifted coordinates, so the ΔTmin adjustment is already embedded in the interval endpoints. The two terminal constraints are equivalent to nonnegative shifted terminal differences under the stated assumptions.

## 3. Candidate enumeration

The implementation enumerates every hot/cold pair that has nonempty segment extent in the same above- or below-pinch zone. It does **not** use EXP-19 overlap as a hard filter. A pair with zero shifted interval overlap may still receive a positive isolated upper bound if both terminal approaches can be maintained.

A physical stream crossing the pinch is clipped into its above- and below-pinch segments separately. Only segments assigned to the same zone are paired. No cross-zone pair is created.

## 4. Implementation and outputs

- Script: `scripts/evaluate_single_exchanger_bounds.py`
- Tests: `tests/test_single_exchanger_bounds.py`
- Output: `results/hen-screening/EXP-20A-PAIRWISE-SINGLE-EXCHANGER-BOUNDS-2026-12-18.csv`
- Input: `results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv`
- CI workflow: `.github/workflows/pta-ci.yml`

The output records each pair's segment bounds, CP values, overlap width, terminal headroom, four duty bounds, and the minimum bound. Each row is labelled `PAIRWISE_UPPER_BOUND_NOT_NETWORK_ALLOCATION`.

## 5. Validation tests

The test suite includes:
1. a pair with non-overlapping shifted intervals but positive isolated exchange bound;
2. a binding hot-side terminal constraint;
3. a binding cold-side terminal constraint;
4. stream-segment duty-availability caps;
5. zone-separated enumeration.

The hosted workflow must pass the full test suite and byte-for-byte regeneration check before this experiment is marked CI-verified.

## 6. Interpretation limits

The values are **independent pairwise upper bounds**, not simultaneously achievable duties. They cannot be summed to estimate network heat recovery because:
- the same stream segment is reused across multiple candidate rows;
- no shared-stream duty allocation is solved;
- no branch splitting or recombination topology is synthesized;
- no exchanger count, area, pressure drop, hydraulic constraint, utility integration, control strategy or economics is evaluated;
- constant CP, sensible heat, and counter-current flow are assumed.

A feasible isolated pair does not prove a feasible HEN. A network model must jointly allocate stream duties and enforce all parent-stream balances and topology constraints.

## 7. Decision

EXP-20A is a deliberately narrow thermodynamic screening step. It removes EXP-19's overlap-only false exclusion for the isolated single-exchanger test, while retaining a strict boundary against claiming network feasibility. EXP-20 (joint superstructure design and allocation) remains open.
