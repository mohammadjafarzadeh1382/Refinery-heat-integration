# Refinery Preheat-Train Fouling — Literature Review Matrix

**Prepared:** 2026-12-17  
**Scope:** Industrial crude-oil heat-exchanger fouling, refinery preheat-train monitoring, data-driven detection, dynamic modeling, reconciliation and cleaning optimization.  
**Status:** Evidence-based first-pass extraction. This is not yet a PRISMA-complete systematic review. Full-text verification is available for the MDPI 2025 paper and selected publisher records; unavailable fields are explicitly marked.

## 1. Comparative matrix

| ID | Study | Data provenance, scale and period | Inputs / target | Method and validation | Main findings | Limitations / relevance |
|---|---|---|---|---|---|---|
| FOU-01 | Ujević Andrijić & Rimac (2025), *Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting*, Sensors 25(16), 4936. DOI: https://doi.org/10.3390/s25164936 | Real refinery history-database data; one industrial TEMA AES shell-and-tube exchanger in a CDU preheat train at/associated with INA/MOL Rijeka. 61,170 observations at 5-min intervals; one year of calendar coverage, selected post-overhaul operating cycle of slightly over 7 months. Four crude grades/blends (A–D); laboratory properties also collected. | Six process signals: hot/cold inlet and outlet temperatures plus hot/cold mass flow. Laboratory features: density, BSW, asphaltenes, nitrogen, salt and water. Models predict clean-state outlet temperatures; derived outputs include U_clean, U_fouled, Rf and effectiveness loss. | LSTM, XGBoost and epsilon-NTU benchmark. First 5,000 samples treated as clean initiation phase; first 5,000 split 80/20 train/validation for LSTM; next 1,000 used as a blind early-fouling test; remainder used for long-horizon deployment/monitoring. Hyperparameters searched with KerasTuner and GridSearchCV. | LSTM captures temporal dynamics and clean baseline; XGB is much faster but extrapolates poorly outside training range. Fouling resistance trends upward; effectiveness degrades. Authors estimate one exchanger's inefficiency at about 175 t additional CO2 and EUR 12,000 over two months. | Data are available only on request, not openly downloadable. Single exchanger limits external generalization. The post-initiation segment is used mainly to observe divergence, not as a conventional independent test for predictive accuracy. Mean-window imputation is reported for short missing gaps. Strongest directly relevant real-refinery ML study. |
| FOU-02 | Rimac & Ujević Andrijić (online 2024 / issue 2025), *Monitoring of heat exchangers in preheat trains using neural networks*, Petroleum Science and Technology 43(19), 2609–2627. DOI: https://doi.org/10.1080/10916466.2024.2399738 | Continuous process measurements and laboratory crude-property measurements; explicitly acknowledges INA/MOL Rijeka. Exact sample count, exchanger tag set and time overlap with FOU-01 not established from abstract. | Clean outlet-temperature prediction; fouling resistance and effectiveness decline derived from model-vs-measurement deviation. | Neural-network models for shell-and-tube exchangers plus moving-window NN; abstract reports training/test results. | Correlation around 97%; MSE around 0.002 and 0.003; effectiveness decrease around 20%. | Same authors, same refinery acknowledgement, same clean-temperature virtual-sensing objective and matching ~20% effectiveness decline as FOU-01. Strongly likely same or overlapping Rijeka evidence family, but exact row-level overlap is unproven. Count as one potentially overlapping family, not a second independent plant dataset. |
| FOU-03 | Soares, Moret, Pinheiro & Pessoa (2025), *Computational Model to Optimize the Prediction of Fouling in the Deposition Process During Oil Pre-Processing in Heat Exchanger Networks Based on Machine Learning*, Journal of Bioengineering, Technologies and Health 8(4), 363–369. DOI: https://doi.org/10.34178/jbth.v8i4.523 | Historical measurements from a southeastern Brazil refinery; 25 heat exchangers; 57,225 records; 2014-09-01 to 2021-07-25; CSV reported by authors. | Exchanger operating parameters as predictors; fouling factor Rfs as target. Exact feature dictionary, sampling cadence, missingness and unit conventions require full-text/data clarification. | DNN, LSTM and hybrid model; evaluated with MSE, RMSE, MAE and R². | DNN: MSE 0.01835, RMSE 0.13549, MAE 0.10743, R² 0.3049. LSTM: R² 0.29458. Hybrid: R² 0.29720. | Large, long-duration real-plant dataset claim, but reported R² values are low. Do not infer model readiness from sample count alone. Need inspect scaling, target construction, temporal split, baseline and leakage. Potentially useful for multi-exchanger benchmarking if data access is confirmed. |
| FOU-04 | Kansha, Horikoshi, Kiyomoto, Kato & Mei (2022), *Fouling Management in Crude Oil Heat Exchangers using Plant Data*, Chemical Engineering Transactions 94, 937–942. DOI: https://doi.org/10.3303/CET2294156 | Actual online HEN data from 4 Japanese oil companies / 4 anonymized refinery sites A–D; 31 source-reported data sets (A14, B12, C3, D2). Targets final/high-temperature shell-and-tube exchanger before furnace at each site. Individual row count, cadence and dates not disclosed. | Temperatures, flows, processed volume since last cleaning, derived U and derived Rf. U=Q/(AΔTlm); conventional Rf=1/U−1/U0, but paper also uses Rf≈1/U to avoid unstable clean baseline during induction period. | Correlation screening after IQR outlier filtering; linear Rf=aPsum+b; cleaning volume forecast Psum,max=(Rf,max−b)/a. Two intercept options: b=1/U0 or adaptive minimum Rf. Cleaning threshold 0.01 m²·h·K/kcal (~8.6×10⁻³ m²K/W). | U falls with cumulative processed flow; negative correlation magnitudes A 0.776–0.953, B 0.692–0.950, C 0.723–0.848, D 0.856–0.903. Validation only on seven threshold-crossing sets from refinery A: Option 1 three within ±10%; Option 2 six within ±10%, one >±20%. | 31 are source-reported operating data sets, not row counts or 31 independent refineries. Authors explicitly say processes/crude feeds differ and one common model cannot be used unchanged. One sudden Rf decrease caused a large forecast error. No raw CSV, timestamps, cadence, tag dictionary, full cleaning log or cross-site external validation. Detailed audit: `JAPAN-FOUR-REFINERIES-2022-INDUSTRIAL-FOULING-DATASET-AUDIT-2026-12-17.md`. |
| FOU-05 | Kashani, Aminian, Shahhosseini & Farrokhi (2012), *Dynamic crude oil fouling prediction in industrial preheaters using optimized ANN based moving window technique*, Chemical Engineering Research and Design 90(7), 938–949. DOI: https://doi.org/10.1016/j.cherd.2011.10.013 | Independent Tehran Oil Refinery industrial DCS family; southern CDU; one two-shell-in-series preheater (each shell 6 m), 120,000 bbl/day refinery throughput; five DCS signals sampled every 2 h over approx. 185 relative days / six months; exact row count and absolute dates not published. | Five measured signals: four shell/tube inlet/outlet temperatures and tube-side crude volumetric flow. Reported ranges: iso-feed inlet 272–298 °C, iso-feed outlet 226–258 °C, crude inlet 186–210 °C, crude outlet 222–251 °C, crude flow 641–854 m³/h. Online ANN inputs are crude flow, crude inlet T and iso-feed inlet T. Target Rf is calculated from thermal measurements and represents combined tube/shell fouling, not an independent sensor label. | Feed-forward ANN; one hidden layer, 5 neurons, tanh; 12 training algorithms compared, Levenberg–Marquardt selected; modified leave-one-out and early stopping; moving windows of 250/500/1,000 training samples and 25/50/100 prediction samples (TWPW 2.5–40). | Nine scenarios reported; best table case 250 training / 25-step prediction (500 h history, 50 h horizon): 6.62% training MRE, 8.07% prediction MRE. The abstract rounds to 6.61/8.06%. Table 4 reports 14.06% for the 200-h (100-sample) prediction in the 250-sample training scenario, but the Results prose reports ~11% at 200 h and the Conclusions report ~11% at ~10 days. This is an unresolved internal inconsistency in the source; retain the values separately. | Full-text extraction is now complete. Events: welding shutdown days 145–146 (not cleaning); iso-feed flow signal missing days 176–177. One asset/cycle only; target is derived; modified leave-one-out is not equivalent to a modern untouched chronological holdout. Raw DCS file, row count, absolute timestamps, tag dictionary and reuse licence remain unavailable. Dedicated audit: `TEHRAN-2012-INDUSTRIAL-FOULING-DATASET-AUDIT-2026-12-17.md`. |
| FOU-06 | Radhakrishnan et al. (2007), *Heat exchanger fouling model and preventive maintenance scheduling tool*, Applied Thermal Engineering 27(17–18), 2791–2802. DOI: https://doi.org/10.1016/j.applthermaleng.2007.02.009 | Malaysian refinery CPT: 11 HXs / 66.5 MW; one principal exchanger modelled. Data Set A: 996 daily-average observations × 44 variables, 2002-05-20 to 2005-02-16; PCA removes 63 outliers, leaving 933 for development. Data Set B: 2005-02-17 to 2005-06-09 for drift testing; exact row count unreported. | 42 candidate predictors + two outlet-temperature outputs. Operational temperatures and flows, integrated flow measures, cleaning-recovery efficiency, five blend fractions and crude/condensate properties (density, BSW/water, RVP, TAN, flash/pour point, sulfur, salt, N, ash, wax, viscosity, calorific value, metals, asphaltenes, aromatics/saturates, etc.). Predicted outputs: tube/shell outlet temperature; thermal efficiency is derived as Udirty/Uclean. | PCA / Hotelling T² and PLS for outlier and variable selection; 3-layer ANN (25–15–2), random 50/40/10 train/validation/test; later recurrent network and rolling retraining when process drift appears. | Outlet-temperature RMSE 2.703 °C / 1.065 °C (1.83% / 0.93%); correlations 0.9806 / 0.9858; CDC 93.55% / 92.47%. Later Data Set B error deteriorates sharply after a confirmed CDU regime change; retraining restores RMSE to 3.02 / 1.12 °C. | Strong real field evidence with 996 × 44 data and unusually rich maintenance history. But split is random, not chronological; 63 outliers removed; Data Set B row count unknown; post-hot-melting efficiency recovery incomplete; no pressure-drop or independent deposit label. Raw data and redistribution permission unavailable. Dedicated audit: `MALAYSIA-2007-REFINERY-FOULING-DATASET-AUDIT-2026-12-17.md`. |
| FOU-07 | Lozano-Santamaria & Macchietto (2022 issue; online 2021), *Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling*, Heat Transfer Engineering 43(15–16), 1349–1364. DOI: https://doi.org/10.1080/01457632.2021.1963537 | Primarily model-generated/simulated dynamic data, not a raw historian release. Eight literature HENs, 37 exchangers; a representative five-exchanger network is based on an industrial hot-end preheat-train case. One-year simulations; 90/180/270/365-day estimation horizons. | Stream inlet temperatures/flows/enthalpy, properties, geometry and fouling parameters; predicts outlet temperatures, duties, pressure drops and network performance; optimizes flow split and cleaning schedule. | High-fidelity 2D dynamic model compared with simpler 1D model; parameter estimation; optimization of cleaning and flow distribution. | Simpler model can approximate high-fidelity behavior when estimation horizon is adequate; one-year operating-cost difference reported as 1.4% in the case study. | Useful for physics-based digital twin and optimization architecture, not independent validation against measured plant historian. Keep simulated outputs distinct from measured data. |
| FOU-08 | Loyola-Fuentes & Smith (2019), *Data reconciliation and gross error detection in crude oil pre-heat trains undergoing shell-side and tube-side fouling deposition*, Energy, 368–384. DOI: https://doi.org/10.1016/j.energy.2019.06.119 | Dynamic heat-exchanger-network simulation with fouling deposition and measurement-error scenarios; not a public raw industrial historian dataset. | Thermal/hydraulic measurements; estimates fouling parameters and detects single/multiple measurement miscalibrations. | HEN simulation, data reconciliation and gross-error detection; distinct shell-side and tube-side fouling mechanisms. | Provides a framework for separating measurement faults from fouling-related performance changes. | Important for the project's data-quality and reconciliation layer. Simulation-based evidence must not be presented as field validation. |
| FOU-09 | *Fouling modeling and prediction approach for heat exchangers using deep learning* (2020), International Journal of Heat and Mass Transfer 159, 120112. DOI: https://doi.org/10.1016/j.ijheatmasstransfer.2020.120112 | Generalized analytical/modelled heat-exchanger data in the accessible abstract; not established as refinery historian data. | Commonly measured exchanger parameters; target fouling resistance. | Deep neural network and ensemble prediction; LIME interpretability; sensor-noise robustness analysis. | Reports R² > 99% against analytically modelled cross-flow exchanger; ensemble R² around 86% under 10% 3σ sensor noise. | High metrics on analytical/modelled data do not establish industrial refinery generalization. Use as algorithmic method reference, not field evidence. |
| FOU-10 | *Detection of changes in fouling behavior by simultaneous monitoring of thermal and hydraulic performance of refinery heat exchangers* (2015), Computer Aided Chemical Engineering 37, 1649–1654. DOI: https://doi.org/10.1016/B978-0-444-63577-8.50120-0 | Dynamic simulation data for shell-and-tube exchanger fouling, according to the accessible abstract. | Thermal and hydraulic performance indicators; TH-λ plot for joint interpretation. | Time-varying thermo-hydraulic graphical monitoring. | Demonstrates combined interpretation of heat-transfer and hydraulic degradation patterns. | Simulation demonstration; useful for feature engineering and diagnostics, not raw plant validation. |

