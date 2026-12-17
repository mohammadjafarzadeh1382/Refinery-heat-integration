# Model-validation protocol — global refinery process-unit dataset v11

**Dataset:** Zenodo 18142145, version 11  
**Source crosswalk:** 1,062 unique refinery IDs  
**Intensity-cardinality audit:** 52 unique six-field vectors; 1,052 rows in repeated-vector groups (99.06%).

## 1. Intended task boundary

The v11 data are suitable for process-unit emissions baselining, regional/configuration stratification and decarbonization screening. They do not contain exchanger-level stream temperatures, flow rates, Cp, duties, exchanger tags, fouling resistance or transient historian data. Do not use this dataset to train or validate a heat-exchanger fouling predictor or to design a heat-exchanger network.

## 2. Predictor provenance

The six audited fields are:
- furnace/boiler CO2 intensity (kg/bbl);
- SMR CO2 intensity (kg/bbl);
- FCC CO2 intensity (kg/bbl);
- H2 output (kg/bbl);
- coke output (kg/bbl);
- RFG CO2 intensity (kg/bbl).

The associated paper describes its 2020 process-unit emissions baseline as PRELIM-model-based. The 1,062 refinery rows contain only 52 distinct six-field vectors; repeated vectors must be treated as shared model/archetype profiles, not independent measurements.

## 3. Leakage controls

1. Never use a random row split as the primary evaluation.
2. Create a stable SHA-256 group key from the six-field intensity vector.
3. For the primary evaluation, split by vector hash so identical vectors cannot occur in both train and test.
4. For configuration generalization, use leave-one-raw-configuration-out. Also purge from training any vector hash appearing in the held-out configuration.
5. For geographic transfer, use leave-one-region-out and purge shared vector hashes across the boundary.
6. If both configuration and region generalization are claimed, use a nested grouped design and report the number of unique groups retained in each fold.
7. Fit imputers, scalers, encoders, feature selection and calibration only on the training partition.
8. Keep the 2020 baseline and later scenario/cost series separate. Do not leak scenario outputs into baseline predictors.

## 4. Target-dependency audit

Before fitting a model, draw a dependency graph for the exact target. Total or cumulative refinery CO2 may be calculated from the same process-unit intensity fields and throughput assumptions. If so, using those intensities as predictors creates direct or near-direct target leakage. Do not treat high predictive scores under such a dependency as independent generalization.

## 5. Reporting

Report:
- random-split score only as a diagnostic baseline;
- vector-grouped performance;
- leave-one-configuration-out performance;
- leave-one-region-out performance;
- per-configuration and per-region macro averages;
- MAE, RMSE, R² and rank correlation, with uncertainty across folds;
- number of rows, unique vector groups, configurations and regions in every split.

## 6. Link to heat integration

The four efficiency measures mapped in PROCESS-UNIT-TECHNOLOGY-MAP.csv are relevant for prioritizing further data acquisition:
- distillation efficiency and CDU/VDU preheat-train recovery;
- flue-gas waste-heat recovery;
- circulating cooling-water optimization;
- furnace/boiler efficiency.

To translate any of these into a defensible heat-integration calculation, obtain exchanger-level streams, supply/target temperatures, mass flow, heat capacity, duty, pressure drop, exchanger geometry, operating constraints and cleaning/fouling history.

## 7. Release gate

No model trained on the six repeated intensity fields should be presented as plant-measurement prediction. A release requires a documented target dependency graph, grouped validation, source/model version pinning, and an explicit statement that results apply to the modelled 2020 baseline rather than real-time refinery operation.
