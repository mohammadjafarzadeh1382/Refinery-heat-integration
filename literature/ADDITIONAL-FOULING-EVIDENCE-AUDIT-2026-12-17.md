# Additional refinery fouling evidence audit — 2026-12-17

**Purpose:** Extend the first-pass matrix with newly verified industrial studies and distinguish genuine plant evidence from simulations, derived targets, and inaccessible datasets. This addendum supplements (does not silently overwrite) `FOULING-LITERATURE-REVIEW-MATRIX-2026-12-17.md`.

## 1. Newly verified evidence

### FOU-14 — Japanese multi-refinery plant-data family (Kansha et al., 2022)

**Citation:** Kansha, Y., Horikoshi, S., Kiyomoto, H., Kato, S., & Mei, X. (2022). “Fouling Management in Crude Oil Heat Exchangers using Plant Data.” *Chemical Engineering Transactions*, 94, 937–942. DOI: https://doi.org/10.3303/CET2294156

**Evidence class:** Real industrial operating data from four Japanese oil companies; processed/aggregated historical datasets, not an openly released raw time-series package.

Verified from the complete six-page paper:
- Data contributors are Cosmo Oil, ENEOS, Idemitsu Kosan and Taiyo Oil.
- Four refinery cases A–D are represented; the paper states that the plants/processes and crude oils differ, so a common model is not assumed.
- The targeted equipment is shell-and-tube exchangers near the furnace / hot end of crude-oil CDU preheat networks.
- The paper reports 14, 12, 3 and 2 data sets for refineries A, B, C and D respectively (31 data sets total). These are not 31 independent refineries and not necessarily 31 independent exchangers.
- Maximum crude-oil temperatures are reported as 565, 562, 533 and 515 K for A–D.
- U is calculated from heat duty, area and LMTD; the paper defines conventional fouling resistance as 1/U - 1/U0, then also proposes an approximation Rf ≈ 1/U to avoid the uncertain clean reference during induction.
- Processed crude volume since cleaning is a key predictor. Linear relationship with U / fouling behavior is reported.
- Validation is reported for refinery A: among seven datasets exceeding the selected threshold, option 2 predicts cleaning timing within ±10% in six cases; one case exceeds ±20%. Option 1 is weaker.
- No raw row count, sampling cadence, calendar date range, full tag dictionary or downloadable raw historian file is reported in the paper.

**Critical interpretation:** This is a valuable multi-company industrial evidence family and should not be collapsed into the Rijeka or Tehran cases. However, the 31 data sets are historical case segments, not a 31-site public dataset. The paper's Rf ≈ 1/U approximation is not interchangeable with the conventional clean-reference definition. Store both target definitions distinctly.

### FOU-15 — Dologlu et al. (2023), real refinery preheat exchanger model

**Citation:** Dologlu, P., Tabak, A., Vedin, A. E., & Kayar, G. (2023). “Data-driven fouling modeling in crude oil heat exchanger.” *Computer Aided Chemical Engineering*, 52, 685–690. DOI: https://doi.org/10.1016/B978-0-443-15274-0.50109-8

**Evidence class:** Real refinery case, using processed/to-be-processed crude planning, online sensors and laboratory samples; no public raw data confirmed.

Verified from the publisher's indexed full-text extract:
- The study models a shell-and-tube crude-oil preheat system in a real refinery.
- Eight identical parallel multi-pass shell-and-tube exchangers are described; crude flows on shell side and the other stream on tube side.
- The target is overall heat-transfer rate (not a directly measured fouling-resistance label).
- Daily predictions are made up to 15 days ahead.
- Candidate algorithms include XGBoost, multiple linear regression, random forest, extra trees, gradient boosting, decision tree, LightGBM and multilayer perceptron.
- Multiple linear regression is reported as the best-performing model in that case.
- Selected feature descriptions include 15-day lagged shell-side temperature difference, 15-day lagged overall heat-transfer rate, viscosity, rolling viscosity means over 1/3/7/15 days, and cumulative processed-crude information.
- The refinery identity, number of rows, exact cadence, full feature list, numerical test metrics, temporal split policy and raw data availability remain unverified from the accessible extract.

