# Recent literature and datasets (2022–2026)

Curated on 2026-12-15. Priority is given to studies from 2022 onward. The table distinguishes papers with downloadable raw data from papers whose industrial data remain confidential or available only on request.

## Highest-priority refinery and fouling studies

### 1. Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting (2025)
- DOI: https://doi.org/10.3390/s25164936
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC12390047/
- Actual plant source: refinery CDU preheat train; 61,170 five-minute samples across seven-plus months, with four temperatures and two mass-flow channels.
- Methods: LSTM, XGBoost and epsilon-NTU virtual sensing; fouling inferred from divergence between predicted clean-state and observed outlet temperatures.
- Data status: raw historian series are **available on request from the corresponding authors**, not directly downloadable. The paper and published tables are usable as public evidence, but do not treat the raw time series as acquired.
- Project use: strongest recent refinery-specific comparator for the fouling-monitoring pipeline. Its raw series is the same permission-dependent Rijeka dataset already tracked in the repository.

### 2. Experimental study on crude oil fouling in preheat exchangers at different operating conditions (2023)
- DOI: https://doi.org/10.1016/j.tsep.2023.101742
- Publisher page: https://www.sciencedirect.com/science/article/pii/S2451904923000951
- Reports time-dependent crude-oil fouling resistance under different operating conditions and examines the interaction between fluid velocity, heat flux and bulk temperature.
- Data status: article is discoverable, but no independently downloadable raw dataset was verified in this search.
- Project use: experimental fouling mechanisms and qualitative/quantitative comparison; not a substitute for raw refinery historian data.

### 3. Optimizing heat exchanger efficiency: Predictive modeling to minimize fouling in crude oil refining (2025)
- DOI: https://doi.org/10.1177/16878132251344071
- Publisher page: https://journals.sagepub.com/doi/10.1177/16878132251344071
- Recent refinery-focused predictive fouling study.
- Data status: public article landing page found; raw machine-readable dataset not verified as openly downloadable.
- Project use: literature comparison and model-design rationale, subject to full-text inspection.

### 4. Data-driven fouling modeling in crude oil heat exchanger (2023)
- DOI: https://doi.org/10.1016/B978-0-443-15274-0.50109-8
- Describes a real-refinery shell-and-tube crude preheat exchanger and a prediction model using planning, online sensor and laboratory-sample data.
- Data status: no open raw data verified.
- Project use: refinery-specific methodology reference only.

## Recent heat-integration and HEN optimization papers

### 5. Dyn2Heat – MILP Heat Exchanger Network Design for Batch Processes via Dynamic Optimization (2025)
- DOI: https://doi.org/10.1016/j.compchemeng.2025.109167
- Open-access paper; dynamic HEN design for batch processes, including equipment investment and spatial exchanger modeling.
- Data status: article accessible; no separate public raw plant dataset confirmed.
- Project use: dynamic optimization formulation and practical HEN design constraints.

### 6. An integrated algorithm framework for multi-objective optimization of heat exchanger networks considering temperature-dependent heat capacity (2025)
- DOI: https://doi.org/10.1016/j.ces.2025.121183
- Focuses on multi-objective HEN optimization with temperature-dependent heat capacity and non-isothermal mixing.
- Data status: case-study data should be checked in the article/supplement; no independent raw dataset verified in this pass.
- Project use: property-dependent heat capacity and optimization benchmark design.

### 7. Two-stage mathematical approach for automated heat exchanger network synthesis considering cost and numbers of subnetworks (2025)
- DOI: https://doi.org/10.1016/j.ces.2025.121225
- Addresses HEN synthesis, exchanger cost and network decomposition.
- Data status: article examples are described; no separate open raw dataset verified.
- Project use: network complexity, cost and controllability constraints.

### 8. Simultaneous Integration of the Methanol-to-Olefin Separation Process and Heat Exchanger Network Based on Bi-Level Optimization (2024)
- DOI: https://doi.org/10.3390/pr12050897
- Open-access paper combining process separation optimization and HEN integration.
- Data status: inspect article supplementary material before treating its case data as downloadable.
- Project use: process/HEN co-optimization methods.

