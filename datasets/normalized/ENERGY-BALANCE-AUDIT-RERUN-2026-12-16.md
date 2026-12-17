# 180-row energy-balance audit rerun — 16 December 2026

## Scope and method

All 180 rows in `stream-energy-balance-audit-detail.csv` were recalculated from the archived source-table transcriptions and the explicit provenance classes. For rows with independently reported source CP and source Q, the check is:

`Qcalc = CP × abs(Ts − Tt)`

`relative difference (%) = 100 × abs(Qcalc − Qsource) / abs(Qsource)`

Rows with CP or Q derived from the same quantities were not numerically “validated” by multiplying the same values back together. The original source values were preserved. Thresholds remain screening thresholds only: ≤0.1% rounding-level pass; >0.1% to 1% review; >1% major discrepancy.

## Primary-source provenance crosswalks completed

Two cross-source checks were explicitly documented:

1. **PINCHCO Case 15 / 9SP Aromatics:** Case 15 Table 15.1 reports Q and endpoint temperatures but omits mCp. The same nine-stream data set appears in Case 4 Table 4.1, which reports mCp. All nine stream IDs, Q values and endpoint temperatures cross-match exactly. The CP values therefore remain independently source-reported; they are not derived from Q/ΔT. See [Case 15 cross-source review](../PINCHCO-Benchmarks/Case-15-9SP-Aromatics-Revisited/PRIMARY-SOURCE-REVIEW.md).
2. **PINCHCO Case 22 / Gundersen–Grossmann:** Case 22 Table 1 reports Q and endpoint temperatures but omits mCp. The same six-stream data set appears in Case 20 Table 20.1 Problem 1, which reports mCp. All six stream IDs, Q values and endpoint temperatures cross-match exactly. See [Case 22 cross-source review](../PINCHCO-Benchmarks/Case-22-Example-1-Gundersen-Grossmann/PRIMARY-SOURCE-REVIEW.md).

The canonical table, source CSV headers and audit detail now explicitly record these cross-source CP references. This replaces the earlier provisional classification that had treated Case 15 mCp as derived from Q/ΔT.

## Validator provenance correction — 2026-12-17

A code review found that the rerun script's direct-provenance allowlist omitted reported_source_CP_and_enthalpy_change. Nine Zawiya CDU 2026 rows already carried source-reported CP and enthalpy-change values and had direct-check statuses in the archived output, but the script did not recompute them. The allowlist now includes this explicit source provenance. The nine rows reproduce the archived values; all 180 row-level outputs and all 19 dataset-summary rows were independently recalculated and matched the stored outputs after this correction. The total remains 137 direct checks (134 pass, 2 review, 1 fail), 42 derived/non-independent and 1 missing-prerequisite row. This is a script coverage correction, not a change to the source values or the scientific acceptance boundary.
## Recalculated 180-row result

Machine-readable outputs: [180-row rerun CSV](stream-energy-balance-audit-rerun-2026-12-16.csv) and [19-dataset summary](stream-energy-balance-audit-rerun-summary-2026-12-16.csv).


| Classification | Rows |
|---|---:|
| Direct source CP/Q arithmetic checks | 137 |
| Derived/non-independent | 42 |
| Missing/other prerequisites | 1 |
| Total | 180 |

Direct-check result breakdown:
- PASS_ROUNDING: 134
- REVIEW_SMALL_MISMATCH: 2
- FAIL_MAJOR_MISMATCH: 1

Non-direct statuses:
- NOT_INDEPENDENTLY_CHECKABLE: 18
- NOT_INDEPENDENT_DERIVED_DUTY: 7
- NOT_INDEPENDENT_DERIVED_Q: 17
- NOT_CHECKABLE_SOURCE_CP_MISSING: 1

The three source-table discrepancy records remain:
- PINCHCO Case 23 C4: 0.1173629%.
- PINCHCO Case 23 C8: 0.3800117%.
- PINCHCO Case 23 C10: 13.0444246% (major discrepancy; retain source values and quarantine from validated results pending source clarification).

Other documented cases remain unchanged:
- Zawiya CDU 2022 C-1: approximately 11.63%; C-2: approximately 4.43%. These are formula-dependent source Q values and are classified non-independent.
- Kaduna VDU 2021: eight Q values are formula-dependent on CP and endpoints; corrected source-column mapping uses unshifted endpoints and original CP. Maximum arithmetic residual remains approximately 0.3341%, not independent duty validation.

## Primary-source verification coverage and remaining work

Publisher/source PDFs were directly inspected for PINCHCO Cases 4, 8, 9, 10, 15, 18, 20, 22, 23, 24 and 25, the Zawiya CDU 2022 and 2026 papers, and the Kaduna VDU 2021 paper. The Case 15 and Case 22 CP crosswalks are now supported by the relevant publisher tables.

The remaining source groups in the 180-row register have not all been freshly re-extracted line-by-line from their original PDFs in this pass. Some source binaries are linked but not mirrored, and source-specific transcription verification remains to be completed for all remaining rows. Consequently, this is a complete recalculation of the 180 archived audit rows with the two CP provenance crosswalks corrected—not a claim that every row has undergone fresh PDF transcription.

## Scientific interpretation

This audit is a source-table arithmetic and provenance screen. It is not independent validation against plant historian data, calorimetric measurements, or independently measured exchanger duties. Benchmark cases, published refinery tables, derived quantities and historian data must remain separate evidence classes.