**Critical interpretation:** This is an independent industrial case candidate from the Rijeka publications. The target is heat-transfer rate and the horizon is daily/15-day; it must not be presented as directly equivalent to Rf prediction.

### FOU-16 — Apio et al. (2023), Brazilian refinery heat-exchanger network state estimation

**Citation:** Apio, A., Martinelli, G. B., Trierweiler, L. F., Farenzena, M., & Trierweiler, J. O. (2023). “Fouling monitoring of a heat exchanger network of an actual crude oil distillation unit by constrained extended Kalman filter with smoothing.” *Chemical Engineering Communications*, 210(12), 2229–2248. DOI: https://doi.org/10.1080/00986445.2023.2202316

**Evidence class:** Actual refinery CDU preheat-train case, with constrained state estimation; raw data and exact site remain undisclosed in the accessible publisher record.

Verified:
- The authors explicitly call it a real refinery crude-distillation-unit preheating-train case.
- The central problem is missing temperatures/flows and incomplete crude-oil physicochemical properties.
- A constrained extended Kalman filter with smoothing estimates unavailable measurements and fouling resistance.
- Funding acknowledgement names Brazil's ANP and Petrobras.
- The publisher abstract does not disclose the refinery identity, exchanger count, sample count, cadence, period, input tag list, numerical validation metrics or public data link.

**Critical interpretation:** Independent industrial method evidence for missing-sensor estimation and network-level fouling monitoring. Do not treat reconstructed hidden states as directly measured labels. This paper is especially relevant to the independent refinery-fouling project' soft-sensor and uncertainty layer.

### FOU-17 — Radhakrishnan et al. (2007), historical refinery data and maintenance scheduling

**Citation:** Radhakrishnan, V. R., Ramasamy, M., Zabiri, H., Do Thanh, V., Tahir, N. M., Mukhtar, H., Hamdi, M. R., & Ramli, N. (2007). “Heat exchanger fouling model and preventive maintenance scheduling tool.” *Applied Thermal Engineering*, 27(17–18), 2791–2802. DOI: https://doi.org/10.1016/j.applthermaleng.2007.02.009

**Evidence class:** Historical plant operating data; raw data unavailable in the accessible publisher record.

Verified:
- The paper develops a neural-network fouling model from historical refinery plant operating data.
- It predicts tube- and shell-side outlet temperatures and uses the model for preventive maintenance scheduling.
- Reported prediction RMSE is 1.83% (tube-side outlet) and 0.93% (shell-side outlet), R² = 0.98, and correct directional change above 92%.
- The abstract does not expose row count, sampling cadence, exact date span, refinery identity, full feature dictionary or split protocol.

**Critical interpretation:** Important early field-data precedent, but the reported percentages and R² must be interpreted only after inspecting full methods and target definitions. Do not compare the percentages directly with temperature RMSE in kelvin from Rijeka.

## 2. Important related evidence, but not raw refinery datasets

### FOU-18 — Loyola-Fuentes & Smith (2019), reconciliation and gross-error detection

DOI: https://doi.org/10.1016/j.energy.2019.06.119. The paper's accessible abstract describes a matrix-based dynamic heat-exchanger-network simulation with fouling resistance accumulation, shell-/tube-side mechanisms, gross-error detection and parameter estimation. It is a method reference for sensor bias/reconciliation, not an independent raw historian dataset.

### FOU-19 — Loyola-Fuentes & Smith (2020), classification/estimation of unmeasured variables

DOI: https://doi.org/10.1016/j.compchemeng.2020.106779. The case study is a partially instrumented crude preheat train; the described workflow uses simulation, data reconciliation, missing-measurement estimation and fitted fouling models. The accessible text explicitly says the case is simulated. Do not classify it as raw field data.