### 9. Applied heat exchanger network retrofit for multi-period processes in industry: A hybrid evolutionary algorithm (2022)
- DOI: https://doi.org/10.1016/j.compchemeng.2022.107771
- Open-access paper on multi-period industrial HEN retrofit using a hybrid evolutionary algorithm.
- Data status: benchmark cases in the article; raw industrial plant historian data not confirmed.
- Project use: retrofit optimization and multi-period constraints.

## Open dataset and code leads

### 10. Open-source dataset of heat-integrated side-stream extractive distillation (HSSED, 2025)
- Paper DOI: https://doi.org/10.1016/j.psep.2025.107884
- Code/data repository: https://github.com/wsbai321/HSSED
- Dataset description: simulated heat-integrated side-stream extractive-distillation process; 39 measurement variables and 25 fault types at four severity levels (100 fault scenarios).
- Data status: repository publicly accessible; license metadata on the repository is not declared. Do not mirror or redistribute its contents until licensing is confirmed.
- Project use: strong process-dynamics and fault-diagnosis benchmark, but simulated and non-refinery; keep it separate from real plant evidence.

### 11. 2026 fouling experimental dataset (Zenodo)
- DOI: https://doi.org/10.5281/zenodo.18755474
- Record: https://zenodo.org/records/18755474
- Contains short-/long-term pressure-drop and temperature measurements, shell-side/tube-side tests and sensitivity data collected 2024–2025.
- Data files are being acquired by the repository workflow; this is a laboratory waste-heat/fouling rig, not a refinery.

### 12. 2024 variable-capacity heat-pump dataset (75 experiments)
- DOI: https://doi.org/10.5281/zenodo.14258572
- Record: https://zenodo.org/records/14258572
- Raw experimental Excel data for 75 tests: temperatures, gauge pressures, volumetric flow rates, compressor electric power and atmospheric pressure.
- License reported by the institutional portal: CC BY-NC 4.0. Preserve attribution and non-commercial conditions.

### 13. 2022 supercritical-CO2 tri-partite gas-cooler dataset
- DOI: https://doi.org/10.5281/zenodo.6405324
- Record: https://zenodo.org/records/6405324
- Experimental data for three brazed-plate heat exchangers and three operating modes; variables include CO2 inlet pressure/temperature/mass flow and water inlet temperature/mass flow.
- Data status: Zenodo record is open; license field should be confirmed before external redistribution.

### 14. DLR CoBra high-temperature heat-pump demonstrator (2024–2025)
- DOI: https://doi.org/10.82481/cobra.2025
- Record: https://zenodo.org/records/15862451
- Sensor/actuator readings sampled at 1 Hz across 23 test days, with CSVs, test protocols, P&IDs and summaries. The repository currently retains only three representative test-day ZIPs. No primary-source November 2026 correction appendix for heat-sink mass-flow sensor BFB003 has been verified; preserve the original readings and do not apply an undocumented correction.
- Data status: selected test-day archives are being acquired by the repository workflow; full record is about 327 MB.
- Project use: dynamic thermal-system validation only; not refinery data.

### 15. Global oil-refinery plant-level decarbonization pathways (2024)
- DOI: https://doi.org/10.5281/zenodo.14059681
- Record: https://zenodo.org/records/14059681
- Contains plant-level decarbonization and process-unit carbon-emission spreadsheets.
- Data status: public download; the Zenodo page does not clearly display a license. Keep source attribution and do not redistribute externally until terms are confirmed.
- Project use: refinery context and emissions benchmarking, not stream-level HEN calculations.

## Practical decision for the project

1. Use EPA and other plant-derived refinery data for refinery-specific stream/network analysis.
2. Use the 2026 fouling rig and 2022/2024 exchanger datasets to validate heat-transfer, pressure-drop and fouling submodels.
3. Use HSSED and CoBra only for process-dynamics / fault-diagnosis methods, clearly labeled as simulated or non-refinery.
4. Use refinery decarbonization spreadsheets for context and emissions analysis, not as heat-exchanger stream tables.
5. Do not combine data across different physical systems without harmonizing units, fluid properties, boundary conditions and provenance.
6. Keep the 61,170-sample Rijeka refinery series marked as permission-dependent until authors provide it; its paper's public availability statement is not the raw data itself.

## Source verification notes

- Search and source review performed on 2026-12-15.
- A paper's open-access status does not automatically make its underlying industrial dataset open.
- Where a raw dataset was not directly verified, this file explicitly marks it as literature-only / request-only rather than claiming acquisition.