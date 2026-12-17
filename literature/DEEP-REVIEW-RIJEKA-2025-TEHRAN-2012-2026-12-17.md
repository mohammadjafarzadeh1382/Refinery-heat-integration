# Deep technical review: Rijeka 2025 and Tehran 2012 refinery fouling studies

**Review date:** 2026-12-17  
**Repository:** Japharzadeh/Refinery-heat-integration  
**Purpose:** Extract reproducible methodological details, identify validation weaknesses and translate defensible elements into the this study refinery-fouling research plan.

## 1. Rijeka refinery study — Sensors (2025)

**Citation:** Ujević Andrijić, Ž., & Rimac, N. (2025). *Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting*. Sensors, 25(16), 4936. DOI: https://doi.org/10.3390/s25164936  
**Full text:** https://www.mdpi.com/1424-8220/25/16/4936  
**Data provenance:** INA/MOL Rijeka refinery operational history database, acknowledged by the authors; raw data available on request from corresponding authors.

### 1.1 Equipment and process boundary

- One industrial horizontal TEMA AES, Class R shell-and-tube exchanger in a CDU preheat-train service.
- Hot side: atmospheric residue; cold side: reduced crude.
- Reported area: 207 m²; 556 tubes; tube length 4,877 mm; tube outside diameter 25.4 mm; shell diameter 940 mm.
- One shell pass and two tube passes; 13 baffles at 250 mm spacing.
- The study analyzes one exchanger over one post-overhaul operating cycle, not the whole refinery train.

### 1.2 Data inventory

| Item | Reported value |
|---|---|
| Process observations | 61,170 |
| Sampling interval | 5 minutes |
| Effective operating coverage | Slightly more than 7 months |
| Process channels | 6 |
| Hot-side channels | Hot inlet temperature, hot outlet temperature, hot mass flow |
| Cold-side channels | Cold inlet temperature, cold outlet temperature, cold mass flow |
| Crude feed categories | A, B, C, D (C and D are blends incorporating A) |
| Laboratory properties | Density, BSW, asphaltenes, nitrogen, salt and water |
| Raw data release | Available on request; not openly downloadable in the paper |

The paper reports four crude categories and laboratory statistics. It does not clearly establish in the accessible model description that all six laboratory properties were actually used as model input features. Therefore, distinguish **properties collected/reported** from **predictor features confirmed to be fed into LSTM/XGB**. The six process channels are explicitly enumerated.

### 1.3 Preprocessing and clean-baseline selection

- The post-overhaul cycle was selected to cover operation from commissioning after cleaning to the next shutdown/overhaul.
- The authors selected the first 5,000 samples as the initiation/clean-baseline phase based on discussion with refinery operators.
- 5,000 samples × 5 minutes = 25,000 minutes = approximately 17.36 days, consistent with the paper's "about two and a half weeks".
- The next 1,000 samples equal approximately 3.47 days and were designated a blind early-fouling observation period.
- Short local missing-value gaps were imputed with the local-window mean.
- Trends were visually and statistically inspected; authors distinguish real operating transitions lasting over 10 samples (>50 minutes) from apparent outliers.
- Four crude categories were processed during the period. Their transitions affect flow and temperature distributions.

**Reproducibility gap:** exact missing-value counts, outlier thresholds, exact time boundaries, and a complete machine-readable feature-to-model mapping are not published as a downloadable dataset.

### 1.4 Model architecture and training

**LSTM**
- Separate outlet-temperature prediction models are described for hot and cold streams.
- Single hidden LSTM layer was selected for the explored architecture.
- Historical input length varied from 2 to 24 samples, equivalent to 10–120 minutes.
- Hidden units searched from 5 to 250 in increments of 5.
- Activations examined: tanh, sigmoid and ReLU.
- Dropout was evaluated; optimizers compared: SGD and Adam.
- KerasTuner used 50 trials for each selected historical input length, with more than 1,000 combinations reported.
- First 5,000 points were split into 4,000 training and 1,000 validation samples (80/20).

