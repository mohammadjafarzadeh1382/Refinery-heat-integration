# Methodology and published-metric audit — INA/MOL Rijeka 2025

**Review date:** 2026-12-17  
**Primary source:** Ujević Andrijić & Rimac (2025), *Sensors* 25(16), 4936. DOI: https://doi.org/10.3390/s25164936  
**Scope:** independent review of the published model-development protocol, internal metric tables, engineering assumptions and lineage. This is not a re-run of the unavailable historian data.

## 1. Dataset boundary

The study describes one TEMA AES shell-and-tube exchanger in the INA/MOL Rijeka CDU preheat-train context. Atmospheric residue is the hot-side fluid and reduced crude is the cold-side fluid. The paper reports 61,170 five-minute records for six process channels over slightly more than seven months after overhaul/cleaning and before the next shutdown. The wider source history is described as one year containing two production periods separated by overhaul; the selected 61,170-record cycle is not the whole one-year history.

The six channels are hot/cold inlet and outlet temperatures and hot/cold mass flow. The paper reports 207 m² area, 556 tubes, 4,877 mm tube length, 25.4 mm tube outside diameter, one shell pass, two tube passes and 13 baffles. Four anonymized crude types A–D and laboratory properties (density, BSW, asphaltenes, nitrogen, salt and water) are described. The laboratory samples are not published as timestamped rows aligned to the five-minute historian.

The raw process data are stated to be available on request. The public article contains descriptive statistics and plots, not the 61,170-row CSV. No timestamps, tag IDs, timezone, raw quality flags, calibration records, missingness mask or imputation windows are available in the repository.

## 2. Model-development protocol

The authors designate the first 5,000 records (nominally 17.36 days at five-minute cadence) as the initiation/clean phase based on discussions with refinery operators. The next 1,000 records (nominally 3.47 days) are used to observe the initial divergence. The paper explicitly says this 1,000-record interval is not a conventional independent test set for model-accuracy scoring; it is intended to identify the onset of deviation. The remaining period is used for deployment/trend monitoring.

For LSTM, the paper reports an 80/20 training-validation split within the first 5,000 points (4,000/1,000). It does not clearly document whether all validation and hyperparameter-selection operations are strictly chronological or whether any time-aware blocked/rolling-origin validation is used. The article reports KerasTuner searches over more than 1,000 configurations. For XGB, GridSearchCV is reported, but the precise fold construction and time-order constraints are not specified; the text also describes the selected configuration as minimizing training MSE. These omissions prevent a leakage-safe independent reproduction from the publication alone.

## 3. Internal published-metric reconciliation

The four error-frequency tables were checked arithmetically against their displayed bins:

- LSTM cold Table 6: 4,989 counts; displayed percentages sum to 100.00%. The central -0.3 to +0.3 K bins contain 4,759/4,989 = 95.39%, consistent with the text's statement that more than 95% are within ±0.3 K.
- LSTM hot Table 8: displayed bins contain 4,875 counts and 97.72% of 5,000. The bins from -1 to +1 K contain 4,533/4,989 = 90.86%, consistent with the stated 90.9%. The remaining 114 sequence residuals (2.28% of 5,000) are not represented in the displayed frequency bins; they are not silently assigned to any bin.
- XGB cold Table 9: counts total 5,000 and displayed percentages total 100.00%. The -0.3 to +0.3 K bins contain 4,924/5,000 = 98.48%, whereas the narrative states 95.1% within ±0.3 K. This 3.38 percentage-point difference is unresolved.
- XGB hot Table 10: displayed bins contain 4,834 counts and 96.68% of 5,000; 166 residuals (3.32%) are outside the displayed bins or otherwise unrepresented. The bins from -1 to +1 K contain 4,495/5,000 = 89.90%, whereas the narrative states 83.6%. This 6.30 percentage-point difference is unresolved.

The LSTM history-window range is also inconsistent: the model-development text states 2–24 historical observations (10–120 min), while Table 4 states 2–25 (the upper bound would nominally be 125 min at five-minute sampling). The selected best LSTM history length is 12 in Table 5. These discrepancies require author clarification; source values have not been edited.