| FOU-11 | Ujević Andrijić, Bolf, Rimac & Brzović (2022), *Fouling Detection in Industrial Heat Exchanger Using Number of Transfer Units Method, Neural Network, and Nonlinear Finite Impulse Response Models*, Heat Transfer Engineering 43(21), 1852–1866. DOI: https://doi.org/10.1080/01457632.2021.2016149 | Continuous temperature and flow measurements from a refinery historian; acknowledgements identify INA/MOL Rijeka. Exact exchanger tag, row count, cadence and date range are not available in the accessible publisher abstract. | Temperature and flow historian signals; fouling factor calculation. Exact feature/target definitions require full-text review. | Semi-empirical NTU, neural-network models and dynamic nonlinear finite impulse response (NFIR) model; residual monitoring. | Abstract reports that NTU, NN and NFIR approaches effectively detect fouling formation. | Strongly linked to FOU-01 by refinery, overlapping authors and method lineage. Do not count as an independent refinery dataset until exact asset/cycle/row overlap is resolved. Publisher full text inaccessible during current review. |

| FOU-12 | Rimac & Ujević Andrijić (online 2024 / issue 2025), *Monitoring of Heat Exchangers in Preheat Trains Using Neural Networks*, Petroleum Science and Technology 43(19), 2609–2627. DOI: https://doi.org/10.1080/10916466.2024.2399738 | Continuous process data plus laboratory crude-property measurements; acknowledges INA/MOL Rijeka. Asset count/tags, row count, cadence and date range not established from accessible abstract. | Clean outlet-temperature prediction; derived fouling resistance and effectiveness decline. Exact predictor list unavailable. | Neural-network models for shell-and-tube exchangers and moving-window NN. Abstract reports ~97% correlation on train/test and MSE ~0.002 / 0.003. | Reports gradual prediction/measurement divergence, increasing fouling resistance and ~20% effectiveness decline. | Same Rijeka acknowledgement and research team as FOU-01/FOU-11. Exact asset and data overlap unresolved; do not count as an independent dataset. Full text remains to be acquired. |

