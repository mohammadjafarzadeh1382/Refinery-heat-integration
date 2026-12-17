# Additional fouling literature — supplementary screening 2 — 2026-12-17

This file adds studies found during a second search pass. It is a screening supplement, not a claim that every source is refinery raw-data evidence.

## FOU-23 — Mei et al. (2023), crude-oil HEN soft sensor

Mei, X., Kiyomoto, H., Kato, S., & Kansha, Y. (2023). “Data-Driven Soft Sensor for Crude Oil Fouling Monitoring in Heat Exchanger Networks.” *IEEE Sensors Journal*, 23(21), 26336–26346. DOI: https://doi.org/10.1109/JSEN.2023.3317936.

- Evidence: real-world refinery HEN soft-sensor study, based on accessible abstract/indexed records.
- Indexed abstract describes predicting fouling development and optimizing cleaning; secondary indexed excerpt reports R² around 0.90 and a two-regime representation (induction period and fouling period) using separate linear regressions of U.
- Exact refinery identity, exchanger count, sample count, cadence, date range, complete variables, split protocol and raw data availability remain unverified because the full text was not accessible in this pass.
- The authors overlap with Kansha et al. (2022), which explicitly used data contributed by Cosmo Oil, ENEOS, Idemitsu and Taiyo Oil. This makes dataset-family overlap plausible, but not proven. Do not count as an independent refinery family until tags/cycles are compared.

## FOU-24 — Paruthipulli Kalarikkal & Subbaiah (2024), modified dual EKF with ML guidance

“Modified Dual EKF with Machine Learning Model for Fouling Prediction of Industrial Heat Exchanger.” *Korean Journal of Chemical Engineering*, 41, 1013–1027. DOI: https://doi.org/10.1007/s11814-024-00128-y.

- Evidence: experimental/model validation under five fouling conditions for an industrial heat exchanger; not established as refinery crude-oil service.
- A modified dual extended Kalman filter estimates exchanger states and fouling resistance using an LPV model. An ML model supplies a preliminary fouling-resistance estimate; a genetic algorithm tunes its contribution to the DEKF.
- Abstract reports average improvement of about 38.49% in fouling-resistance estimation accuracy.
- Exact apparatus, experimental rig, fouling materials, data volume, sampling cadence, train/test design and raw-data access remain unresolved from accessible records.
- Relevance: supports a hybrid state-estimator + ML architecture, but should not be used as evidence of crude-preheat refinery generalization.

## FOU-25 — Jarmatz, Augustin & Scholl (2024), controlled experimental training-data generation

Jarmatz, N., Augustin, W., & Scholl, S. (2024). “Generation of experimental data for model training to optimize fouling prediction.” *Heat and Mass Transfer*, 60, 905–914. DOI: https://doi.org/10.1007/s00231-023-03393-5.

- Evidence: open-access laboratory-scale pipe-fitting experiments, not refinery historian data.
- The study combines artificial fouling layers (plastic discs of known material/thickness) with particulate deposition intended to represent real fouling.
- A temperature-based sensor signal is related to artificial layer thickness and particulate fouling mass; the particulate system is weighed after experiments.
- Pressure drop was measured downstream of the pump but was not evaluated in this study.
- The work explicitly positions the experiment as a reproducible training-data generation step before possible use of plant-wide data.
- Relevance: useful for sensor-feature/ground-truth design and controlled calibration; not an industrial crude-oil dataset and not a substitute for refinery validation.

## FOU-26 — Jradi, Marvillet & Jeday (2022), phosphoric-acid process ANN

Jradi, R., Marvillet, C., & Jeday, M.-R. (2022). “Application of an Artificial Neural Network Method for the Prediction of the Tube-Side Fouling Resistance in a Shell-And-Tube Heat Exchanger.” *Fluid Dynamics & Materials Processing*, 18(5), 1511–1519. DOI: https://doi.org/10.32604/fdmp.2022.021925.

- Evidence: industrial phosphoric-acid concentration process, not petroleum refining.
- Inputs include acid inlet/outlet temperatures, steam temperature, acid density and acid volumetric flow.
- Best reported ANN has one hidden layer with 13 neurons; BFGS quasi-Newton back-propagation is reported as the best training algorithm.
- Reported metrics: AARD 0.065%, MSE 2.168×10⁻¹¹, RMSE 4.656×10⁻⁶ and r² 0.994.
- Relevance: method comparison and process-variable structure only. Do not pool with crude-oil refinery cases; its process chemistry and target conditions differ.