**XGBoost**
- GridSearchCV used a nine-parameter grid.
- XGB trained on the same initial clean-phase data and predicted outlet temperatures.
- The paper reports better fit metrics on development data and shorter training time than LSTM, but weaker extrapolation outside the training feature/target range.

**Computing environment**
- Python 3.12.3; NumPy 1.26.4; pandas 2.3.0; scikit-learn 1.5.0; XGBoost 2.0.3; Keras 3.3.3; Matplotlib 3.9.0.
- Windows 10, Intel i5-9400F, 8 GB RAM; no GPU acceleration.

### 1.5 Target construction and fouling-resistance calculation

The ML target is not a directly measured fouling resistance. The models estimate clean-state outlet temperatures. The authors then calculate:

1. Dirty/observed overall heat-transfer coefficient from measured outlet temperatures.
2. Clean-reference overall heat-transfer coefficient from model-predicted outlet temperatures.
3. Fouling resistance from the difference of reciprocal heat-transfer coefficients.

The paper defines:

`Rf = 1/U_fouling - 1/U_clean`

with units of m²·K/W (equivalently W⁻¹·m²·K).

This distinction is essential: the reported Rf trajectory is a **model-derived indicator**, not an independently instrumented or gravimetrically measured fouling label. The paper reports an ending value around 0.004 m²·K/W and an effectiveness decline of about 20%.

### 1.6 Reported performance

- LSTM hot outlet temperature: RMSE approximately 0.8 K; R² approximately 0.99.
- LSTM cold outlet temperature: RMSE approximately 0.3 K; R² approximately 0.99.
- Cold-side LSTM development errors are mostly within ±0.3 K; hot-side errors are wider, with over 90% within ±1 K.
- During long deployment, hot-side residual reaches approximately −27 K; authors interpret this as stronger hot-side heat-transfer degradation.
- XGB has excellent development fit but struggles with operating conditions outside the training range; local peaks appear in derived Rf.
- ε-NTU gives a noisier fouling trend and is retained as a simpler baseline.
- Authors estimate approximately 175 t additional CO₂ and EUR 12,000 over the analyzed period; this estimate depends on assumed furnace efficiency (95%), assumed fuel-gas composition and emission factor, rather than a directly measured incremental fuel/emissions meter.

### 1.7 Critical methodological audit

| Issue | Assessment | Consequence for this study |
|---|---|---|
| Single exchanger | External validity limited | Do not claim cross-exchanger generalization |
| Clean baseline = first 5,000 samples | Operator-informed but not independently labeled by direct deposit measurement | Test baseline sensitivity and cleaning-event evidence |
| Validation split | Paper states 80/20 but does not clearly document chronological separation or shuffle policy in accessible text | Do not treat 4,000/1,000 as proof of time-forward generalization |
| Following 1,000 points | Used to detect onset/divergence, not a conventional independent temperature-prediction accuracy test | Report onset-detection performance separately from regression accuracy |
| Rf target | Derived from model-estimated clean U and measured dirty U | It is not ground truth; propagate model and thermophysical uncertainty |
| Laboratory features | Properties collected, but their exact role as model inputs is not sufficiently explicit | Keep metadata and actual predictors separate in data dictionary |
| Missing-value treatment | Local mean imputation can smooth short transients | Compare with forward interpolation, model-based imputation and missingness masks |
| One operating cycle | No second post-cleaning cycle or second exchanger in the study | Validate across cycles, crude blends and equipment |
| Economic/emissions estimate | Several assumed factors | Treat as scenario estimate, not direct measured saving |
| No raw public data | Reproduction limited | Seek author permission and record request status |

## 2. Tehran refinery study — Chemical Engineering Research and Design (2012)

