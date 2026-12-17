# Brazil 2025 — 25-exchanger refinery dataset and machine-learning audit

**Audit date:** 2026-12-17  
**Primary source:** Soares, A., Moret, M. A., Pinheiro, O., & Pessoa, F. L. P. (2025). “Computational Model to Optimize the Prediction of Fouling in the Deposition Process During Oil Pre-Processing in Heat Exchanger Networks Based on Machine Learning.” *Journal of Bioengineering, Technologies and Health*, 8(4), 363–369. DOI: https://doi.org/10.34178/jbth.v8i4.523.  
**Publisher landing page:** https://www.jbth.com.br/index.php/JBTH/article/view/523  
**Publisher PDF:** https://www.jbth.com.br/index.php/JBTH/article/download/523/454

## 1. Executive conclusion

The article reports an actual refinery historical measurement dataset from a southeastern Brazilian refinery:
- 25 shell-and-tube exchangers;
- seven heat-exchanger branches, A–G;
- period 2014-09-01 to 2021-07-25;
- 57,225 records stored in a CSV file;
- data described as confidential and not published as a downloadable raw dataset.

The article is a valuable **reported industrial dataset candidate** with multi-exchanger and multi-year scope. However, the methodological audit identifies important limits:

1. The source does not disclose the raw CSV, exchanger-level row allocation, exact timestamps/cadence, tag dictionary, units for every field, or cleaning-event log.
2. It reports inlet/outlet temperatures, hot/cold flow rates, operational global heat-transfer coefficients and Rf, but does not publish an exact field-level data dictionary or the complete equation/measurement provenance for Rf.
3. It says all columns except Rf form the predictor matrix. Since operational overall heat-transfer coefficients are included among those columns and are thermally related to fouling resistance, potential target leakage/circularity requires clarification. It is not possible to confirm the exact algebraic leakage path without the Rf and U field definitions.
4. Scaling is described before the train/test split. If scalers were fitted to all 57,225 rows before splitting, the test distribution leaks into preprocessing. The article does not document a train-only scaler fit.
5. The article reports an 80/20 split but does not specify a chronological split or provide date-separated test boundaries. Therefore future-time generalization is unverified.
6. The LSTM and hybrid model summaries show an input/sequence shape with a sequence dimension of one (None, 1, n_features). As presented, this does not demonstrate learning across a multi-step temporal window; the paper does not disclose how longer sequences were constructed.
7. All three models have low reported coefficients of determination, around 0.29–0.30. The DNN's R² is 0.3049; LSTM is 0.29458; hybrid is 0.29720.
8. The conclusion says DNN is more robust and more stable, but the Results section also says the hybrid performed better than the other two. This prose inconsistency needs correction or author clarification.

**Disposition:** retain as real-refinery evidence and a potential multi-exchanger data-access lead; do not treat the reported model metrics as strong predictive validation and do not claim the raw dataset has been acquired.

## 2. Plant and dataset boundary

| Field | Reported information |
|---|---|
| Country/region | Southeastern Brazil |
| Plant | One anonymized oil refinery |
| Network size | 25 shell-and-tube heat exchangers |
| Network structure | Seven branches: A, B, C, D, E, F and G |
| Record period | 2014-09-01 to 2021-07-25 |
| Record count | 57,225 rows/records, as reported by authors |
| Raw format | CSV created from source .ftr files |
| Access | Confidentiality is cited; no raw CSV or public supplement located |
| Asset-level distribution | Not reported |
| Exact sampling cadence | Not reported |
| Time zone / timestamps | Not reported |
| Cleaning-event log | Not supplied in article |

The 57,225 count is an article-reported record count, not a count that has been independently verified against the underlying CSV. Seven years of coverage must not be used to infer a cadence: records could be irregular, aggregated, or distributed unevenly among the 25 exchangers.

The refinery and exchanger IDs are not disclosed. The article does not establish whether the records are balanced across the branches, whether each exchanger has the same variables, or whether the records are one row per time point, one row per exchanger-time pair, or preprocessed/filtered observations.

## 3. Variables and target

The article identifies these measurement/operational variable classes:
- hot-fluid inlet temperature;
- hot-fluid outlet temperature;
- cold-fluid inlet temperature;
- cold-fluid outlet temperature;
- hot-fluid flow rate;
- cold-fluid flow rate;
- operational overall heat-transfer coefficients for hot and cold fluids;
- dependent variable Rf, described as a deposition/fouling coefficient.

Rf is the model target. The paper says all the other columns form X and Rf is y. It does not provide a complete variable list, exact units, tag meanings, time alignment or equation deriving Rf.

### 3.1 Target-provenance risk

The paper does not show whether Rf was measured, calculated from U, or imported from a prior engineering calculation. It does say the operational heat-transfer coefficients are in the data and that all non-Rf columns are predictors.