| FOU-13 | Rimac & Ujević Andrijić (2022), “Fouling Deposition Monitoring Using Neural Network Models with Estimated Unmeasured Process Variables in Crude Oil Pre-Heat Heat Exchangers”, XIV Meeting of Young Chemical Engineers, Book of Abstracts, printed p. 43. | Conference poster abstract; describes a crude-oil preheat exchanger set and a schematic with two serial exchangers E005A/E005B. Graph shows ~0–60,000 min; this is not a verified row count or sampling cadence. Refinery identity and historian period not stated. | Neural-network soft sensor estimates unmeasured hot-stream inlet temperatures from surrounding known variables, exchanger design equations and crude physicochemical properties; used to infer fouling factor/trend. | Abstract and schematic/plots only; no architecture, row-level dataset, train/test split or quantitative validation details disclosed. | Illustrates combining soft sensing with fouling monitoring where a key process temperature is not measured. | Not equivalent to the single-exchanger 61,170-row Sensors 2025 dataset. E005A/E005B asset identity and overlap with other Rijeka publications remain unverified. Conference evidence, not an independent open dataset. |

## 2. Evidence classification

| Evidence class | Studies | Permitted interpretation |
|---|---|---|
| Real refinery operational data explicitly reported | FOU-01, FOU-02, FOU-03, FOU-04, FOU-05, FOU-06 | Field-data methods and operational case evidence; data access and independence differ by study. |
| Dynamic model / simulation / analytical benchmark | FOU-07, FOU-08, FOU-09, FOU-10 | Model development, algorithm testing, reconciliation and optimization; not independent historian validation. |
| Potentially overlapping dataset lineage | FOU-01 and FOU-02 | Treat as one possible Rijeka evidence family until overlap is resolved. |
| Dataset with publicly reported weak fit | FOU-03 | Preserve the low R² values; investigate target quality and validation design before reuse. |

