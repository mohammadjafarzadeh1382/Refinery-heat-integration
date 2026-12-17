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


## Independent technical re-check of the published method (2026-12-17)

The full publisher article was re-read, including the process-data, model-development, results and data-availability sections.

### Confirmed source details
- The selected cycle contains 61,170 observations at five-minute intervals, from immediately after overhaul/cleaning to the next shutdown. The article describes a wider one-year history containing two regular-production periods separated by overhaul; do not call the selected 61,170-row cycle a complete one-year continuous series.
- The 5,000-point initiation period is an operator-informed assumption (about 2.5 weeks), not a directly measured clean-state label. The next 1,000 observations are used to observe the initial divergence; the paper explicitly says this interval is not a conventional independent test set for model-accuracy scoring.
- The remaining time series is deployed for trend monitoring. The article does not report a separate external refinery, exchanger, or independently collected validation series.
- Local-window mean imputation is described for short missing segments, but the raw missingness mask, exact windows, and original un-imputed series are not publicly supplied.
- The six laboratory property categories are density, BSW, asphaltenes, nitrogen, salt and water content. Their sample timestamps and alignment to the five-minute historian rows are not supplied as a public machine-readable table.
- The article calculates (R_f) from dirty and model-predicted clean overall heat-transfer coefficients; (R_f) is therefore inferred/model-dependent, not a directly measured channel.

### Engineering checks required before reproducing the results
1. The article writes both hot- and cold-side heat balances but the public paper does not provide the raw paired values needed to independently reconcile (Q_H) and (Q_C) over all observations. Do not mark the exchanger energy balance as validated.
2. The paper's effectiveness derivation sets (C_min = m_H c_{p,H}). This is a case-specific assumption that must be checked against both side heat-capacity rates using acquired data; it must not be generalized without verification.
3. The equations for (U) require specific heat capacity, area, correction factor and LMTD. The article reports the geometry and mean (F ≈ 0.985), but no row-level raw file or complete timestamp-aligned thermophysical-property table is public. Reproduction of the full row-level (U) and (R_f) series is therefore blocked.
4. Model metrics on the initial clean phase establish fit to that assumed initiation segment, not external validity under a different crude, exchanger, refinery or operating regime. The article itself notes that XGB extrapolation is weak outside its training range.
5. The reported approximately 175 t CO2 and EUR 12,000 impact are estimates based on assumed 95% furnace efficiency and assumed fuel-gas composition/calorific value/emission factor, not direct emissions monitoring or audited financial records.

### Final disposition
The repository's 16-row evidence register passes structural/provenance checks, but this is **source-evidence QA only**. No row-level historian QA, independent energy-balance reconciliation, model rerun, temporal validation or emissions recalculation has been performed because the underlying data and full preprocessing package are unavailable.

## Expanded methodology and published-metric audit (2026-12-17)

A separate detailed review is stored in [METHODOLOGY-REVIEW-2026-12-17.md](METHODOLOGY-REVIEW-2026-12-17.md), with arithmetic checks in [model-metric-reconciliation.csv](model-metric-reconciliation.csv).

New findings:
- Table 9 XGB-cold bins imply 98.48% within ±0.3 K, while the narrative states 95.1%; unresolved 3.38 percentage-point difference.
- Table 10 XGB-hot bins imply 89.90% within ±1 K, while the narrative states 83.6%; unresolved 6.30 percentage-point difference. The displayed bins contain 4,834 rather than 5,000 residuals.
- Table 8 LSTM-hot displayed bins contain 4,875 observations (97.72%); 114 residuals are not represented. Its displayed bins nevertheless imply 90.86% within ±1 K, consistent with the narrative 90.9%.
- Table 4 gives LSTM history length 2–25, while the methodology text gives 2–24. The selected model uses 12.
- The publication does not fully specify time-aware validation folds, preprocessing window direction, or crude-assay-to-historian alignment. These are open reproduction risks, not proven leakage.
- The model-derived fouling resistance is not an independent measured label; the six-channel schema has no pressure-drop channel, so hydraulic fouling cannot be independently validated.
- Feedstock/operating-condition confounding, the assumed C_min relation, and assumed furnace/fuel inputs for CO2/economic estimates remain explicit limitations.

These are publication-level arithmetic/method diagnostics only. No raw historian rows were acquired, no model was rerun, and no source value was changed.