**Citation:** Kashani, M. N., Aminian, J., Shahhosseini, S., & Farrokhi, M. (2012). *Dynamic crude oil fouling prediction in industrial preheaters using optimized ANN based moving window technique*. Chemical Engineering Research and Design, 90(7), 938–949. DOI: https://doi.org/10.1016/j.cherd.2011.10.013  
**Publisher record:** https://www.sciencedirect.com/science/article/abs/pii/S0263876211003984

### 2.1 Equipment and operating context

- Industrial shell-and-tube exchanger in the southern CDU of Tehran Oil Refinery.
- Refinery throughput stated as 120,000 bbl/day.
- Two shells, each 6 m long, in series.
- Shell-side and tube-side pass arrangement is reported as one and two passes, respectively.
- Study acknowledges Tehran Refinery Oil Company as data provider.

### 2.2 Available process measurements

The full article identifies five plant DCS channels, sampled every two hours over approximately six months / 185 relative operating days:

| Measured channel | Stream | Reported range |
|---|---|---:|
| Inlet temperature | Shell-side iso-feed | 272–298 °C |
| Outlet temperature | Shell-side iso-feed | 226–258 °C |
| Inlet temperature | Tube-side crude oil | 186–210 °C |
| Outlet temperature | Tube-side crude oil | 222–251 °C |
| Volumetric flow | Tube-side crude oil | 641–854 m³/h |

The five measurements are DCS input signals, not five observations. The publisher/full-text sources confirm a two-hour cadence and about six months of coverage; they do not disclose the exact number of rows or absolute calendar start/end timestamps. Crude properties and a public historian tag dictionary are not specified as available data files.

### 2.3 Operating-event chronology and data quality

The article gives this relative-day sequence:

| Relative day(s) | Event | Relevance to data handling |
|---|---|---|
| 0 | Exchanger re-entered the preheat train after cross-revamping | New operating-cycle boundary; process configuration may differ from the pre-revamp period |
| 1–144 | Major startup, light crude processed | Main initial operating segment |
| 145–146 | Minor shutdown; exchanger taken out of the train for two days for welding | Maintenance/process interruption, not a cleaning event |
| 147–175 | Process resumed | Post-welding continuation |
| 176–177 | Sensor unplugged; iso-feed flow-rate signal disappeared | Explicit two-day missing-signal interval |
| 178–185 | Operation and data gathering continued | Post-sensor interruption |

Thus the time axis runs to approximately 185 days. It does not provide absolute timestamps or an exact row count. The two-day welding event must not be labelled as exchanger cleaning or a clean-state reset. The missing iso-feed flow signal should be represented explicitly rather than silently interpolated or ignored.

The accessible article does not provide a complete row-level historian file, raw DCS tag names, sensor calibration history, exact timestamp convention, pressure-drop tags, cleaning work orders or data redistribution licence.

### 2.4 Fouling-resistance target construction

The ANN output is a fouling-resistance / fouling-behaviour series calculated from the four inlet/outlet temperatures and exchanger/process information. It is not a direct instrument measurement of deposit mass, thickness or resistance. The reported target combines tube-side and shell-side fouling; the article does not supply two independently measured side-specific targets.

The online ANN uses three input variables: tube-side crude-oil volumetric flow rate, tube-side crude-oil inlet temperature and shell-side iso-feed inlet temperature. The outlet temperatures participate in construction of the thermal fouling target but are not part of this three-variable online input set. The model therefore estimates a process-derived engineering target (pseudo-label), not independent physical ground truth. Report model error as agreement with calculated Rf, not with a direct deposit assay.

### 2.5 Modeling method

- Feed-forward ANN with one hidden layer and five neurons in the optimized structure.
- Moving-window training/update strategy: model is automatically updated when a new block of measurements becomes available.
- Designed for slowly changing and monotonically increasing fouling behavior.
- Authors argue that a fixed recurrent model may extrapolate implausibly for monotonic fouling trajectories; adaptive updating can capture changing dynamics.
- A modified leave-one-out cross-validation procedure and early stopping were used for model-structure selection.
- Training-window/prediction-window ratios (TWPW) were compared across scenarios.
- 2-hour sampling means a 50-hour prediction horizon corresponds to 25 sampling intervals.