## 3. Cross-study findings

1. **Clean-state virtual sensing is a strong practical pattern.** FOU-01 and FOU-02 estimate clean outlet temperatures and interpret persistent measured-versus-predicted deviation as fouling evidence. This avoids requiring a directly measured fouling-resistance label at every timestamp.
2. **Temporal adaptation matters.** FOU-05 uses a moving-window ANN; FOU-01 uses LSTM history. Fouling is non-stationary and can change with crude blend, throughput, operating conditions and cleaning.
3. **A high sample count is not sufficient.** FOU-03 reports 57,225 rows but R² near 0.30. Validation protocol, target construction, feature provenance, scaling and temporal drift must be examined.
4. **Thermal and hydraulic indicators should be combined where instrumentation permits.** FOU-08 and FOU-10 support the need to distinguish thermal degradation from pressure-drop changes and sensor gross errors.
5. **The final decision problem is network-level.** FOU-07 links exchanger fouling to flow distribution, cleaning schedules, furnace duty, cost and emissions.
6. **Access to raw data is a central bottleneck.** FOU-01 data are available on request; several older papers provide only summary results in accessible records. Published figures or reported metrics must not be reconstructed into fake raw time series.

## 4. Research gaps to test (not yet novelty claims)

- A reproducible framework that couples heat/energy-balance checks, gross-error detection, clean-state virtual sensing and fouling trend estimation while preserving measurement uncertainty.
- Cross-exchanger and cross-unit generalization, including explicit tests for crude-grade shifts, operating-regime changes and post-cleaning resets.
- A fair comparison of LSTM, gradient boosting and simpler physical/semi-empirical baselines using chronological holdouts and leakage-safe validation.
- Joint thermal-hydraulic diagnosis with sensor-fault discrimination rather than relying on outlet-temperature deviation alone.
- Translation from fouling estimates to network-level cleaning/flow-split decisions with uncertainty and economic/emissions consequences.
- Publicly auditable data lineage: raw historian, cleaned data, derived labels, laboratory crude properties and cleaning events should be separately identified.

