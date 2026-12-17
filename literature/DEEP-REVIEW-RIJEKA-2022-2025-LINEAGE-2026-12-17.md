# Deep technical review: Rijeka fouling-study lineage (2022–2025)

**Review date:** 2026-12-17  
**Evidence status:** Full-text review of the 2025 Sensors paper; publisher abstract/full-text landing-page review of the 2022 Heat Transfer Engineering paper. The 2022 publisher full text was not accessible in this review session.  
**Purpose:** Determine what can safely be inferred about the industrial evidence base, methods, data provenance and implications for the independent refinery-fouling project.

## 1. Bibliographic records

### RJK-2022
Ujević Andrijić, Ž., Bolf, N., Rimac, N., & Brzović, A. (2022). “Fouling Detection in Industrial Heat Exchanger Using Number of Transfer Units Method, Neural Network, and Nonlinear Finite Impulse Response Models.” *Heat Transfer Engineering*, 43(21), 1852–1866. DOI: https://doi.org/10.1080/01457632.2021.2016149

Publisher record: https://www.tandfonline.com/doi/full/10.1080/01457632.2021.2016149

### RJK-2025
Ujević Andrijić, Ž., & Rimac, N. (2025). “Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting.” *Sensors*, 25(16), 4936. DOI: https://doi.org/10.3390/s25164936

Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC12390047/

### Related record requiring separate verification
Rimac, N., & Ujević Andrijić, Ž. (online 2024; issue 2025). “Monitoring of heat exchangers in preheat trains using neural networks.” *Petroleum Science and Technology*, 43(19), 2609–2627. DOI: https://doi.org/10.1080/10916466.2024.2399738

The available publisher record and abstract indicate Rijeka/INA-MOL industrial context and neural-network-based monitoring. Exact tag, cycle and row-level overlap with the other two papers remains unresolved.

## 2. What the 2022 paper establishes

The publisher abstract states that the authors used continuously measured temperatures and flow rates from a refinery plant historian. It compares:
- a semi-empirical Number of Transfer Units (NTU) model;
- neural-network models;
- a dynamic nonlinear finite impulse response (NFIR) model, used to examine the reliability of the proposed fouling-factor calculation.

The paper concerns industrial shell-and-tube heat exchangers. Its acknowledgements thank experts at INA/MOL—Refinery Rijeka. The publisher record lists four authors: Željka Ujević Andrijić, Nenad Bolf, Nikola Rimac and Adriana Brzović.

**What cannot currently be extracted reliably from the accessible 2022 record:** exact exchanger tag, exact row count, date span, sampling interval, complete feature list, neural-network architecture and hyperparameters, NFIR lag structure, train/test design, numerical error metrics, and whether the same exact historian export was reused in 2025. These are marked unknown rather than inferred.

## 3. What the 2025 full text establishes

### 3.1 Asset and process
- One industrial horizontal TEMA AES, Class R, shell-and-tube exchanger in a CDU preheat-train context.
- Hot stream: atmospheric residue; cold stream: reduced crude after the flash column.
- 556 tubes; tube length 4,877 mm; outside diameter 25.4 mm.
- One shell pass and two tube passes; 13 baffles at 250 mm spacing.
- Reported heat-transfer area: 207 m².

### 3.2 Historian data
- One year of calendar coverage was available in the plant history database, with two production periods separated by an overhaul.
- The selected post-overhaul operating cycle runs from start-up after cleaning to the next shutdown.
- 61,170 observations, sampled every 5 minutes, covering slightly more than seven months.
- Six process channels: hot inlet temperature, hot outlet temperature, cold inlet temperature, cold outlet temperature, hot mass flow and cold mass flow.
- Four crude categories A–D; C and D are blends incorporating A.
- Laboratory properties collected: density, BSW, asphaltenes, nitrogen, salt and water.
- The paper does not establish unambiguously that all six laboratory properties were fed as model predictors; do not encode them as confirmed model inputs in a data dictionary without clarification.
- Short missing segments were filled using local-window means; trends were visually and statistically inspected.

### 3.3 Baseline and model protocol
- First 5,000 samples treated as the initiation/clean phase based on discussions with refinery operators (about 17.36 days at 5-minute cadence).
- First 5,000 samples used for model development; the LSTM split is reported as 80% training and 20% validation.
- Following 1,000 observations used as a blind phase to observe whether prediction/measurement divergence becomes apparent. This is not a conventional independent regression-accuracy test of the full fouling trajectory.
- LSTM lookback: 2–24 samples (10–120 minutes); one hidden layer; 5–250 units; tanh, sigmoid and ReLU examined; dropout evaluated; SGD and Adam compared.
- KerasTuner used 50 trials per lookback, producing more than 1,000 tested configurations.
- XGBoost tuned with GridSearchCV over nine hyperparameters.
- The authors report LSTM cold-side errors mostly within ±0.3 K and hot-side errors mostly within ±1 K; XGB inference is much faster but shows limitations when operating conditions move outside the initiation-phase training range.

