# QA report — canonical normalized refinery/HEN stream layer

**Audit date:** 2026-12-17  
**Scope:** canonical 223-row stream table, separate 180-row direct-provenance audit, and separate 223-row staging-screen audit. These three artifacts have different schemas and denominators and must not be conflated.

## 1. Canonical table and validator result

Input: `core-streams-canonical-v1.csv` (223 records; 25 columns).  
Validator: `validate_normalized_streams.py`; output target is `validation-generated.csv` (generated output is not committed in the current tree).

An independent implementation of the validator's documented classification rules against the current canonical CSV gives:

| Status | Rows |
|---|---:|
| PASS_ROUNDING | 130 |
| REVIEW_SMALL_MISMATCH | 2 |
| FAIL_MAJOR_MISMATCH | 1 |
| NOT_INDEPENDENT_CP_DERIVED_OR_UNAVAILABLE | 64 |
| NOT_INDEPENDENT_DUTY_DERIVED_OR_UNAVAILABLE | 23 |
| EXCLUDED_PHASE_CHANGE | 3 |
| **Total** | **223** |

The sole major mismatch is PINCHCO Case 23 C10 (approximately 13.0444%). Preserve the source value and keep it quarantined from validated-result claims. The two small reviews remain visible. The 64 CP and 23 duty classifications are not failed measurements: their provenance does not permit an independent CP×ΔT check. Three phase-change services are excluded from sensible-heat CP×ΔT validation.

**Important:** these 223 classifications are the canonical-table validator logic; they are not the 207/10/2/4 counts in the separate processed staging audit below.

## 2. Separate 180-row source-provenance audit

Input: `stream-energy-balance-audit-detail.csv`; archived rerun: `stream-energy-balance-audit-rerun-2026-12-16.csv`; summary: `stream-energy-balance-audit-rerun-summary-2026-12-16.csv`.

The rerun has 180 rows and the archived summary has 19 dataset rows:
- 137 direct source CP/Q checks: 134 PASS_ROUNDING, 2 REVIEW_SMALL_MISMATCH, 1 FAIL_MAJOR_MISMATCH.
- 42 derived/non-independent rows.
- 1 row with missing source CP/other prerequisites.

This is a recalculation of archived transcriptions and provenance labels, not a fresh line-by-line re-extraction of all source PDFs. The direct-check failure is Case 23 C10. Case 23 C4/C8 remain small discrepancies. Zawiya 2022 C-1/C-2 are formula-dependent source values and must not be counted as independent checks.

## 3. Separate 223-row processed refinery-stream staging audit

Input: `datasets/processed/quality-and-normalization/refinery-stream-energy-balance-audit.csv`; validator: `scripts/validate_refinery_stream_energy_balance_audit.py`.

Current file has 223 rows and the recorded classifications are:
- 207 pass
- 10 review
- 2 fail
- 4 not_testable

The current file has a source_file value on every row and does not assign a relative-error percentage to not_testable rows. The source-specific checks for Nynas phase/condensation segments, PINCHCO Case 23 C10 and Zawiya 2022 C-1 match the validator's expected dispositions. These are screening outcomes based on published/transcribed/derived evidence, not independent historian validation.

## 4. Data lineage and acceptance boundary

- The canonical table is a harmonized derived view over multiple sources, not a physically homogeneous single-plant dataset.
- Original source labels, units and values remain in source-specific folders. Normalization does not convert publication versions or different plants into independent campaigns.
- A derived CP or duty cannot validate the quantity from which it was calculated.
- A source-reported observation count is not a local row count; published steady-state tables are not time series.
- Before any model fitting, retain source-specific unit, time, sensor, composition, boundary, uncertainty and licence checks.

## 5. Disposition

**ACCEPTED:** canonical schema/provenance layer for controlled engineering analysis and regression work, with the classifications above and source exceptions preserved.  
**NOT ACCEPTED:** as a raw Historian dataset, a single-plant training panel, or an independently validated industrial cohort.  
**OPEN:** execute the repository Python validator in a functioning CI/local checkout; complete fresh source-PDF re-extraction where noted; resolve Case 23 C10 only through authoritative source clarification; obtain independent reviewer and authorized raw plant data for industrial validation.

No raw values are inferred or overwritten in this report.