### 2.6 Training/prediction windows and reported results

Sampling cadence is 2 h. The tested block sizes therefore correspond to 25 samples = 50 h, 50 samples = 100 h, 100 samples = 200 h, 250 samples = 500 h, 500 samples = 1,000 h and 1,000 samples = 2,000 h.

Three training windows (1,000, 500 and 250 samples) and three prediction spans (25, 50 and 100 samples) were compared:

| Training samples | Prediction samples | TWPW | Training MRE | Prediction MRE |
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

The best table configuration is 250 samples (500 h of recent history) predicting the next 25 samples (50 h), with prediction MRE 8.07% (the abstract rounds this to about 8.06%). With a 50-sample / 100-h forecast, the best reported prediction MRE is 9.55%; for a 100-sample / 200-h forecast, the table reports 14.06%. **The article is internally inconsistent at longer horizons:** its Results prose reports about 11% MRE for a 200-h prediction, and its Conclusions state about 11% for an extension to about 10 days. These are not equivalent to the Table 4 value of 14.06% for the 200-h span. Preserve both primary-source claims and flag the discrepancy; do not harmonize them without author clarification.

The reported metric is MRE against the calculated Rf target. It is not temperature RMSE or error against deposit mass/thickness measured independently. The article describes multi-step-ahead prediction and updating as new measurements arrive.

### 2.7 Model structure and training details

- Feed-forward ANN with one hidden layer and five neurons.
- Hyperbolic-tangent activation.
- Twelve back-propagation training functions compared; Levenberg–Marquardt selected for performance/convergence.
- Modified leave-one-out validation and early stopping used for model-structure selection.
- The moving-window approach appends the newest measurements and discards the oldest samples before updating the model.

### 2.8 Critical methodological audit

| Issue | Assessment | Consequence for this study |
|---|---|---|
| Industrial refinery data | Strong field relevance | Valuable independent methodological precedent |
| Sparse signals | Only a few routine process measurements | Practical for plants with limited instrumentation |
| Two-hour cadence | Coarse relative to 5-minute Rijeka data | Model cadence must match source process and prediction horizon |
| Moving-window updates | Explicit adaptation to gradual drift | Candidate for online/periodic retraining, with safeguards |
| Window-size sensitivity | TWPW scenarios are central to results | Tune window length and horizon using chronological validation |
| Exact timestamps and total row count | Approximately 185 relative days, but exact rows and absolute dates are not reported | Do not infer a row count from the cadence or figure axis |
| Modified leave-one-out | Not equivalent to a modern untouched chronological test block | Add rolling-origin, forward-chaining and a final holdout cycle |
| One refinery/exchanger case | Generalization still limited | Require validation on separate assets/sites |\n| Derived Rf target | Based on thermal measurements and design/process calculations | Treat as a pseudo-label; seek independent inspection/deposit evidence |\n| Day 145–146 shutdown | Two-day welding removal, not a documented cleaning | Do not reset the fouling label as clean |\n| Day 176–177 gap | Iso-feed flow signal lost after sensor unplugging | Preserve signal-missingness and quantify calculation impact |

## 3. Direct comparison

