# Tehran refinery 2012 — industrial fouling dataset and moving-window ANN audit

**Audit date:** 2026-12-17  
**Purpose:** Extract the industrial dataset and method in Kashani et al. (2012), determine what is measured versus derived, inspect the validation scheme, and distinguish this field record from earlier laboratory-data ANN studies.

## 1. Primary source and provenance

**Citation:** Kashani, M. N., Aminian, J., Shahhosseini, S., & Farrokhi, M. (2012). “Dynamic crude oil fouling prediction in industrial preheaters using optimized ANN based moving window technique.” *Chemical Engineering Research and Design*, 90(7), 938–949. DOI: https://doi.org/10.1016/j.cherd.2011.10.013.

- Publisher article record: https://www.sciencedirect.com/science/article/abs/pii/S0263876211003984
- Accessible full-text mirror / rendered article text: https://www.academia.edu/26689668/Dynamic_crude_oil_fouling_prediction_in_industrial_preheaters_using_optimized_ANN_based_moving_window_technique
- The authors acknowledge Tehran Refinery Oil Company for supplying the plant data and Iranian Central Oil Field Company for financial support.
- The article reports data taken from the refinery distributed control system (DCS), not a public benchmark or laboratory rig.

**Dataset class:** Real industrial operating measurements from one refinery exchanger installation, with fouling resistance calculated from the measured thermal variables. It is an independent plant-data family relative to the Polish CDU 26-exchanger family and INA/MOL Rijeka studies, subject to future tag-level cross-source checks.

## 2. Asset and operating boundary

- Location: southern crude distillation unit (CDU), Tehran Oil Refinery.
- Refinery throughput: 120,000 bbl/day.
- Equipment: industrial shell-and-tube preheater comprising two 6 m shells in series.
- Pass arrangement: one shell-side pass and two tube-side passes.
- Tube-side fluid: crude oil.
- Shell-side fluid: iso-feed.
- The paper treats the two shells in series as one monitored preheater system for the fouling time series; it does not provide a public equipment tag or asset ID in the accessible text.

## 3. Process-data inventory

The authors report five DCS signals sampled every two hours over approximately six months:

| Signal | Side | Role |
|---|---|---|
| Inlet temperature | Shell / iso-feed | Measured thermal input |
| Outlet temperature | Shell / iso-feed | Measured thermal response |
| Inlet temperature | Tube / crude oil | Measured thermal input |
| Outlet temperature | Tube / crude oil | Measured thermal response |
| Volumetric flow rate | Tube / crude oil | Measured flow input |

Reported operating ranges:

| Variable | Reported range |
|---|---:|
| Crude tube-side inlet temperature | 186–210 °C |
| Iso-feed shell-side inlet temperature | 272–298 °C |
| Crude tube-side outlet temperature | 222–251 °C |
| Iso-feed shell-side outlet temperature | 226–258 °C |
| Crude tube-side volumetric flow | 641–854 m³/h |

The five measurements are channels/variables, not five observations. The paper does **not** state the exact number of rows or exact calendar start/end timestamps. A two-hour cadence over roughly six months is not sufficient to infer an exact row count because documented equipment events and a missing sensor interval interrupt operation.

### 3.1 Operational-event timeline

The article gives a relative-day event chronology over approximately 185 days:

| Relative day(s) | Event | Data-quality / process implication |
|---|---|---|
| 0 | Exchanger re-entered the preheat train after cross revamping | New operating-cycle boundary; should not silently be treated as an unchanged pre-revamp baseline |
| 1–144 | Major startup; light crude processed | Main initial operating segment |
| 145–146 | Minor shutdown; exchanger removed from the train for two days for welding | Maintenance intervention and process discontinuity |
| 147–175 | Process resumed | Post-welding continuation |
| 176–177 | Sensor unplugged; iso-feed flow-rate signal disappeared | Explicit missing-signal interval; retain as a quality/event flag |
| 178–185 | Process continued and data gathering resumed | Post-sensor-event record |

The event list is important for chronological validation and missing-data treatment. The paper does not disclose timestamp-level work orders, exact sensor tag, calibration records or how the unplugged iso-feed flow signal was handled in every derived calculation.

## 4. Measured inputs versus calculated fouling target

The target used by the ANN is not a direct deposit-thickness, deposit-mass or fouling-resistance sensor reading.

The article first calculates fouling resistance using an exchanger heat-transfer procedure based on the four shell/tube inlet/outlet temperatures and additional operational and geometrical information. It then uses this calculated resistance trajectory as the desired/model output. The paper states that the calculated resistance represents fouling on both tube and shell sides together; the model does not resolve separate tube-side and shell-side fouling targets.

The three online ANN input channels are explicitly identified as:
1. crude-oil tube-side volumetric flow rate;
2. crude-oil tube-side inlet temperature;
3. iso-feed shell-side inlet temperature.

The output is the calculated total fouling resistance / fouling behaviour. The two outlet temperatures are therefore used in constructing the historical target, while the online predictor is designed to work from the three available inlet/flow signals.