If the reported Rf is derived from one or both operational U values, then feeding U into the predictor matrix can make the target partly algebraically reconstructible. That would be acceptable only for a clearly defined soft-sensor/state-estimation task and only if independently validated; it would not demonstrate forecasting of future fouling. Since the full target equation and exact U field meanings are absent, this remains a **potential leakage/circularity risk, not a proven algebraic identity**.

Before using the data, require the authors to state:
- the exact mathematical definition and unit of Rf;
- whether Rf is directly measured, laboratory-estimated, or calculated;
- clean/reference U and how it is determined;
- whether Uhot and Ucold are overall U values, side-specific coefficients or separate equipment-level columns;
- whether all U values are calculated from the same temperatures/flows used as predictor fields;
- whether Rf and U are timestamp-aligned, lagged, smoothed or interpolated.

## 4. Preprocessing audit

The paper's reported preprocessing workflow is:

1. Read the CSV into a DataFrame.
2. Remove inconsistent values.
3. Remove rows with Rf ≤ 0, described as outside operating range or registration errors.
4. Define X as all columns except Rf and y as Rf.
5. Apply MinMaxScaler to 0–1.
6. Apply StandardScaler to center variables to mean zero and variance one.
7. Split into 80% training and 20% testing.
8. Use an internal validation split during training.

### 4.1 Scaling order and test leakage

The article explicitly places scaling before the 80/20 split in the text and flowchart. It does not say the scaler parameters are fitted only on the training partition.

If MinMaxScaler and StandardScaler were fitted on the complete dataset before splitting, statistics from the later test observations influenced the transformation used during model fitting. This is a preprocessing leakage path. The correction is to split first, fit each scaler only on X_train and y_train (as applicable), then transform validation and test using the frozen training-fit scalers.

The authors also do not explain why two successive transformations (MinMax followed by StandardScaler) were necessary, nor do they publish scaler parameters or the exact retained row count after Rf filtering.

### 4.2 Time-order leakage

The article says 80% training and 20% test, but it does not state that the split preserves chronological order. The flowchart says an 80/20 split without a temporal rule. Therefore:
- do not assume the test set is future data;
- do not compare the metric with chronological or leave-one-exchanger-out benchmarks as though split protocols were equivalent;
- treat temporal generalization as untested until raw timestamp order and split indices are supplied.

### 4.3 Filtering rows with Rf ≤ 0

Removing nonpositive Rf values may remove invalid calculations, but it can also remove:
- clean/near-clean states;
- post-cleaning resets;
- instrument-zero or calibration states;
- genuine negative values caused by measurement uncertainty around a clean reference.

The authors do not provide row IDs, distributions before/after filtering, counts removed, or a physical validation rule. A proper audit must retain all raw rows and add a rf_validity_flag rather than permanently deleting them. Cleaning events and reference-state uncertainty must be examined before classifying a nonpositive Rf as error.

## 5. Model architecture audit

The article compares three neural models.

### 5.1 DNN

- Two dense hidden layers plus linear output.
- First hidden layer: 64 neurons, ReLU.
- Dropout after the first dense layer.
- Second hidden layer: 32 neurons, ReLU.
- Further dropout.
- One linear output neuron for Rf.
- Model summary reports 2,945 parameters.

### 5.2 LSTM

- First LSTM layer: 64 units.
- Batch normalization and dropout.
- Second LSTM layer: 32 units.
- Batch normalization and dropout.
- Dense layer with 16 units.
- One linear output for Rf.
- Model summary reports 33,057 total parameters.

### 5.3 Hybrid LSTM–attention

- Two LSTM layers with 64 and 32 units.
- Batch normalization and dropout.
- Attention block concatenated with recurrent output.
- Dense layers with 16 and 8 units.
- One linear output for Rf.
- Model summary reports 33,697 total parameters.

### 5.4 Temporal-window concern

The LSTM model diagram reports the first recurrent output shape as (None, 1, 64) and its second recurrent layer output as (None, 32). The hybrid input shape is shown as (None, 1, 12). The visible input sequence length is one time step. Without a documented sliding-window construction, lag sequence or multi-step tensor, the recurrent layers do not establish that the models learn a meaningful temporal trajectory. They may function largely as nonlinear transformations of each record.

The authors should provide:
- exact X tensor shape after preprocessing;
- whether one row or multiple consecutive rows define one sample;
- sequence length, stride, forecast horizon and label alignment;
- whether windows cross exchanger boundaries;
- whether the model is trained separately by exchanger or across all 25;
- how the 80/20 split avoids placing overlapping windows from the same time range in both partitions.

## 6. Reported performance

The article reports:

| Model | MSE | RMSE | MAE | R² |
|---|---:|---:|---:|---:|
| DNN | 0.01835 | 0.13549 | 0.10743 | 0.3049 |
| LSTM | 0.01863 | 0.13649 | 0.10895 | 0.29458 |
| Hybrid | 0.01856 | 0.13624 | 0.10663 | 0.29720 |