## 5. Implications for this independent refinery-fouling research workflow

Recommended experimental sequence after the source audit:

1. Build a physics baseline from measured inlet/outlet temperatures, flow and heat-capacity estimates; calculate energy-balance residuals before training.
2. Establish clean-state periods using verified cleaning/overhaul events, not an arbitrary timestamp alone.
3. Train simple baselines (linear/regularized regression and tree boosting) before LSTM; compare all models on the same chronological split.
4. Estimate fouling indicators from the clean-state prediction residual and independently derived heat-transfer quantities; preserve sign and unit conventions and verify the fouling-resistance equation against the source definition.
5. Add laboratory crude properties only when their timestamps and batch mapping are known.
6. Evaluate temporal drift, unseen crude batches, post-cleaning recovery, missingness and sensor gross errors separately.
7. Only then connect exchanger-level estimates to HEN simulation and cleaning optimization.

**Important equation audit:** published sources may define fouling resistance using different sign conventions. For example, a conventional positive resistance increment is commonly expressed as (R_f = 1/U_{fouled} - 1/U_{clean}). Verify each source's equation and units before harmonizing values; do not silently combine incompatible definitions.

## 6. Search and screening log (first pass)

**Search date:** 2026-12-17  
**Discovery concepts used:** refinery preheat train fouling; crude oil heat exchanger fouling prediction; plant data; neural networks; LSTM; XGBoost; moving-window ANN; dynamic fouling model; data reconciliation; gross-error detection; cleaning optimization.  
**Screening rule:** prioritize refinery/CDU/preheat-train studies and actual operating data; retain simulation papers only when they contribute methods for physics, reconciliation or optimization.  
**Next systematic-review actions:** search Scopus/Web of Science/Google Scholar/Crossref with reproducible Boolean strings; export all records; deduplicate by DOI/title; screen full text; extract exact sample counts, feature dictionaries, split methodology and data-availability status; record exclusions and reasons.

## 7. Bibliography and source links