**Interpretation boundary:** The reported ANN errors measure agreement with the calculated Rf trajectory, not agreement with an independent deposit measurement. Because the target is derived from process measurements and thermal equations, it is a useful operational pseudo-label but not an independently measured ground truth. The three predictors also overlap with the physical inputs used in the target calculation; this is not automatically invalid for forecasting, but it must be disclosed when assessing model independence.

## 5. Moving-window ANN method

The authors argue that crude-oil fouling is monotonically increasing over a cycle and that a fixed recurrent model may extrapolate unrealistically when the training history has not yet represented the later ascending behaviour. Their approach uses a feed-forward ANN in a pseudo-dynamic input/output structure, updated as new measurements arrive:

- a fixed-length moving training window is retained;
- the newest data block is added;
- the oldest observations are discarded;
- the model is retrained/updated to follow slowly changing process dynamics.

### 5.1 Model structure and training

- One hidden layer.
- Five hidden neurons selected by the modified leave-one-out cross-validation / early-stopping procedure.
- Hyperbolic tangent activation.
- Twelve back-propagation training functions compared.
- Levenberg–Marquardt (LM) selected based on low prediction error and fast convergence.
- Up to 1,000 training epochs were used in the training-function comparison.
- A modified leave-one-out scheme partitions the initial training block into spans and rotates a validation span; early stopping is triggered when validation error rises over the specified sequential iterations.

### 5.2 Training and prediction-window scenarios

Sampling interval = 2 h. Thus the span sizes have direct time meanings:

| Span size | Equivalent time |
|---:|---:|
| 25 samples | 50 h |
| 50 samples | 100 h |
| 100 samples | 200 h |
| 250 training samples | 500 h |
| 500 training samples | 1,000 h |
| 1,000 training samples | 2,000 h |

Three training-block scenarios were evaluated: 1,000, 500 and 250 samples. For each, prediction spans of 25, 50 and 100 samples were compared. The best reported configuration is the shortest training block (250 samples = 500 h) with the shortest prediction span (25 samples = 50 h), which produces the largest training-to-prediction window ratio (TWPW = 10).

## 6. Reported performance

The article reports the following MRE values for the tested combinations:

| Training block | Prediction span | TWPW | Training MRE | Prediction MRE |
|---:|---:|---:|---:|---:|
| 1,000 | 25 | 40 | 12.32% | 14.06% |
| 1,000 | 50 | 20 | 13.24% | 16.58% |
| 1,000 | 100 | 10 | 15.83% | 17.69% |
| 500 | 25 | 20 | 11.02% | 12.85% |
| 500 | 50 | 10 | 11.97% | 13.73% |
| 500 | 100 | 5 | 12.41% | 13.95% |
| 250 | 25 | 10 | 6.62% | 8.07% |
| 250 | 50 | 5 | 7.35% | 9.55% |
| 250 | 100 | 2.5 | 12.32% | 14.06% |

The abstract rounds the best values to 6.61% training MRE and 8.06% prediction MRE. In time terms, the best table configuration uses the most recent 500 h of measurements to forecast the next 50 h with approximately 8% MRE. **The source contains an internal long-horizon reporting inconsistency:** Table 4 reports 14.06% prediction MRE for 250 training samples and 100 prediction samples (200 h at 2 h sampling), while the Results prose reports about 11% MRE for 200 h ahead and the Conclusions state about 11% for an extension to about 10 days. Retain the table result and narrative/conclusion result separately; do not silently select or average them.

The error reported is mean relative error on the calculated fouling trajectory. It is not RMSE in temperature, not error against an independent deposit mass, and not a demonstrated improvement in actual refinery energy consumption.

## 7. Methodological strengths and limitations

### Strengths

- Genuine industrial DCS time series, not synthetic or laboratory-only data.
- Real CDU asset and explicit physical boundary.
- Five routine process signals, with three predictors for online use.
- Documented two-hour sampling cadence and a six-month operating period.
- Acknowledges operational events and one missing sensor signal in the event timeline.
- Tests several training-window and prediction-window lengths rather than reporting one selected configuration only.
- Reports both training and prediction MRE for all nine combinations.

### Limitations and unresolved items

| Issue | Finding | Research consequence |
|---|---|---|
| Exact row count | Not reported in the accessible full text | Do not estimate or fabricate a row count |
| Absolute timestamps | Only relative day numbers and approximate six-month period | Cannot align with other refinery event records exactly |
| Asset/tag ID | No public tag crosswalk | One equipment family, but cannot map to other publications by tag |
| Independent Rf truth | Rf is calculated from thermal/process variables | Validate with deposit, inspection, cleaning or independent performance evidence where possible |
| Side-specific fouling | Combined shell/tube resistance only | Cannot train separate tube-side and shell-side fouling labels from this paper |
| Maintenance event | Two-day welding shutdown is reported; cleaning not explicitly identified | Do not label it as chemical/mechanical cleaning or complete fouling reset |
| Sensor gap | Iso-feed flow signal absent for days 176–177 | Missingness should be retained and its impact on Rf calculation assessed |
| External validation | One refinery, one exchanger installation, one six-month cycle | No cross-asset or cross-refinery generalization evidence |
| Window selection | Best configuration is selected on the same short record | Requires independent rolling-origin or later-cycle testing |
| Model stability | Accuracy degrades as prediction horizon increases | Long-horizon use requires uncertainty and drift monitoring |
| Data access | No row-level raw CSV or reuse licence identified | Not reproducible end-to-end from the paper alone |

