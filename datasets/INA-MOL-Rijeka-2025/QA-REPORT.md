# QA report — INA/MOL Rijeka 2025 source evidence

## Scope

Source-level review of the published industrial case, not row-level validation of the unavailable historian data.

## Checks performed

- Primary DOI and publisher article identified.
- Plant context restricted to INA/MOL Refinery Rijeka, as acknowledged by the authors.
- Single-exchanger boundary kept separate from the full refinery HEN.
- 61,170-record and 5-minute cadence statements transcribed as source-reported.
- Six process channels enumerated without inventing tag names.
- Four crude categories and six laboratory property classes recorded.
- 5,000-record initiation and 1,000-record blind-test windows recorded as the authors' modelling protocol.
- Approximate effectiveness, emissions and economic claims explicitly marked approximate.
- Related 2022 and 2025 publications cross-referenced without assuming identical rows or assets.
- Raw article PDF distinguished from raw plant data.

## Acceptance

**PASS — public source evidence and provenance register.**

## Not tested / unavailable

No raw process rows, timestamp sequence, tag dictionary, quality flags, calibration data, exact missing-value mask, laboratory sample timestamps, crude blending records, exchanger tag, cleaning work orders or independent energy-balance reconciliation were available. The source-reported preprocessing and model scores therefore cannot be independently reproduced.

## Key methodological controls for future acquisition

1. Preserve raw data and original missing values before any imputation.
2. Store local-mean imputation in separate columns with flags and window definitions.
3. Keep 5-minute process tags and laboratory assay samples as separate tables joined only through explicit sample/blend/time mapping.
4. Verify clean-state initiation interval against actual commissioning and maintenance records.
5. Use chronological evaluation, with a later untouched fouling interval and event-aware metrics.
6. Calculate uncertainty in (U) and (R_f) from flow, Cp, temperatures, area, LMTD and F.
7. Do not treat inferred (R_f), model-predicted clean outlet temperatures or emissions/economic estimates as directly measured values.