| Dimension | Rijeka 2025 | Tehran 2012 |
|---|---|---|
| Data cadence | 5 min | 2 h |
| Data volume | 61,170 points | Exact row count not reported; ~185 relative days |
| Equipment | One TEMA AES exchanger | Two 6 m shells in series |
| Inputs | Six process channels; lab properties collected, predictor use not fully explicit | Five DCS signals; three online ANN predictors (crude flow, crude inlet T, iso-feed inlet T) |
| Main prediction | Clean outlet temperatures, then derived fouling indicator | Fouling resistance / fouling behavior |
| Model | LSTM and XGBoost; ε-NTU baseline | Feed-forward ANN, moving window |
| Adaptation | Clean reference trained initially; monitor residual drift | Periodic/online model updating |
| Validation | 4,000/1,000 development split plus 1,000 early-fouling observation segment; temporal split details need scrutiny | Modified leave-one-out and early stopping; prediction subset |
| Reported error | LSTM RMSE ~0.3 K cold, ~0.8 K hot | MRE ~8.06% prediction |
| Main weakness | Derived Rf and one exchanger; no independent raw public dataset | Derived combined shell/tube Rf; no absolute timestamps/row count; event-aware chronological validation limited |

## 4. Methodological synthesis for this study

The two papers support complementary, not competing, modeling strategies:

- Rijeka pattern: **clean-state virtual sensor**. Train on verified clean operation, estimate expected outlet temperatures, calculate residuals and derive fouling indicators.
- Tehran pattern: **adaptive moving-window model**. Update the predictor as new process data arrive to follow non-stationary fouling dynamics.
- Recommended this study architecture: maintain a frozen clean-reference model and a separately versioned adaptive model. Never let the adaptive model silently absorb fouling degradation into its new baseline.
- Add a physics/data-quality gate before either model: energy-balance residual, sensor plausibility, operating-regime flag, missingness and crude-batch identity.
- Maintain distinct outputs: (a) outlet-temperature forecast error, (b) fouling-onset alarm, (c) derived Rf estimate with uncertainty, (d) trend/rate estimate, and (e) cleaning decision support.
- Do not use the derived Rf from the same model as a supervised ground-truth target for that model. It can be an indicator or pseudo-label, but independent labels or independent physical constraints are needed for validation.

## 5. Proposed this study experiment protocol

### 5.1 Data schema

Minimum required columns per exchanger and timestamp:
- timestamp, exchanger_id, operating_cycle_id, cleaning/overhaul event and event confidence;
- hot_inlet_T, hot_outlet_T, cold_inlet_T, cold_outlet_T;
- hot_mass_flow, cold_mass_flow (or volumetric flow plus density);
- pressure_drop_hot and pressure_drop_cold where available;
- crude_batch_id and laboratory properties with sample timestamp / validity interval;
- sensor_quality_flag, missingness_flag, operating_mode, throughput;
- source_value, source_unit, normalized_value, normalized_unit, provenance and derivation formula.

### 5.2 Modeling sequence

1. Data audit and tag alignment; do not impute across shutdowns, cleaning events or crude-batch boundaries.
2. Energy-balance and sensor gross-error checks; quarantine physically inconsistent segments without deleting raw values.
3. Establish clean periods using documented cleaning/overhaul evidence and stable post-startup conditions.
4. Fit simple baselines first: persistence, linear/regularized regression, random forest/gradient boosting.
5. Fit LSTM/GRU only if chronological validation shows meaningful improvement over simpler baselines.
6. Implement a separate moving-window candidate with controlled update rules and rollback.
7. Derive Rf using the same area, LMTD correction, heat-capacity and sign conventions; propagate uncertainty in Cp, flow, temperatures and model predictions.
8. Validate using forward-chaining/rolling-origin splits; reserve a later operating period and, if possible, a different exchanger as untouched tests.
9. Evaluate separately by crude batch, operating regime, fouling stage and post-cleaning cycle.
10. Evaluate alarms (precision, recall, false alarms per day, detection lead time) separately from regression (MAE, RMSE, bias, R²) and Rf trend (monotonicity where physically expected, reset behavior after cleaning, uncertainty coverage).

### 5.3 Essential ablations

- Without laboratory crude properties vs with timestamp-aligned laboratory properties.
- Fixed clean model vs adaptive moving-window model.
- LSTM vs XGBoost/LightGBM vs linear baseline.
- Temperature residual only vs residual + heat-balance + pressure-drop indicators.
- Local-mean imputation vs missingness-aware handling.
- Single operating cycle vs cross-cycle transfer.
- Single exchanger vs cross-exchanger transfer.