1. Ujević Andrijić, Ž., & Rimac, N. (2025). Sensors, 25(16), 4936. https://doi.org/10.3390/s25164936
2. Rimac, N., & Ujević Andrijić, Ž. (2025 issue; online 2024). Petroleum Science and Technology, 43(19), 2609–2627. https://doi.org/10.1080/10916466.2024.2399738
3. Soares, A., Moret, M. A., Pinheiro, O., & Pessoa, F. L. P. (2025). Journal of Bioengineering, Technologies and Health, 8(4), 363–369. https://doi.org/10.34178/jbth.v8i4.523
4. Kansha, Y., Horikoshi, S., Kiyomoto, H., Kato, S., & Mei, X. (2022). Chemical Engineering Transactions, 94, 937–942. https://doi.org/10.3303/CET2294156
5. Kashani, M. N., Aminian, J., Shahhosseini, S., & Farrokhi, M. (2012). Chemical Engineering Research and Design, 90(7), 938–949. https://doi.org/10.1016/j.cherd.2011.10.013
6. Radhakrishnan, V. R., et al. (2007). Applied Thermal Engineering, 27, 2791–2802. https://doi.org/10.1016/j.applthermaleng.2007.02.009
7. Lozano-Santamaria, F., & Macchietto, S. (2022). Heat Transfer Engineering, 43(15–16), 1349–1364. https://doi.org/10.1080/01457632.2021.1963537
8. Loyola-Fuentes, J., & Smith, R. (2019). Energy, 368–384. https://doi.org/10.1016/j.energy.2019.06.119
9. Fouling modeling and prediction approach for heat exchangers using deep learning. (2020). International Journal of Heat and Mass Transfer, 159, 120112. https://doi.org/10.1016/j.ijheatmasstransfer.2020.120112
10. Detection of changes in fouling behavior by simultaneous monitoring of thermal and hydraulic performance of refinery heat exchangers. (2015). Computer Aided Chemical Engineering, 37, 1649–1654. https://doi.org/10.1016/B978-0-444-63577-8.50120-0

---
**Audit note:** This matrix is a research extraction aid, not a substitute for checking every full text and original supplementary dataset. Missing metadata remain missing until verified; no row count, date range, data access or validation design should be inferred from a paper title or abstract.


## 8. Rijeka publication-lineage caution

The Petroleum Science and Technology paper (online 2024 / issue 2025) and the Sensors 2025 paper share authors, INA/MOL Rijeka acknowledgement, clean-outlet-temperature prediction strategy and an approximately 20% effectiveness decline. This strongly suggests a shared or overlapping refinery campaign. The exact exchanger identity, timestamps and row-level reuse have not yet been proven from accessible abstracts. Treat them as one potentially overlapping evidence family until full-text comparison resolves the lineage. A related 2022 Heat Transfer Engineering paper by the same group was also identified for follow-up: DOI https://doi.org/10.1080/01457632.2021.2016149.


## 8. Rijeka evidence-family update — 2026-12-17

- Added FOU-11: Ujević Andrijić et al. (2022), Heat Transfer Engineering, DOI 10.1080/01457632.2021.2016149.
- Publisher abstract confirms continuous refinery historian temperatures/flows, shell-and-tube exchanger fouling detection, semi-empirical NTU, neural networks and dynamic NFIR; acknowledgements identify INA/MOL Rijeka.
- The 2025 Sensors full text independently documents the detailed 61,170-row, 5-minute, >7-month cycle and cites the 2022 paper as the NTU-method source.
- 2022 full-text details and exact row-level overlap are not established. Therefore, FOU-01, FOU-02 and FOU-11 are treated as one potentially overlapping Rijeka evidence family, not three independent datasets.
- Detailed extraction and limitations: `DEEP-REVIEW-RIJEKA-2022-2025-LINEAGE-2026-12-17.md`.


## 9. Chronology and scope distinctions — 2026-12-17

- A supplementary chronology is stored in `RIJEKA-FOULING-RESEARCH-CHRONOLOGY-2020-2025-2026-12-17.md`.
- A 2022 conference abstract describes soft sensing of unmeasured temperatures for two serial exchangers E005A/E005B; the exact plant and its relationship to the single exchanger in Sensors 2025 are not established.
- A 2023 conference abstract compares NTU and NN for a CDU preheat train and describes an overhaul-to-shutdown fouling trend.
- The 2024-online/2025-issue Petroleum Science and Technology paper (FOU-12) adds moving-window NN; it acknowledges INA/MOL Rijeka and reports ~97% correlation, MSE ~0.002/0.003 and ~20% effectiveness decline. Asset/tag/row overlap remains unknown.
- A 69-page 2024 master's thesis by Filip Vretenar is identified in the University of Zagreb repository; its title/keywords mention NN and XGBoost, but full text has not yet been reviewed.
- Distinguish the two-exchanger soft-sensor work from the detailed single-exchanger 2025 dataset. Do not equate asset scope without tag-level evidence.


