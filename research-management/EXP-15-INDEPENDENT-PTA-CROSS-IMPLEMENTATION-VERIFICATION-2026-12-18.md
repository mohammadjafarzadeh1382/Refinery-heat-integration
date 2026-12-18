# EXP-15 — Independent algorithmic cross-implementation verification of PTA

**Date:** 2026-12-18  
**Branch:** `feature/pta-engine-v0.1`  
**Scope:** mathematical and numerical verification of the constant-CP sensible-heat Problem Table Algorithm (PTA) used in the three refinery case-data lineages.  
**Review classification:** independent cross-implementation calculation by a separate calculation path; **not** an independent second-person review.

## 1. Objective

Check whether the PTA targets reported by the repository engine can be reproduced without calling or importing `pta.py`, its interval builder, its cascade implementation, or its test helpers. The review also inspects the governing equations and the interpretation of utility, recovery and pinch outputs.

## 2. Independent calculation method

For each stream, construct shifted bounds using `ΔTmin/2`: hot-stream endpoints are shifted downward and cold-stream endpoints upward. Collect and sort all unique shifted endpoints in descending order. For each adjacent interval `[T_low,T_high]`, independently integrate each stream's overlap with that interval:

`overlap_i = max(0, min(T_high, T_i,high) - max(T_low, T_i,low))`

The interval net enthalpy contribution is the sum of hot-stream `CP_i × overlap_i` minus the corresponding cold-stream terms. Accumulate these contributions from the highest interval downward, starting at zero. Then calculate:

- `QHmin = max(0, -minimum(unadjusted cascade))`
- `QCmin = final unadjusted cascade + QHmin`
- `Qrec = total hot process duty - QCmin`

The independent calculation also checks the equivalent cold-side recovery identity and the energy identity:

`(Q_hot,total - Q_cold,total) - (QCmin - QHmin) = 0`

This implementation uses interval-overlap integration rather than the repository engine's midpoint-based active-stream selection. It is an independent computational formulation of the same constant-CP PTA assumptions, not a different physical model.

## 3. Case inputs and results

Inputs were read from the exact committed CSV transcriptions on this branch:

- `datasets/Shiraz-refinery-distillation-2016/processed/published-stream-table.csv`
- `datasets/Zawia-refinery-2026/processed/streams.csv`
- `datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv`

The three canonical runs and the full Zawia reformer ΔTmin grid were recomputed.

| Case | ΔTmin (°C) | Independent QHmin (kW) | Independent QCmin (kW) | Independent recovery (kW) | Intervals |
|---|---:|---:|---:|---:|---:|
| Shiraz distillation 2016 | 22.3 | 0.000 | 0.273 | 25,812.816 | 12 |
| Zawia reformer 2026 | 10 | 4,158.104 | 3,640.845 | 4,469.398 | 11 |
| Zawia reformer 2026 | 15 | 4,255.414 | 3,738.156 | 4,372.088 | 11 |
| Zawia reformer 2026 | 20 | 4,352.725 | 3,835.466 | 4,274.777 | 10 |
| Zawia reformer 2026 | 25 | 4,450.035 | 3,932.777 | 4,177.467 | 11 |
| Zawia reformer 2026 | 30 | 4,547.346 | 4,030.087 | 4,080.156 | 11 |
| Zawiya CDU 2026 | 20 | 23,457.156 | 10,882.814 | 47,800.391 | 15 |

All independently calculated utility and recovery targets agree with the committed PTA summary at the displayed precision. Small differences in the final floating-point digits are attributable to arithmetic ordering.

The independent energy-identity residuals were approximately:
- Shiraz: `1.82e-12 kW`
- Zawia reformer ΔTmin=25°C: `1.36e-12 kW`
- Zawiya CDU: `-1.82e-12 kW`

Across the five reformer sensitivity points, residuals remained within approximately `1.4e-12 kW`. The adjusted cascade minimum was zero in each calculation, within floating-point precision.

## 4. Equation and implementation review

| Component | Review finding | Disposition |
|---|---|---|
| Hot/cold stream direction | Input validation enforces hot streams cooling and cold streams heating; zero-duty streams are allowed. | Consistent with declared scope. |
| Shifted temperatures | Hot endpoints shifted by `-ΔTmin/2`; cold endpoints by `+ΔTmin/2`. | Correct for a global minimum approach. |
| Temperature intervals | Endpoints are sorted descending and near-duplicates are collapsed using a scale-aware tolerance. | No discrepancy found in the reviewed cases. |
| Active streams / interval heat | Engine midpoint classification is mathematically equivalent to interval overlap for intervals bounded by all stream endpoints. | Independently reproduced. |
| Heat cascade | Cumulative interval enthalpy starts at zero at the highest shifted temperature. | Correct. |
| Minimum hot utility | Magnitude of the most negative unadjusted cascade value, floored at zero. | Correct. |
| Minimum cold utility | Final cascade value after adding minimum hot utility. | Correct. |
| Pinch reporting | Internal zero-cascade boundaries are reported only when both shifted hot and cold streams touch the temperature; zero-cascade intervals with both active sides are represented as pinch zones. Terminal boundaries are excluded. | Definition is explicit; boundary-touch interpretation should remain documented. |
| Heat recovery | Calculated from both hot-side and cold-side identities and checked for closure before averaging. | Algebraically consistent. |
| Energy identity | Residual uses `(Q_hot,total-Q_cold,total)-(QCmin-QHmin)`. | Correct; independently closes. |

## 5. Source-basis checks retained

This verification does not alter source values or resolve source limitations:

- **Shiraz:** total hot duty remains 25,813.089 kW and total cold duty 25,812.816 kW. The resulting 0.273 kW cooling target is the consequence of the transcribed stream table and its printed precision. It is not proof of a physically zero heating requirement. The exchanger-side diagnostic residuals, including the unresolved E104 cold-side discrepancy, remain open.
- **Zawia reformer:** all seven published stream rows remain the input basis. The five ΔTmin values are a declared sensitivity grid, not five independent cases or source-reported optima.
- **Zawiya CDU:** the 2026 stream table remains the canonical PTA input. The 2022 C-1/C-2 source enthalpy conflicts and the comparison-only status of the 2022 reported target are unchanged.

## 6. Findings, limits and follow-up

**Finding:** No numerical discrepancy was found between the repository PTA results and the independent interval-overlap calculation for the three canonical cases and the five-point Zawia reformer sensitivity grid. The stream-duty totals, utility targets, recovery values, interval counts and energy identities reproduced.

**Limitations:**
1. This was an independent calculation path, not an independent reviewer. A qualified second person must still inspect the source transcriptions, equations, case boundaries and figures.
2. Both calculations use the same archived source tables and the same constant-CP sensible-heat assumptions. Agreement cannot establish that source inputs represent the full physical plant.
3. No raw timestamped refinery Historian cohort, verified tag crosswalk or maintenance-event history was used.
4. This experiment does not validate exchanger network design, area, cost, fouling dynamics, cleaning policy or field performance.
5. The 2022 Zawiya CDU reported utility target is not reproduced by this experiment and remains comparison-only.

**Disposition:** EXP-15 completed for cross-implementation numerical verification. No change to `pta.py`, source data, existing result files or the seven-run provenance manifest was required. No code CI rerun is claimed because this experiment adds documentation only. PR #3 remains open, Draft and unmerged.
