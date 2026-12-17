# Session log — deep review of Rijeka 2025 and Tehran 2012

**Date:** 2026-12-17  
**Repository:** Japharzadeh/Refinery-heat-integration

## Outputs
- `literature/DEEP-REVIEW-RIJEKA-2025-TEHRAN-2012-2026-12-17.md`
- Updated `literature/README.md`
- Updated `research-management/CURRENT-STATUS.md`

## Rijeka 2025 — full-text findings
- One industrial TEMA AES, Class R exchanger; atmospheric residue hot side and reduced crude cold side.
- 61,170 samples at 5-minute cadence, slightly more than seven operating months; six explicitly listed process channels.
- Four crude categories and six laboratory properties are described. The exact role of all laboratory properties as model input features is not explicit enough to assert.
- First 5,000 samples treated as clean initiation phase; 4,000 train / 1,000 validation; next 1,000 samples used to observe onset/divergence rather than conventional independent prediction accuracy.
- LSTM history span explored from 2 to 24 samples (10–120 min); XGB and epsilon-NTU compared.
- LSTM RMSE reported around 0.3 K cold-side and 0.8 K hot-side; R² around 0.99.
- Fouling resistance is derived as 1/U_fouling - 1/U_clean from measured and model-predicted outlet temperatures; it is not an independent sensor label.
- Single exchanger and one cycle limit external validity. Data are available on request, not openly downloadable.
- Paper's CO2/cost estimates rely on assumed furnace efficiency and fuel-gas properties.

## Tehran 2012 — accessible publisher findings
- Southern CDU of Tehran Oil Refinery, throughput stated as 120,000 bbl/day; two 6 m shells in series.
- Five measured signals are identified: four inlet/outlet temperatures and tube-side crude volumetric flow; two-hour sampling.
- ANN with one hidden layer and five neurons; moving-window online update; modified leave-one-out with early stopping.
- MRE: 6.61% training and 8.06% prediction; next-50-hour fouling-rate MRE around 8%.
- Full sample count, exact date span and complete window/lag table were not accessible in publisher snippet and remain unreported.

## Technical interpretation
- Rijeka demonstrates a clean-state virtual-sensor method.
- Tehran demonstrates adaptive moving-window modeling for monotonic fouling.
- Proposed the independent refinery-fouling project design keeps a frozen clean reference and a separately versioned adaptive model; adaptive updates must not silently absorb fouling into the clean baseline.
- Derived Rf must not be used as if it were independent ground truth when generated from the same model's outlet predictions.
- Validation must separate chronological forecasting accuracy, fouling-onset detection and physical Rf estimation.

## Next actions
1. Obtain permitted full text for Tehran 2012 and extract exact rows, dates, features, lags, window scenarios and tables.
2. Check 2024-online/2025-issue Rijeka study lineage against the 2025 Sensors paper.
3. Request Rijeka raw data and a feature/data dictionary from corresponding authors.
4. Identify independent cleaning/inspection or deposit measurements to validate derived Rf.
5. Build a data-tag crosswalk for the refinery datasets already archived in the repository.

## Status
Deep review of Rijeka full text: complete for accessible text.  
Tehran full-text extraction: incomplete.  
Raw-data reproduction: not performed.  
Systematic review: still in progress.