### FOU-20 — Kansha group, data-driven soft sensor (2023)

Mei, X., Kiyomoto, H., Sato, Y., Kato, S., Sakai, Y., & Kansha, Y. (2023). “Data-driven Soft Sensor for Crude Oil Fouling Monitoring in Heat Exchanger Networks.” *IEEE Sensors Journal*, 23(21), 26336–26346. The University of Tokyo laboratory publication list verifies the bibliographic record. The 2022 Kansha paper uses data from the same four Japanese oil-company contributors. Dataset overlap between the 2022 and 2023 papers is not established; treat as a potentially related Japanese evidence family until asset/cycle-level lineage is checked.

### FOU-21 — Lozano-Santamaria & Macchietto (2022 issue; online 2021)

DOI: https://doi.org/10.1080/01457632.2021.1963537. This is a dynamic model/optimization study with simulated network data and industrially inspired configurations. It supports the digital-twin and cleaning-optimization design but is not raw historian validation.

### FOU-22 — Dologlu et al. case and target distinction

The 2023 Dologlu chapter should be treated as an industrial multi-exchanger heat-transfer-rate forecasting case, separate from the 2025 Brazilian 25-exchanger / 57,225-record Rfs-target study. The publisher records do not establish that they share a refinery, dataset, authorship lineage or time period.

## 3. Dataset lineage and independence rules

| Evidence family | Known records | Current independence judgement |
|---|---|---|
| Rijeka / INA-MOL | 2022 HTE, 2022 E005A/E005B poster, 2023 NTU-vs-NN abstract, 2024-online/2025 PST, 2025 Sensors, Vretenar 2024 thesis | One potentially overlapping research/plant family; exact row/asset overlap unresolved. Do not count publications as independent datasets. |
| Japanese refinery companies | Kansha et al. 2022; Mei et al. 2023 IEEE soft sensor | Four Japanese companies explicitly named in 2022; overlap with 2023 record unresolved. Count as one potentially related family, not automatically separate datasets. |
| Tehran | Kashani et al. 2012 | Distinct reported Iranian refinery case; raw data not public. |
| Brazil refinery, eight parallel exchangers | Dologlu et al. 2023 chapter | Independent industrial case candidate; site and raw data unavailable. |
| Brazil refinery, 25 exchangers | Soares et al. 2025 JBTH | Separate publication/case candidate; site unnamed. Do not merge with Dologlu or Apio. |
| Brazil actual CDU HEN | Apio et al. 2023 | Distinct state-estimation case; Petrobras/ANP support, but exact plant/data lineage not exposed. |
| 2007 historical refinery case | Radhakrishnan et al. 2007 | Industrial data precedent; exact site/data independence unresolved. |

## 4. Corrected research conclusions

1. The literature is not limited to Rijeka and Tehran. At minimum, public sources document additional industrial case families in Japan, Brazil and earlier refinery studies.
2. The Japanese 2022 study is especially important: it explicitly uses historical data contributed by four named oil companies and reports 31 case datasets across four refinery cases. It is not a publicly downloadable 31-refinery raw dataset.
3. Dologlu et al. (2023) add an eight-parallel-exchanger industrial case and a 15-day forecasting objective; the target is heat-transfer rate.
4. Apio et al. (2023) add a real-refinery HEN state-estimation approach for missing measurements and fouling resistance, but the public abstract is insufficient for data-scale extraction.
5. The 2025 JBTH Brazilian study reports 57,225 records across 25 exchangers but modest R² values around 0.29–0.30; this is a warning against selecting datasets/models based on row count or headline accuracy alone.
6. No public raw historian file for the above refinery cases has been verified in the the independent refinery-fouling project repository during this pass. A paper's mention of CSV or historical data does not prove that the file is publicly downloadable or redistributable.
7. Industrial studies frequently calculate Rf from U and a clean reference or approximate it by 1/U. These targets are not interchangeable. Preserve target formula, reference period and units in the schema.