## 10. 2022 conference poster: E005A/E005B soft-sensor detail — 2026-12-17

- Full abstract and schematic extracted from the official XIV Meeting of Young Chemical Engineers Book of Abstracts, printed p. 43.
- Two serial exchangers are explicitly labelled E005A and E005B. The work estimates unmeasured hot-stream inlet temperatures using surrounding known variables, exchanger design equations and crude-oil physicochemical properties, then estimates fouling factor/trend using NN.
- The graph spans approximately 60,000 minutes. This is not a confirmed row count, sample interval or exact observation period.
- The abstract does not identify the refinery, report the data dictionary or explain validation. Do not equate this two-exchanger poster with the 2025 one-exchanger Sensors dataset.
- Added FOU-13. Full extraction is in the research chronology document.


## 11. Supplementary evidence update — Preem, US refinery, E-03 and method classification — 2026-12-17

The following records are supplementary to the original FOU-01–FOU-13 numbering. Detailed extraction is in `INDUSTRIAL-FIELD-DATA-AND-E03-AUDIT-2026-12-17.md`.

| Supplementary ID | Source | Evidence class and disposition |
|---|---|---|
| FOU-30 | Ishiyama et al. (2017), “Quantifying Implications of Deposit Aging from Crude Refinery Preheat Train Data”; related journal DOI 10.1080/01457632.2018.1522072 | Two real industrial case studies: Preem Göteborg (groups E45/E5AB/E50ABC, thermal + hydraulic monitoring) and one US refinery exchanger with three years of performance history and dated cleaning actions. High-value field evidence; raw historian unavailable. |
| FOU-31 | Srivastava, Jain, Khanna & Bhala, BITS Pilani CHE F315 student project, `bhalabalram/heat-exchanger-fouling-prediction` | Candidate industrial teaching dataset only; rejected for supervised fouling validation pending raw CSV, licence, row-count reconciliation and target redesign. Notebook includes target-formula terms in features and shuffled time splits. |
| FOU-32 | Loyola-Fuentes, Jobson & Smith (2018), DOI 10.3303/CET1870033 | Simulation-generated operating data with added random/bias errors, reconciliation and fouling-parameter fitting. Method reference, not raw historian dataset. |
| FOU-33 | Loyola-Fuentes & Smith (2019), DOI 10.1016/j.energy.2019.06.119 | Simulated HEN case study; method reference for data reconciliation and gross-error detection, not independent plant-data validation. |
| FOU-35 | Radhakrishnan et al. (2007), Malaysia refinery CPT full-text data audit | One anonymized Malaysian refinery; one modeled exchanger from an 11-unit, 66.5 MW CPT; Data Set A 996 daily-average rows × 44 variables (2002-05-20–2005-02-16); Data Set B is later drift-test period (2005-02-17–2005-06-09), count undisclosed. PCA removes 63 outliers from A; 933 remain for modeling. |

### Required evidence-policy update
- Pressure-drop and cleaning-method history are now explicit priority channels for this study; thermal-only monitoring cannot fully characterize hydraulic restriction or cleaning effectiveness.
- Separate deposit aging from deposition rate and from cleaning reset. A post-wash residual fouling layer is not equivalent to a fully clean post-overhaul baseline.
- Treat HEPR computed directly from the same flow, Cp and temperature-difference inputs as a derived engineering ratio, not a future fouling label. Supplying those terms as predictors makes the target algebraically reconstructible.
- The E-03 notebook's random 80/20 split and shuffled KFold do not establish future-time generalization.
- Do not use any third-party student dataset without explicit license or author permission.


## 12. Industrial lineage updates and Tehran full-text extraction — 2026-12-17

### FOU-34 — Polish CDU network lineage correction (not a new dataset ID)

A dedicated 2011–2025 reconciliation now links Markowski & Trafczynski (2011) and Trafczynski et al. (2018, 2021, 2023) to one high-confidence Polish CDU physical-network family. The 2011 network fingerprint is 220 kg/s crude throughput, about 150 MW, 26 shell-and-tube floating-head exchangers and tags E-05/E-09/E-25. The 2018 five-year records explicitly monitor E25/E09/E05 in two periods separated by cleaning. The 2021 and 2023 studies reuse one three-year, 26-exchanger dataset family. Exact raw-row/date overlap of the 2018 three-exchanger periods with the later three-year archive remains unresolved. The 2022 and 2025 scheduling studies are model/configuration cases, not new raw historian families. See:
- `POLISH-CDU-26-EXCHANGER-LINEAGE-RECONCILIATION-2011-2025-2026-12-17.md`
- `26-EXCHANGER-REFINERY-DATA-LINEAGE-AUDIT-2026-12-17.md`