## 6. Open questions and unresolved evidence

1. Obtain authorized raw Tehran DCS data or author clarification for exact row count, absolute timestamps, full tag dictionary, and treatment of the days 176–177 iso-feed flow gap; the accessible full text and all nine window-scenario table results have now been extracted.
2. Obtain raw Rijeka data and feature dictionary from corresponding authors; confirm whether lab properties were model inputs or contextual analyses only.
3. Check whether the 2024-online/2025-issue Petroleum Science and Technology study shares the same Rijeka exchanger and historian lineage. Do not count it as a separate independent plant dataset until resolved.
4. Seek independent cleaning/inspection records or deposit measurements to validate derived Rf.
5. Resolve whether pressure-drop data are available for the selected refinery datasets.
6. Record data-access correspondence; an author-request statement in a paper is not evidence that access has been granted.

## 7. Source references

- Rijeka 2025 full text: https://www.mdpi.com/1424-8220/25/16/4936
- Rijeka PubMed record: https://pubmed.ncbi.nlm.nih.gov/40871800/
- Tehran 2012 publisher record: https://www.sciencedirect.com/science/article/abs/pii/S0263876211003984
- Tehran 2012 DOI: https://doi.org/10.1016/j.cherd.2011.10.013
- Secondary ANN review noting three Tehran model inputs: https://www.sciencedirect.com/science/article/pii/S0263876211003984 (publisher page's cited/recommended literature excerpt; full primary-text confirmation still required).

## 8. Review status

- Rijeka paper: publisher full text reviewed; methods, data, split, formulas and limitations extracted.
- Tehran paper: full accessible article text reviewed; equipment, five DCS signals, ranges, relative-day events, three ANN inputs, derived Rf target, architecture and all nine window-scenario results extracted. Exact row count, absolute dates and raw data remain unavailable.
- Independent reproduction: not performed; raw datasets unavailable.
- Novelty: no novelty claim established.
- Next step: obtain permitted raw Tehran and Rijeka historian extracts or written data-access decisions; then build a tag-to-schema crosswalk and leakage-safe temporal benchmark.


## 9. Additional lineage check — Petroleum Science and Technology (online 2024 / issue 2025)

**Citation:** Rimac, N., & Ujević Andrijić, Ž. *Monitoring of heat exchangers in preheat trains using neural networks*. Petroleum Science and Technology, 43(19), 2609–2627. DOI: https://doi.org/10.1080/10916466.2024.2399738. Published online 8 September 2024.

Publisher abstract and institutional publication records confirm:
- Same two authors as the Sensors 2025 study.
- Same INA/MOL Refinery Rijeka acknowledgement.
- Same clean-outlet-temperature virtual-sensing objective.
- Same derived fouling-resistance trend and approximately 20% effectiveness decline.
- Includes neural-network models and a moving-window neural network.

**Lineage decision:** These are very strong indicators of a closely related Rijeka evidence family and likely overlapping plant campaign, but the available abstracts do not prove that the exact same exchanger tags, time range or 61,170 rows were reused. Until full-text comparison of equipment, dates, sample count and figures is complete, count them as **one potentially overlapping industrial evidence family**, not two independent refinery datasets. The 2025 Sensors paper adds explicit LSTM/XGB comparison and a detailed 61,170-point description; the 2024-online paper appears to cover an earlier/parallel neural-network and moving-window analysis.

A further related 2022 paper by the same research group was identified: *Fouling Detection in Industrial Heat Exchanger Using Number of Transfer Units Method, Neural Network, and Nonlinear Finite Impulse Response Models*, Heat Transfer Engineering, 43(21), 1852 (DOI: https://doi.org/10.1080/01457632.2021.2016149). It should be reviewed next to establish whether it also belongs to the same refinery/exchanger data lineage.