## 4. Engineering and diagnostic limitations

1. **Clean-state assumption:** the first 5,000 records are operator-informed as initiation/clean, not independently labelled by inspection or a measured clean U baseline. An incorrect baseline contaminates every later inferred fouling value.
2. **Derived target:** the reported fouling resistance is calculated from dirty U and model-predicted clean U. It is not a directly measured sensor channel and is dependent on the model, heat-transfer equations and baseline assumption.
3. **Thermal-only observability:** the six process channels do not include pressure drop. The paper therefore cannot independently establish hydraulic restriction, deposit thickness or fouling location from the archived process-channel schema alone.
4. **Feedstock confounding:** four crude categories and laboratory property summaries are described, but sample dates and row-level blend alignment are not supplied. Changes in feed properties, flow, temperature, controls, bypasses or other operating conditions can also cause prediction residuals; without aligned event data, attribution of every residual to fouling is not independently demonstrated.
5. **Heat-capacity assumption:** the effectiveness derivation sets C_min = m_H c_p,H. This must be checked against both hot- and cold-side heat-capacity rates on acquired row-level data. It is not a general identity.
6. **Energy-balance verification:** paired row-level hot/cold measurements and aligned heat capacities are unavailable, so Q_H versus Q_C cannot be reconciled over the full series. Do not mark the exchanger energy balance as validated.
7. **Preprocessing reproducibility:** local-window mean imputation and outlier handling are described, but raw masks, exact window definitions and whether imputation windows use only past observations are not published. For online use, centered windows that use future observations would introduce look-ahead; the source does not provide enough detail to determine this.
8. **External validity:** no independent refinery, exchanger or separately collected validation campaign is reported in this study. Clean-phase fit and within-cycle trend detection do not establish cross-site generalization.
9. **XGB extrapolation:** the authors themselves report weaker performance outside the training feature range. This is material because feedstock and operating regimes change.
10. **Emissions/economics:** approximately 175 t CO2 and EUR 12,000 over two months are scenario estimates. They rely on assumed 95% furnace efficiency and assumed fuel-gas composition, calorific value and emission factor; they are not direct stack measurements or audited costs.

## 5. Lineage and independence

The 2022 *Heat Transfer Engineering* study (DOI 10.1080/01457632.2021.2016149) and the 2024-online/2025-issue *Petroleum Science and Technology* study (DOI 10.1080/10916466.2024.2399738) also acknowledge INA/MOL Rijeka and use industrial fouling-monitoring methods. The 2025 Sensors paper is a separate publication in the same refinery research lineage. Public evidence does not establish exact exchanger identity, row overlap or independent campaign boundaries across these publications. They must not be counted as independent refinery datasets until authors confirm asset tags and time windows.

## 6. Acceptance decision

**ACCEPTED:** source-attributed industrial single-exchanger evidence; five-minute time-series schema description; published model-method reference; author-request acquisition target.

**NOT ACCEPTED:** raw historian dataset; row-level energy-balance validation; independently measured fouling labels; hydraulic fouling validation; independent refinery validation; reproduced ML benchmark; verified emissions or cost measurements.

## 7. Required acquisition package

Request from the corresponding authors, separately for research use and redistribution permissions:

- original 61,170-row historian export with timestamps, timezone, original tag names, units and sensor locations;
- unmodified raw values, quality flags, calibration/maintenance records and separate cleaned/imputed data;
- outlier and missing-value masks, exact imputation code and window direction;
- exact 5,000/1,000 split indices, LSTM/XGB code, seeds, package versions, scaler fitting scope, CV fold definitions and model weights/configurations;
- crude assay sample dates, blend composition and mapping to the historian timeline;
- cleaning, overhaul, shutdown, bypass and process-change work orders;
- both-side Cp/property basis and any heat-balance reconciliation used by the authors;
- exchanger tag and confirmation of overlap/non-overlap with the 2022 and 2024/2025 Rijeka publications.

No raw data request has been sent by this audit. No surrogate rows or graph-digitized time series have been created.