### Tehran 2012 — FOU-05 full-text detail

The dedicated audit `TEHRAN-2012-INDUSTRIAL-FOULING-DATASET-AUDIT-2026-12-17.md` now records the five plant DCS channels, two-hour cadence, approximate 185-day relative timeline, operating disruptions, measured ranges, three ANN inputs, derived combined tube/shell Rf target, network/training procedure and all nine training/prediction-window MRE combinations. This is one independent industrial refinery data family relative to the Polish and Rijeka families; however, no raw row-level file, exact total count, absolute timestamps or reuse licence was acquired.

**Interpretation caution:** the two-day shutdown on relative days 145–146 is for welding and is not documented as cleaning. The flow signal outage on days 176–177 is a known two-day missingness episode. Do not assign a cleaning reset or silently impute this signal in a future benchmark.


## 13. Malaysia 2007 field-data extraction — 2026-12-17

The full Radhakrishnan et al. article has now been extracted into `MALAYSIA-2007-REFINERY-FOULING-DATASET-AUDIT-2026-12-17.md`. This upgrades FOU-06 from abstract-level evidence to a detailed industrial dataset record:
- Data Set A: 996 daily-average rows × 44 variables from 2002-05-20 to 2005-02-16; 42 candidate inputs and two outlet-temperature outputs.
- PCA removes 63 outliers, leaving 933 for model development.
- Data Set B covers 2005-02-17 to 2005-06-09 and tests later process drift; exact row count is not reported.
- The paper documents incomplete restoration after shell-side-only hot melting and a confirmed CDU operating change associated with model prediction deterioration.
- The original ANN uses a random 50/40/10 split, so its score must not be interpreted as a leakage-safe forward-time forecast test.
- Raw CSV, tag dictionary, full Data Set B count and redistribution licence remain unavailable.

## 14. Japan four-refinery industrial data — 2022

The full six-page Kansha et al. (2022) article has been reviewed and archived in `JAPAN-FOUR-REFINERIES-2022-INDUSTRIAL-FOULING-DATASET-AUDIT-2026-12-17.md`. It reports actual plant data supplied by four Japanese oil companies for four anonymized refinery sites A–D, with 31 data sets in aggregate (14, 12, 3 and 2). The target exchangers are the final/high-temperature shell-and-tube units before the furnace. The analysis uses U versus cumulative processed volume and two options for a linear Rf model and cleaning threshold forecast.

The 31 are source-reported operational data sets, not observation row counts. Individual timestamp coverage, sampling cadence and row-level tag dictionaries are absent. The quantitative cleaning-time error distribution is validated only on seven qualifying series from refinery A, not on all four refineries. The paper explicitly cautions that one common fouling model cannot be applied unchanged across different refinery processes and crude feeds.

## 15. Algiers refinery evidence-family update — 2026-12-17

### FOU-36 — Algiers refinery linked evidence family (not five independent datasets)

Harche et al. (2014), Harche et al. (2016), Harche & Mouheb (2022), and Kouidri et al. (2025, Eng and Advances in Mechanical Engineering) are cross-linked as one Algiers refinery evidence family spanning early E101 CBA/FED, separate E102 evidence, and a 2019 E101 CBA campaign described by two 2025 papers. The two 2025 papers share the same reported asset and 290-day date range; exact row-level identity is not proven. The raw series is not present in the repository.

### Discrepancies requiring author clarification

- The 2025 Eng paper reports crude-oil flow 111.6–439.2 kg/s and head-reflux flow 127.73–499 kg/s; the SAGE paper reports 23.50–92.72 kg/s and 23.22–91.42 kg/s. Do not assume one common unit conversion reconciles both streams.
- The SAGE paper writes RFC = 1/Us − 1/Up, lists U in kW/(m²·°C), but labels RFC values in m²·°C/W. The apparent reciprocal-unit factor of 10³ remains unresolved; preserve printed values and units.
- The 2025 CFN/RN performance values are paper-reported, not independently reproduced. The published 70/15/15 split does not establish a chronological future holdout.
- E102 pressure-drop gauge/theoretical discrepancies are source evidence, not errors to be silently resolved.

Detailed audit: literature/ALGIERS-REFINERY-FOULING-LINEAGE-AUDIT-2026-12-17.md. Request specification is DRAFT / NOT SENT; no author contact was made.