## FOU-27 — de Cesaro, Ravagnani & Costa (2026), variable-property HEN fouling simulation

“Variable Properties in Fouling Estimation in Heat Exchanger Networks with Fouling.” *Heat Transfer Engineering*, online 12 July 2026. DOI: https://doi.org/10.1080/01457632.2026.2697387.

- Evidence: HEN simulation/modeling study; figure data available from corresponding author on request, not a public refinery historian release.
- Incorporates temperature-dependent physical properties, iterative property updates and pseudo-stationary fouling within each time step.
- Abstract reports a 14.4% increase in estimated operating costs relative to the constant-property approach.
- Relevance: important for physical-model sensitivity and cost uncertainty. Not an independently measured plant dataset.

## FOU-28 — 2026 profile-monitoring / sequential change-detection paper

“On data-driven profile monitoring using memory-type control charts: a sequential change-detection framework for chemical engineering processes.” Published 4 November 2026. DOI: https://doi.org/10.1515/cppm-2026-0203.

- Evidence: general chemical-process profile monitoring method; not a refinery fouling dataset.
- Proposes a double-CUSUM approach monitoring profile intercept, slope and residual variance.
- Relevance: potential method reference for online drift/change detection. Its application to fouling must be separately validated; do not cite it as direct fouling field evidence.

## FOU-29 — Vretenar (2024) thesis: stronger abstract-level extraction

CroRIS record: https://www.croris.hr/crosbi/publikacija/ocjenski-rad/864676. The newly rechecked Croatian abstract explicitly says the thesis developed ANN and XGBoost models to predict hot- and cold-stream outlet temperatures of a clean industrial exchanger, using crude-oil physicochemical properties and continuously monitored refinery process variables. Gradual predicted-versus-measured temperature differences are interpreted as exchanger-efficiency decline; outlet temperatures are used to calculate a fouling factor.

- 69 pages; defended 29 November 2024; supervisor Željka Ujević Andrijić, immediate supervisor Nikola Rimac.
- This is a stronger match to the 2025 Rijeka Sensors methodology than metadata-only records suggested. Same supervisor/research team lineage and near-identical clean-outlet-temperature target strongly suggest a closely related project.
- Exact asset tags, sample count, time period and reuse of the 61,170-point Sensors dataset are not disclosed in the public abstract. Do not assert exact dataset identity.
- Full PDF was not found in the accessible institutional/CroRIS search results. The thesis remains abstract-reviewed, not full-text-reviewed.

## Correct evidence taxonomy after this pass

| Class | Records | How they may be used |
|---|---|---|
| Actual refinery / crude-oil plant data | Rijeka family; Tehran 2012; Japanese Kansha 2022 and possibly Mei 2023; Dologlu 2023; Soares 2025; Apio 2023; Radhakrishnan 2007 | Field-method evidence, subject to raw-data access, exact site, lineage and validation limits. |
| Industrial non-refinery process | Jradi 2022 phosphoric-acid process; possibly the apparatus in the dual-EKF 2024 paper | Cross-process algorithm evidence only; not refinery validation. |
| Controlled laboratory fouling | Jarmatz 2024 | Sensor/ground-truth calibration and controlled experiments. |
| Simulation / digital twin / HEN model | Loyola-Fuentes & Smith 2019/2020; Lozano-Santamaria & Macchietto 2022; de Cesaro et al. 2026 | Physics, reconciliation, property sensitivity and optimization, not raw field validation. |
| General change-detection method | 2026 DCUSUM profile-monitoring paper | Method inspiration; application to fouling must be validated independently. |

## Newly surfaced critical gap

The literature now contains several independent *case-study families*, but that is not equivalent to having independent public raw datasets. In the reviewed sources, raw historian data, tag dictionaries, exact timestamp coverage, cleaning records and licensing are usually not openly downloadable. The next phase must therefore be an evidence-backed author/data-owner request campaign and explicit raw-data receipt tracking, not another round of claiming data acquisition from article tables or graphs.

## Current status
The evidence map is broader, but PRISMA-complete systematic review, full-text acquisition for all restricted papers, cross-publication dataset lineage, and actual raw-data acquisition remain open.
