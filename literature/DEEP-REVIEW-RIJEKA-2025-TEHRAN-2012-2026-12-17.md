# Deep technical review: Rijeka 2025 and Tehran 2012 refinery fouling studies

**Review date:** 2026-12-17  
**Repository:** Japharzadeh/Refinery-heat-integration  
**Purpose:** Extract reproducible methodological details, identify validation weaknesses and translate defensible elements into the the independent refinery-fouling project refinery-fouling research plan.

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

| Issue | Assessment | Consequence for the independent refinery-fouling project |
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

The publisher abstract/snippet identifies five measured process signals:
- Shell-side inlet temperature.
- Shell-side outlet temperature.
- Tube-side inlet temperature.
- Tube-side outlet temperature.
- Crude-oil volumetric flow rate on the tube side.

The paper's sampling interval is stated as 2 hours. A secondary review of ANN applications reports three network inputs—tube-side crude flow, tube-side inlet temperature and shell-side inlet temperature—and a single fouling-resistance output (Rfo). The exact full feature/lag matrix should be confirmed from the full article before coding an exact reproduction.

**Not established from accessible publisher text:** total row count, calendar start/end dates, missingness, crude assays, cleaning-event labels, pressure-drop measurements and raw-data availability.

### 2.3 Modeling method

- Feed-forward ANN with one hidden layer and five neurons in the optimized structure.
- Moving-window training/update strategy: model is automatically updated when a new block of measurements becomes available.
- Designed for slowly changing and monotonically increasing fouling behavior.
- Authors argue that a fixed recurrent model may extrapolate implausibly for monotonic fouling trajectories; adaptive updating can capture changing dynamics.
- A modified leave-one-out cross-validation procedure and early stopping were used for model-structure selection.
- Training-window/prediction-window ratios (TWPW) were compared across scenarios.
- 2-hour sampling means a 50-hour prediction horizon corresponds to 25 sampling intervals.

### 2.4 Reported results

- Training-subset mean relative error (MRE): approximately 6.61%.
- Prediction-subset MRE: approximately 8.06%.
- Fouling-rate prediction over the next 50 hours: approximately 8% MRE.
- The article describes multi-step-ahead prediction and online updating.

### 2.5 Critical methodological audit

| Issue | Assessment | Consequence for the independent refinery-fouling project |
|---|---|---|
| Industrial refinery data | Strong field relevance | Valuable independent methodological precedent |
| Sparse signals | Only a few routine process measurements | Practical for plants with limited instrumentation |
| Two-hour cadence | Coarse relative to 5-minute Rijeka data | Model cadence must match source process and prediction horizon |
| Moving-window updates | Explicit adaptation to gradual drift | Candidate for online/periodic retraining, with safeguards |
| Window-size sensitivity | TWPW scenarios are central to results | Tune window length and horizon using chronological validation |
| Full data unavailable in publisher record | Exact row count and date span unresolved | Do not invent dataset size or claim reproducibility |
| Modified leave-one-out | Not equivalent to modern blocked time-series validation | Add rolling-origin and forward-chaining tests |
| One refinery/exchanger case | Generalization still limited | Require validation on separate assets/sites |

## 3. Direct comparison

| Dimension | Rijeka 2025 | Tehran 2012 |
|---|---|---|
| Data cadence | 5 min | 2 h |
| Data volume | 61,170 points | Not confirmed from accessible record |
| Equipment | One TEMA AES exchanger | Two 6 m shells in series |
| Inputs | Six process channels explicitly listed; lab properties collected, predictor use not fully explicit | Five measured signals; secondary source identifies three ANN inputs |
| Main prediction | Clean outlet temperatures, then derived fouling indicator | Fouling resistance / fouling behavior |
| Model | LSTM and XGBoost; ε-NTU baseline | Feed-forward ANN, moving window |
| Adaptation | Clean reference trained initially; monitor residual drift | Periodic/online model updating |
| Validation | 4,000/1,000 development split plus 1,000 early-fouling observation segment; temporal split details need scrutiny | Modified leave-one-out and early stopping; prediction subset |
| Reported error | LSTM RMSE ~0.3 K cold, ~0.8 K hot | MRE ~8.06% prediction |
| Main weakness | Derived Rf and one exchanger; no independent raw public dataset | Incomplete accessible data metadata and older validation design |

## 4. Methodological synthesis for the independent refinery-fouling project

The two papers support complementary, not competing, modeling strategies:

- Rijeka pattern: **clean-state virtual sensor**. Train on verified clean operation, estimate expected outlet temperatures, calculate residuals and derive fouling indicators.
- Tehran pattern: **adaptive moving-window model**. Update the predictor as new process data arrive to follow non-stationary fouling dynamics.
- Recommended the independent refinery-fouling project architecture: maintain a frozen clean-reference model and a separately versioned adaptive model. Never let the adaptive model silently absorb fouling degradation into its new baseline.
- Add a physics/data-quality gate before either model: energy-balance residual, sensor plausibility, operating-regime flag, missingness and crude-batch identity.
- Maintain distinct outputs: (a) outlet-temperature forecast error, (b) fouling-onset alarm, (c) derived Rf estimate with uncertainty, (d) trend/rate estimate, and (e) cleaning decision support.
- Do not use the derived Rf from the same model as a supervised ground-truth target for that model. It can be an indicator or pseudo-label, but independent labels or independent physical constraints are needed for validation.

## 5. Proposed the independent refinery-fouling project experiment protocol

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

1. Obtain the full publisher PDF for Tehran 2012 to confirm total observations, calendar range, exact input lags, window sizes and table-level results.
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
- Tehran paper: publisher abstract and accessible section snippets reviewed; detailed full-text extraction incomplete.
- Independent reproduction: not performed; raw datasets unavailable.
- Novelty: no novelty claim established.
- Next step: source verification of Tehran full text and 2024/2025 Rijeka lineage, then dataset/feature crosswalk and experiment specification.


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

