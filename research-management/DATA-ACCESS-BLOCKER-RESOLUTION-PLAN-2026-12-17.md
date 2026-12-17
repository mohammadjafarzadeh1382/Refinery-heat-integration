# Data-access blocker resolution plan — 2026-12-17

**Repository:** `Japharzadeh/Refinery-heat-integration`  
**Branch:** `main`  
**Disposition:** public-source and request-readiness work can be completed in-repository; external access, permissions and author responses cannot be completed without an authorized recipient responding.

## 1. Decision rule

No record is promoted to SENT, RECEIVED, PERMITTED or RAW_HISTORIAN unless the repository contains verifiable evidence: sent-message receipt, response, original file, cryptographic hash, data dictionary and written terms. A published table, graph digitization, derived value, simulation or synthetic series is not a raw historian substitute.

## 2. Prioritized acquisition queue

| Priority | Existing request | Required evidence | Why it matters | Fallback if denied/unavailable |
|---|---|---|---|---|
| P0 | REQ-02 Rijeka | 61,170 source rows, six-channel dictionary, timestamps, cadence confirmation, event log, split lineage, licence | strongest described refinery time-series cohort | retain published-only case study; do not claim time-series validation |
| P0 | REQ-03 REF-X | 1,240-day × 22-channel original series, E04 series, sampling definition, units, event labels and rights | long-horizon fouling evidence | retain source-reported aggregates; no reconstruction of raw rows |
| P0 | REQ-12 Algiers E101 | 290-day original series, native units, tag map, Rf derivation, clean/fouled U basis, split indices and cleaning events | resolves flow-unit and target provenance conflicts | quarantine unresolved unit/target fields; use only clearly reported results |
| P1 | REQ-01 Preem | complete workbook, all sheets, data lineage, units, rights and overlap crosswalk | process integration and industrial basis | use only audited published subsets; no site-wide completeness claim |
| P1 | REQ-06 Swedish | full 212-row stream table, source mapping, stream IDs, units, boundary and permissions | large-scale process integration case | use aggregate targeting only; no stream-level reconstruction from figures |
| P1 | REQ-05 Suez | authorized anonymized S1 tables, process basis and permission | case-study comparison and source discrepancy resolution | preserve article values and discrepancies |
| P1 | REQ-04 EPA | missing non-CBI workbooks/spreadsheets/ACCDBs and itemized attachment status | public-sector completeness and emissions context | use already archived public assets; never seek/reconstruct CBI |
| P2 | REQ-07/08 Brazil/Preem-US | metadata, unit crosswalk, events, raw data where authorized | lineage and secondary comparison | keep publications separate; no inferred overlap |
| P2 | REQ-09/10/11/13 | Aramco, Azzawiya, NRCan rights, PINCHCO clarification | closes source-specific gaps/rights | keep source residuals and restrictions visible |

## 3. Immediate repository actions completed by this plan

- Normalize the evidence expected for every request.
- Keep all 13 existing requests at their evidence-backed statuses; drafts remain unsent.
- Define explicit fallback analysis so a denied request does not stop the public-data research.
- Prevent inappropriate substitutes: EPA emissions tables are not process-stream heat data; a distillation mini-plant is not a refinery; a digitized chart is not a raw historian; a published aggregate is not an independent time series.

## 4. Data package acceptance checklist

A delivery is not accepted as a usable historian cohort until all applicable items are present:

1. Original native export and source owner/authorization.
2. SHA-256 for each original file, immutable original retained separately from transformed derivatives.
3. Tag dictionary: tag, description, engineering unit, instrument/source, location and valid range.
4. Timestamp semantics: timezone, DST, cadence, gaps, duplicates, clock changes and resampling history.
5. Process boundary: plant/unit, exchanger IDs, hot/cold side, stream mapping and operating mode.
6. Process properties: flow basis, composition where available, Cp/enthalpy method, pressure and phase.
7. Fouling target definition: measured vs inferred vs model-derived; U/area/resistance basis and calculation equation.
8. Cleaning/maintenance events with event time, scope and evidence class.
9. Data-quality flags, missingness, sensor changes, calibration and bad-data treatment.
10. Train/validation/test chronology and any prior preprocessing or leakage.
11. Written licence/consent: analysis, derivative publication, redistribution, anonymization and retention.
12. Provenance manifest linking every derived column to its source fields and transformation.

Missing items are recorded as missing; they are not imputed into provenance.

## 5. What can be closed without external cooperation

- Public-source audit and citation verification.
- Recalculation of values already published in tables.
- Reproducible transcription QA with uncertainty.
- Data-rights classification and publication restrictions.
- Model/code review and synthetic unit tests, explicitly labelled as such.
- Independent internal arithmetic reproduction by a second code path.

## 6. What cannot be closed by desk research

- Confidential historian delivery.
- Permission from copyright/data owners.
- Author confirmation of source ambiguities.
- A genuinely independent human review.
- Independent cross-refinery validation without a qualifying external cohort.

## 7. Release gate

Until a qualifying raw cohort and written rights are obtained, manuscript claims must be limited to published-case-study synthesis, reproducible arithmetic/model benchmarking and clearly bounded methodological demonstrations. No claim of independent industrial validation, real-time historian validation, or broad refinery generalization is permitted.