## 5. Updated the independent refinery-fouling project validation and data-acquisition protocol

### A. Minimum data contract per exchanger/cycle
- Timestamp with timezone and source historian tag.
- Exchanger ID, process-unit ID, operating-cycle ID and plant pseudonym.
- Cleaning/overhaul start/end, cleaning method and confidence.
- Hot/cold inlet/outlet temperatures, flow and units; density and Cp source if mass flow is derived.
- Pressure drops on both sides when available.
- Crude batch/blend ID; laboratory properties with sample timestamp, validity interval and lab method.
- Raw sensor quality flags, calibration/maintenance events, missingness and outlier flags.
- Geometry/design data: area, passes, tube dimensions, shell/baffle details and correction factor.
- Derived heat duty, LMTD, U, Rf, effectiveness and energy-balance residual, each with equation, source fields, units and uncertainty.
- Data license, access authorization, anonymization, provenance and checksum.

### B. Leakage-safe evaluation
1. Split by complete operating cycles, never random rows as the primary estimate.
2. Use rolling-origin/forward-chaining within development cycles.
3. Hold out a later cycle and, where possible, a different exchanger or refinery.
4. Keep a clean-state reference frozen for the primary monitoring model. Evaluate adaptive models separately with explicit update windows, quarantine rules and rollback.
5. Do not use a model-derived Rf as independent ground truth when the same model's predicted outlet temperatures were used to calculate it.
6. Treat lab properties as valid only over documented crude-batch intervals; do not forward-fill across unknown batches.
7. Evaluate sensor-fault detection and fouling detection as separate tasks.
8. Report temperature MAE/RMSE/bias, fouling alarm precision/recall, false alarms per operating day, detection lead time, Rf uncertainty coverage, cleaning-reset behavior and cross-exchanger generalization.
9. Benchmark persistence, linear/regularized regression, tree boosting and physics/NTU baselines before LSTM/GRU.
10. Add economic cleaning optimization only after the state estimate and uncertainty are independently validated.

### C. Acquisition priorities
- **P0:** Request anonymized historian extracts, tag dictionaries, exchanger geometry, lab crude assays and cleaning records from INA/MOL Rijeka (61,170-point paper), Japanese fouling prevention committee / named company contributors, and authors of Dologlu, Soares, Apio and Radhakrishnan.
- **P1:** Obtain full text of Petroleum Science and Technology 2024-online/2025, Vretenar thesis, IEEE Sensors Journal 2023 and Dologlu chapter; extract exact asset IDs, date ranges, feature tables, target formulas and split protocols.
- **P2:** Resolve whether Japanese 2022/2023 and Rijeka 2022/2023/2024/2025 records reuse the same historian assets or cycles.
- **P3:** Acquire independent non-refinery exchanger data for physics/sensor QA only; never mislabel them as refinery fouling evidence.

## 6. Open issues — do not mark complete yet

- [ ] Obtain Vretenar 2024 thesis PDF and inspect all 69 pages.
- [ ] Obtain full text of PST DOI 10.1080/10916466.2024.2399738 and extract equipment tags, data period and model design.
- [ ] Obtain full text of IEEE Sensors Journal 2023 DOI/article metadata and compare against Kansha 2022.
- [ ] Obtain Dologlu 2023 chapter full text; verify exchanger count, target formula, input features, forecast split and exact refinery context.
- [ ] Obtain raw-data permission/access status from all named/anonymous industrial data owners.
- [ ] Verify raw-data checksums, row counts, cadence, gaps, duplicate timestamps, sensor ranges and cleaning labels after files are actually received.
- [ ] Complete PRISMA-style search log, deduplication and screening of the full candidate literature set.
- [ ] Reconcile the current matrix numbering and references; this addendum is supplementary and does not claim systematic-review completion.

**Status:** Literature evidence expanded and source-checked; systematic review and raw-data acquisition remain IN_PROGRESS. No raw refinery dataset was newly downloaded or committed in this pass.