Interpretation:
- R² around 0.30 indicates that the models explain only a modest fraction of the variation in the held-out target under the reported split.
- DNN has the best reported MSE/RMSE and R² by a small margin.
- Hybrid has the lowest MAE by a small margin.
- LSTM is slightly worse on every listed metric than DNN.
- The absolute RMSE/MAE cannot be interpreted physically until the unit and scaling/inverse-transform stage for Rf are specified.

### 6.1 Source prose inconsistency

The Results section says DNN has the best performance and training stability, then says the Hybrid model performed better than the other two. The Conclusion again says DNN is more robust and stable, with the Hybrid model improving representation but being more complex. The table supports DNN on MSE/RMSE/R² and Hybrid only on MAE. The source does not define a composite criterion by which Hybrid would be "better overall."

Use the tabulated metrics rather than the unqualified prose claim. This needs author clarification if the study is cited for a ranking of models.

## 7. Data behavior and event interpretation

The histogram shows most Rf values around 60–80, with lower groups around 10–20 and occasional high values near 90. The observation-index series contains oscillations, drops below 30 and abrupt decreases (one near index 2,000). The authors state these may represent cleaning, maintenance or abrupt operating changes.

Important:
- The observation-index plot is not a timestamped event log.
- The sudden decline cannot be assigned to cleaning unless matched with an actual maintenance record.
- The paper does not provide cleaning method, side cleaned, exchanger ID or confirmed reset dates.
- The series cannot be considered a labelled sequence of clean/fouled cycles solely from the figure.

## 8. Independence and lineage

This southeastern Brazil 25-exchanger study is a reported industrial data family distinct in its published scope from:
- the 2012 Tehran CDU single-preheater study;
- the Malaysian 2007 one-exchanger dataset;
- the Polish 26-exchanger CDU network family;
- the Japanese four-refinery cases;
- INA/MOL Rijeka studies.

However, no plant name or exchanger tags are disclosed. Another 2023 Brazilian CDU study (Apio et al.) acknowledges ANP/Petrobras and uses constrained extended Kalman filtering on an actual refinery preheat train, but the available publication details do not establish that it is the same refinery or historian data. Do not merge the two Brazil papers solely because they share country and industry; keep lineage as **possibly related Brazilian industry context, exact plant/data overlap unverified**.

## 9. Validation and reproduction protocol required before reuse

1. Preserve and checksum the original CSV; record file size, encoding, row count and exact columns.
2. Obtain timestamp, exchanger ID and process-branch identifiers; verify whether the 57,225 rows are time points or exchanger-time records.
3. Build an exchanger-level and time-level audit: counts by exchanger, branch, month, day, duplicate timestamps, gaps, non-monotonic periods and missing fields.
4. Preserve raw Rf values, add quality flags for nonpositive Rf, and review them against clean/maintenance periods.
5. Confirm Rf's equation, reference U, unit, source and uncertainty.
6. Audit Uhot/Ucold predictor columns for target leakage or circularity. Run a feature ablation excluding all variables used to calculate Rf.
7. Split in time before any preprocessing. Fit imputation, MinMaxScaler, StandardScaler, outlier detection and feature selection on training only.
8. Use chronological blocked/rolling-origin validation, leave-one-exchanger-out validation and leave-one-branch-out validation.
9. For sequence models, create windows entirely inside one exchanger and time segment; never allow overlapping input windows across train/test boundaries.
10. Compare persistence, linear regression, Ridge/ElasticNet, Random Forest/XGBoost, DNN, LSTM and hybrid with identical splits.
11. Report per-exchanger/branch results and confidence intervals, not only pooled global metrics.
12. Compare Rf predictions against an independently computed thermal indicator and, where possible, cleaning/inspection evidence.

## 10. Author data request

Request:
- anonymized original CSV and checksum;
- complete data dictionary with units and tag/asset/branch mapping;
- exact row counts before and after each preprocessing step;
- sampling cadence and timestamp/time-zone definition;
- definition, calculation and unit of Rf;
- clean/reference U values and their origin;
- equations and measurement provenance for Uhot/Ucold;
- cleaning and maintenance event log for each exchanger;
- exact train/test row indices or split rule and random seed;
- whether preprocessing scalers were fitted before or after splitting;
- scaler parameters and code;
- sequence length, stride, forecast horizon and model input tensor shape;
- full training code and hyperparameters;
- whether the LSTM was trained on one-row samples or genuine temporal windows;
- written rights for research use, publication and redistribution.

No author or data owner has been contacted by this audit. No raw CSV was downloaded or committed.

## 11. Status

**Completed:** publisher metadata and all seven pages of the article reviewed; plant/network scope, total record count, period, named variable classes, preprocessing order, 80/20 split, all three architectures, tensor-shape evidence, model metrics, event-interpretation limits and validation issues extracted.

**Open:** raw data acquisition, exact feature dictionary, per-exchanger row distribution, timestamps/cadence, Rf equation, scaler-fit code, sequence construction, event logs and data licence.