### 3.4 Fouling inference
The workflow predicts clean-state outlet temperatures. Measured outlet temperatures are used to estimate dirty-state heat transfer; predicted clean outlet temperatures are used to estimate clean-state heat transfer. Fouling resistance is then calculated as:

`Rf = 1/U_fouled - 1/U_clean`

This is a derived indicator, not an independently measured deposit-resistance label. It inherits uncertainty and bias from sensors, heat-capacity assumptions, correction factor, clean-state definition and the virtual sensor itself.

The article reports an upward Rf trend to approximately 0.004 m²·K/W and an effectiveness decline of about 20%. Its emissions/economic estimate (about 175 t CO₂ and EUR 12,000) is scenario-based and depends on assumptions including 95% furnace efficiency and assumed fuel-gas composition; it is not a direct measurement of exchanger-level emissions or cash savings.

## 4. Dataset-lineage assessment

| Evidence | Interpretation | Confidence |
|---|---|---|
| 2022 paper uses continuous refinery historian temperatures and flow rates | Same broad data source class as 2025 | High |
| 2022 paper acknowledges INA/MOL Rijeka | Same refinery evidence family | High |
| 2022 and 2025 share Ujević Andrijić and Rimac | Strong continuity of research team | High |
| 2025 reference list cites the 2022 paper as its NTU-method source | Direct methodological lineage | High |
| 2025 reports one 61,170-row, 5-minute, >7-month exchanger cycle | Exact 2025 dataset profile | High |
| 2022 uses precisely the same exchanger tag and all 61,170 rows | Not verified from accessible 2022 full text | Unresolved |
| 2024/2025 Petroleum Science paper uses the same rows | Not verified | Unresolved |

**Disposition:** Count these publications as a single potentially overlapping Rijeka industrial evidence family for evidence synthesis, not as three independent refinery datasets. The 2022 and 2025 studies are demonstrably linked by refinery, authors and methods; exact row-level identity remains unproven. Do not inflate the number of independent industrial datasets by counting papers.

## 5. Methodological implications for the independent refinery-fouling project

1. **Separate model outputs from ground truth.** A model-derived Rf is not an independent supervised target. Preserve it as a derived engineering indicator with uncertainty and provenance.
2. **Freeze the clean reference.** Train a baseline on a verified post-cleaning period; do not let an adaptive model silently absorb gradual degradation.
3. **Use forward-chaining validation.** Report performance on later chronological windows and, when possible, a different cleaning cycle or exchanger.
4. **Include a physics/data gate.** Check energy-balance residuals, sensor plausibility, operating regime, crude batch, missingness and unit consistency before fouling inference.
5. **Treat crude assays as time-aligned batch features.** Store sample timestamp, batch identity and validity interval; do not join a laboratory assay to every historian row without a justified validity rule.
6. **Benchmark simple models.** Compare persistence, linear/regularized models, random forest/gradient boosting and LSTM under identical leakage-safe splits.
7. **Add hydraulic evidence if available.** Pressure-drop trends can be useful corroboration, but should be normalized for flow and fluid properties and not treated as an unambiguous fouling label.
8. **Separate detection from maintenance decisions.** Fouling alarm, Rf estimate, trend forecast and cleaning recommendation require separate validation criteria.

## 6. Open verification requests

- Obtain the permitted full text of the 2022 paper and extract its exact exchanger, tags, sample count, cadence, date range, model structure, NFIR regressors/lags and validation design.
- Compare the 2022 paper's figures/tables and time period with the 2025 paper.
- Obtain the full text of the Petroleum Science and Technology paper and determine whether it reuses the same asset, historian tags or operating cycle.
- Request from the corresponding authors: anonymized tag dictionary, row count/date range, data dictionary, cleaning/overhaul dates, laboratory assay-to-batch mapping, and whether the 2022/2024/2025 analyses share a common historian export.
- Do not reconstruct or synthesize the missing raw historian records.

## 7. Source links

- 2022 publisher record: https://doi.org/10.1080/01457632.2021.2016149
- 2025 full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC12390047/
- 2025 DOI: https://doi.org/10.3390/s25164936
- 2024-online/2025-issue paper: https://doi.org/10.1080/10916466.2024.2399738