The moving-window update strategy is a valuable precedent, but a modern reproduction should add strict blocked/rolling-origin validation, an untouched final time block, event-aware split boundaries, uncertainty intervals, sensor-gap stress tests, and an external exchanger/refinery test. A frozen clean-state reference should also be retained so adaptation does not absorb true fouling degradation into a drifting baseline.

## 8. Relationship to the earlier 2008 and 2009 ANN papers

Two earlier papers by Aminian and Shahhosseini are cited by the 2012 study and must not be automatically counted as the same Tehran historian dataset:

- Aminian & Shahhosseini (2008), “Evaluation of ANN modeling for prediction of crude oil fouling behavior,” *Applied Thermal Engineering*, 28(7), 668–674, DOI: https://doi.org/10.1016/j.applthermaleng.2007.06.022. The article evaluates ANN performance using previously published experimental fouling data (Panchal, Polley and Nasr); it is not evidence of a separate six-month Tehran DCS export.
- Aminian & Shahhosseini (2009), “Neuro-based formulation to predict fouling threshold in crude preheaters,” *International Communications in Heat and Mass Transfer*, 36, 525–531, DOI: https://doi.org/10.1016/j.icheatmasstransfer.2009.01.020. It derives a neuro-based threshold formulation from published experimental data sets; it is a method/model reference, not a new raw historian release.

The 2012 paper is therefore the field-data acquisition in this sequence: its Tehran DCS record is distinct from the earlier literature-compiled experimental datasets. No evidence was found that the six-month Tehran time series is the same data as the 2008/2009 experimental compilations.

## 9. Dataset-lineage classification

| Evidence item | Data character | Count treatment |
|---|---|---|
| 2008 Aminian & Shahhosseini | ANN model evaluated on previously published experimental fouling data | Method/model paper; no new Tehran field-data acquisition |
| 2009 Aminian & Shahhosseini | Neuro-based threshold formula trained/tested on published experimental data sets | Method/model paper; not a new raw historian family |
| 2012 Kashani et al. | Approximately six months of Tehran refinery DCS records for one two-shell series exchanger; 5 channels, 2-hour cadence | One independent industrial field-data family; raw rows not publicly released |
| 2012 thesis / other derivative descriptions | Need source-level identity and data-period comparison before being counted | Do not count as independent until verified |

## 10. Author-data acquisition checklist

A reproducible acquisition request should ask for:

- anonymized timestamped DCS records for all five channels;
- exact start/end timestamps, time zone and row count;
- the raw DCS tag names and engineering units;
- the iso-feed flow sensor gap details for relative days 176–177;
- source treatment of the two-day welding shutdown and any other operating interruptions;
- exchanger geometry and clean/design heat-transfer coefficient basis;
- exact heat-transfer equations and property correlations used to calculate Rf;
- precise definitions and order of all ANN input/output lags;
- the data partitions and moving-window update sequence, ideally with source code or parameter file;
- cleaning, inspection and deposit evidence, if available;
- written data-use, citation and redistribution conditions.

No author has been contacted by this audit. No raw Tehran DCS data were downloaded or committed.

## 11. Research use and validation recommendation

Use the published study as a real industrial reference for adaptive forecasting with coarse process historian cadence. Do not treat its plotted/calculated Rf curve as a downloadable raw target or claim that reproducing the reported 8% MRE proves field validation on another plant.

A future benchmark derived from an authorized data release should preserve:
1. event-aware chronological windows;
2. separate sensor inputs, calculated thermal variables and inferred Rf;
3. missingness around the sensor-unplugged interval;
4. post-welding operating transition;
5. the 50 h and 200 h forecast horizons;
6. external validation against a different exchanger/cycle;
7. independent inspection/cleaning evidence if a physical fouling label is required.

## 12. Sources

- Primary publisher article record: https://www.sciencedirect.com/science/article/abs/pii/S0263876211003984
- Accessible full-text rendering: https://www.academia.edu/26689668/Dynamic_crude_oil_fouling_prediction_in_industrial_preheaters_using_optimized_ANN_based_moving_window_technique
- Aminian & Shahhosseini (2008): https://doi.org/10.1016/j.applthermaleng.2007.06.022
- Aminian & Shahhosseini (2009): https://doi.org/10.1016/j.icheatmasstransfer.2009.01.020

## 13. Audit status

**Completed:** source-level extraction of asset, plant context, five process channels, sampling cadence, approximate coverage, reported operating-event sequence, temperature/flow ranges, three ANN inputs, derived Rf target, moving-window model configuration, all nine window-performance combinations, and validation limitations.

**Open:** exact row count and absolute dates, raw DCS data acquisition, source tag dictionary, independent fouling/deposit ground truth, and data reuse permission.
