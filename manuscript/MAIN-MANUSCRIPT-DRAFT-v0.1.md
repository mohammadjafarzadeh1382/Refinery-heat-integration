# Evidence-aware heat-integration assessment of published refinery process data: provenance, consistency and sensitivity of Pinch targets

**Manuscript status:** Working draft v0.1 — not submission-ready.  
**Draft date:** 2026-12-19  
**Target for complete internally audited draft:** 2026-12-22  
**Authors:** To be confirmed by all contributors before submission.  
**Corresponding author:** To be confirmed.

## Abstract (provisional)

Published refinery heat-integration studies provide process-stream tables and energy targets, but the evidential basis of reported quantities is heterogeneous: values may be measured-origin, source-calculated, transcribed, derived, aggregated or simulated. Treating all such values as independent measurements can overstate the strength of energy-balance checks and the reproducibility of engineering conclusions. This study develops a source-preserving workflow that links publication lineage and field-level provenance to arithmetic quality assurance, admissible Problem Table Algorithm (PTA) calculations and bounded sensitivity analysis. A constant-heat-capacity PTA implementation was applied to published stream tables for Shiraz distillation (seven streams), Zawia naphtha reforming (seven streams) and the Zawiya crude-distillation unit (nine streams). At the source-reported minimum approach temperatures, calculated minimum hot/cold utility targets were 0/0.273 kW for Shiraz, 23,457.156/10,882.814 kW for the Zawiya CDU, while the Zawia reformer was evaluated over a declared 10–30 °C sensitivity grid. For the latter, increasing ΔTmin from 10 to 30 °C increased both minimum utility targets by 389.242 kW and reduced maximum process heat recovery by the same amount. The analysis distinguishes arithmetic consistency from independent measurement validation and treats repeated Zawiya publications as one source lineage. The available evidence supports reproducible steady-state case calculations, but not raw-historian fouling prediction or independent industrial validation. The results show why engineering targets should be reported together with source dependency, case lineage and explicit limits on admissible interpretation.

**Keywords:** refinery heat integration; Pinch analysis; Problem Table Algorithm; data provenance; data quality; source lineage; sensitivity analysis; process integration.

## 1. Introduction

Heat integration is widely used to identify opportunities for recovering process heat and reducing external heating and cooling requirements. Pinch analysis provides a systematic thermodynamic basis for estimating minimum utility targets and locating temperature regions that constrain heat recovery. These calculations are only as defensible as the process data and system boundaries supplied to them. Published refinery studies may combine process measurements, process-computer snapshots, process-engineer estimates, calculated stream duties, PFD-derived values and aggregate energy summaries. A numerical calculation can therefore be reproducible while the evidential independence of its inputs remains limited.

This distinction is important in refinery preheat systems. Stream heat-capacity flow rates, supply and target temperatures, exchanger duties and utility loads are not always independently measured or reported. In some cases, duty is calculated from heat-capacity flow and temperature change; checking that duty against the same relationship verifies arithmetic but does not independently validate the underlying sensors. In other cases, repeated papers describe the same refinery and operating case, and should not be counted as independent evidence. Missing stream tables or inaccessible historian series further limit the types of model that can be validated.

Prior work has addressed uncertainty in process-integration retrofit studies, including Monte Carlo and sensitivity methods [1]. Robust HEN cleaning-schedule optimization under fouling and cleaning uncertainty has also been studied [2], as has integrated cleaning scheduling and flow control for refinery preheat trains [3]. Moving-window cleaning decisions [4] and monitoring methods that account for changing inlet conditions and exchanger interactions [5] are established research directions. Data-driven refinery exchanger fouling models have also been reported [6]. Accordingly, neither uncertainty-aware process integration nor fouling-aware cleaning optimization is claimed as new in this study.

The narrower question addressed here is how the provenance and dependency of published refinery process data should affect the admissibility and interpretation of heat-integration calculations. Specifically, the study asks: (i) which published refinery stream records can support steady-state Pinch targeting; (ii) how source-calculated and independently reported quantities should be distinguished during quality assurance; and (iii) how declared operating/design assumptions and source-version differences affect calculated utility targets.

The study makes three intended contributions: a machine-readable evidence classification linked to source lineage; a reproducible constant-CP PTA workflow applied to selected published refinery cases; and a transparent separation of deterministic sensitivity, arithmetic consistency and independent industrial validation. The contribution remains provisional until the focused literature review and closest-work comparison are completed.

## 2. Materials and methods

### 2.1 Study design and evidence boundary

This is a computational, source-audit and multi-case engineering assessment based on published refinery case studies. It does not use a newly acquired refinery historian cohort, conduct new plant measurements or perform experimental fouling tests. The refinery heat-integration cases are treated as separate evidence units. Values from different plants are never pooled into a synthetic common network or a fictitious operating time series.

Each input is assigned an evidence class: reported-measured-origin (where the source states that the value originated from measurements), source-reported, transcribed, source-calculated, project-calculated, simulated or aggregate. The classification describes the available evidence and does not imply that original raw measurements are accessible. For every checked relationship, the dependency between quantities is also recorded. In particular, a source duty calculated from CP and endpoint temperatures is not considered an independent duty measurement.

### 2.2 Case selection and source lineage

Three stream-level cases were processed by the common PTA runner:

1. **Shiraz distillation (2016):** seven published streams from Table I. The source reports an optimum ΔTmin of 22.3 °C. Stream duties were calculated by the source authors from operating inputs. The archived source is Khorshidi, Zare and Khademi, Table I, printed page 1270.
2. **Zawia naphtha reforming (2026):** seven published streams from Table 1. The source is Eltnay et al. (2026), DOI 10.26629/jtr.2026.03. A 10, 15, 20, 25 and 30 °C ΔTmin grid was evaluated as a declared sensitivity analysis; these grid points are not represented as the source's optimum.
3. **Zawiya CDU (2026):** nine published streams from Table 1 and associated case information in Table 2. The source is Ali et al. (2026), DOI as displayed by the journal: 10.5281/bjwzfy38. The 2022, 2024 and 2026 publications are treated as one Zawiya CDU lineage, not independent refinery replications. The 2026 stream table is the canonical PTA input for the reported base result.

Other public sources are reserved for contextual or secondary analysis. Preem LYR Part II contains 31 published rows from two units but is a subset of the Part I refinery inventory, not the full-site stream workbook. The Swedish refinery study reports 212 streams and site-level energy targets, but the complete machine-readable 212-row table is not available in the repository. Neither source is used to infer missing stream-level data.

### 2.3 Source-preserving quality assurance

Original source values are retained. Unit conversion and normalization create separate derived fields; missing values are not replaced with zero or inferred without an explicit method. For sensible-heat streams with constant heat-capacity flow, the arithmetic check is:

[
Q_{calc}=CP,|T_{supply}-T_{target}|
]

and the relative difference, where a source duty is available, is:

[
epsilon_Q=100rac{|Q_{calc}-Q_{source}|}{|Q_{source}|}.
]

This quantity is treated as an arithmetic consistency metric. It is not a measurement uncertainty, sensor-accuracy estimate or independent validation statistic when one of the checked fields was calculated from the others. Source conflicts are preserved as separate versions or quarantined records rather than silently corrected.

### 2.4 Pinch targeting

The constant-CP Problem Table Algorithm (PTA) was implemented in version 0.1.0. Hot-stream temperatures are shifted downward by ΔTmin/2 and cold-stream temperatures upward by ΔTmin/2. Sorted shifted temperature boundaries define enthalpy intervals. For each interval, the net heat-capacity flow is calculated from active hot and cold streams, and the interval enthalpy changes are cascaded to determine the minimum hot utility. The minimum cold utility follows from the overall heat balance. Maximum process heat recovery is reported separately.

The base method is restricted to sensible-heat streams with usable CP and defined supply/target temperatures. Phase-change or incompatible-boundary cases are not silently forced into the constant-CP formulation. All calculations are performed separately for each case. The declared common ΔTmin grid is interpreted as deterministic scenario analysis, not a probability distribution.

### 2.5 Reproducibility and numerical controls

The case runner is `scripts/run_pta_reference_cases.py`. It verifies Git blob hashes for each input stream table, records SHA-256 and Git blob identifiers for input, software and result artifacts, and writes a JSON run record, CSV summary and provenance manifest under `results/pta/`. The declared reproduction command is:

```bash
python scripts/run_pta_reference_cases.py
```

Unit tests, schema validation and CI checks are retained in the repository. A near-zero energy-identity residual is interpreted as an internal arithmetic consistency check only. It is not treated as an independent process measurement or plant validation.

## 3. Results

### 3.1 Evidence and case eligibility

The three cases contain 7, 7 and 9 published streams, respectively. Their source types are not identical. The Shiraz source reports duties calculated from operating inputs. The Zawia reformer source table is transcribed from operating/PFD inputs, and the CDU table is transcribed from process/PFD information. Consequently, the three cases support common-method PTA reproduction but do not provide three independent sets of sensor-validated stream duties.

The Zawiya CDU publications from 2022, 2024 and 2026 are treated as one source lineage. At ΔTmin = 20 °C, the 2024 and 2026 reported targets agree at displayed precision, whereas the 2022 source has a conflict between two duties and the corresponding CP/temperature endpoints. The 2022 values are retained as a source-version comparison, not silently substituted into the canonical 2026 stream table.

### 3.2 Pinch target calculations

**Table 1. PTA targets calculated from the published stream tables.**

| Case | Streams | ΔTmin (°C) | QHmin (kW) | QCmin (kW) | Maximum heat recovery (kW) |
|---|---:|---:|---:|---:|---:|
| Shiraz distillation 2016 | 7 | 22.3 | 0.000 | 0.273 | 25,812.816 |
| Zawia reformer 2026 | 7 | 10 | 4,158.104 | 3,640.845 | 4,469.398 |
| Zawia reformer 2026 | 7 | 15 | 4,255.414 | 3,738.156 | 4,372.088 |
| Zawia reformer 2026 | 7 | 20 | 4,352.725 | 3,835.466 | 4,274.777 |
| Zawia reformer 2026 | 7 | 25 | 4,450.035 | 3,932.777 | 4,177.467 |
| Zawia reformer 2026 | 7 | 30 | 4,547.346 | 4,030.087 | 4,080.156 |
| Zawiya CDU 2026 | 9 | 20 | 23,457.156 | 10,882.814 | 47,800.391 |

For Shiraz, the calculated hot utility target is zero and the cold utility target is approximately 0.273 kW at the source-reported ΔTmin of 22.3 °C. The source's calculated stream duties and the remaining exchanger-side inconsistencies constrain interpretation; the result is a reproduction of the published stream-table basis, not an independent closure of plant measurements.

For the Zawiya CDU, the calculated minimum hot and cold utility targets are 23,457.156 and 10,882.814 kW, respectively, at ΔTmin = 20 °C. Maximum process heat recovery is 47,800.391 kW. The result is tied to the 2026 published stream-table transcription and its stated boundary and constant-CP representation.

### 3.3 ΔTmin sensitivity for the Zawia reformer

Across the declared 10–30 °C grid, QHmin increases from 4,158.104 to 4,547.346 kW, and QCmin increases from 3,640.845 to 4,030.087 kW. Maximum heat recovery decreases from 4,469.398 to 4,080.156 kW. The endpoint change is 389.242 kW for each metric in absolute magnitude, corresponding to approximately +9.36% in QHmin, +10.69% in QCmin and −8.71% in maximum heat recovery relative to the 10 °C scenario.

The five grid points show a linear response in this particular case and interval representation. This should not be generalized to other refinery networks. The range is a deterministic response to the selected ΔTmin values and is not a statistical confidence interval.

### 3.4 Source-version comparison for the Zawiya CDU

At ΔTmin = 20 °C, the 2022 publication reports QHmin = 23,831.5 kW and QCmin = 10,882.8 kW. The canonical 2026 PTA result is QHmin = 23,457.156 kW and QCmin = 10,882.814 kW. The 2024 publication reports the same targets as the 2026 source at displayed precision. The 2022 hot-utility target is 374.344 kW (approximately 1.60%) above the 2026 result, while the cold-utility targets differ by only 0.014 kW. Because the 2022 stream table contains conflicting duty/CP/endpoint information, this comparison is a source-version diagnostic rather than an independent replication or a probabilistic uncertainty interval.

### 3.5 Numerical consistency and reproducibility

The archived PTA summary reports energy-identity residuals at or near floating-point precision for all seven case runs. The runner also records the exact input hashes and software artifact hashes. These checks support deterministic traceability and arithmetic consistency of the implemented calculations. They do not establish that the published inputs are independently measured, that all process boundaries are complete, or that the calculated targets match an unobserved plant operating state.

## 4. Discussion

### 4.1 Why provenance changes the interpretation of energy-balance checks

A duty calculated from CP and temperature endpoints can be useful for reconstructing a published stream table, but it cannot independently validate those same inputs. If the same algebraic relationship is used both to generate and to check a quantity, a near-zero residual is expected by construction. The result should therefore be described as internal arithmetic consistency. A stronger measurement-based validation requires independently acquired measurements, sensor metadata and a defined system boundary.

The same issue applies to repeated publication lineages. The Zawiya CDU 2022, 2024 and 2026 papers offer a useful opportunity to examine source-version consistency, but they do not represent three independent refinery replications. Treating them as independent would inflate the apparent evidence base and could understate source dependence.

### 4.2 Interpretation of ΔTmin sensitivity

The Zawia reformer scenario results quantify how a declared minimum approach temperature affects utility targets under the same stream inputs and constant-CP method. The increase in minimum utilities and decrease in heat recovery are consistent with the thermodynamic restriction imposed by a larger minimum temperature approach. The magnitude is case-specific. Since the five ΔTmin points are analyst-declared scenarios, they should not be interpreted as measured operating variability or as a probabilistic uncertainty distribution.

### 4.3 Fouling evidence and limits of temporal modelling

Published refinery fouling studies provide useful physical and operational context, but their existence does not imply that the underlying raw time series is publicly available. The EORC/Esfahan literature reports long-duration exchanger operating evidence, including a 1,256-day E155AB analysis, but the complete timestamped row-level series is not archived in this project. The REF-X publications describe 1,240 daily-average observations and publish geometry and model parameters, but the raw series, original tags and maintenance-event log are unavailable. These sources can support literature-based interpretation and, where inputs are sufficient, bounded model scenarios; they cannot support an independent temporal holdout or raw-data training claim in the present study.

### 4.4 Optimization solver diagnostics

The repository contains additional HEN feasibility and solver diagnostics for the Zawiya CDU. These are not part of the primary PTA target results. In particular, the full above-pinch CDU MILP reached a time limit without a primal incumbent, and the EXP-21N continuous relaxation has fractional binary variables. The results must not be presented as a solved integer exchanger network, a proof of infeasibility or a global optimum. They may be reported in supplementary material as transparent limitations of the attempted exchanger-level superstructure.

### 4.5 Implications for engineering practice

A published process table should be accompanied by a record of source lineage, field-level derivation, unit basis, missingness and the independence of any quantity used for checking. Engineering software should preserve source values and produce separate normalized and calculated fields. Reports should distinguish the reproducibility of a calculation from the validation of its inputs and from the validation of a resulting design against plant operation. This distinction is especially important when public sources provide steady-state snapshots or aggregate targets rather than raw historian records.

## 5. Limitations

1. The primary numerical analysis uses three published/transcribed stream tables and a constant-CP sensible-heat PTA. It is not a full refinery-wide network synthesis.
2. Stream duties in some cases are source-calculated or derived from the same inputs used in the consistency checks; independent measurement validation is therefore unavailable.
3. The Zawiya CDU publications are one source lineage. The 2022 source conflict is retained as a version comparison and is not resolved by assuming one value is correct.
4. The Zawia reformer ΔTmin grid is deterministic scenario analysis. No empirical probability distributions or confidence intervals are inferred from it.
5. The full machine-readable Swedish 212-stream table and the complete Preem LYR workbook were not acquired.
6. Raw refinery Historian series, tag crosswalks, data-quality flags and maintenance/cleaning event logs were not acquired. Temporal fouling prediction and independent industrial validation are outside the demonstrated scope.
7. The literature novelty review is incomplete; the candidate contribution is not yet confirmed as novel.
8. No full CDU above-pinch integer HEN solution, economic optimum or validated cleaning schedule is established by the reported PTA calculations.
9. A single-reviewer desk audit and automated checks do not replace independent human technical review or plant-side validation.

## 6. Conclusions (provisional)

A source-preserving and provenance-aware workflow was used to reproduce constant-CP Pinch targets from three published refinery stream-table cases. The results demonstrate that common numerical calculations can be made traceable to exact source tables and software artifacts, while the evidential status of the underlying quantities remains different across cases. In the Zawia reformer, the declared ΔTmin increase from 10 to 30 °C increased both minimum utility targets by 389.242 kW and reduced maximum heat recovery by the same amount. The Zawiya CDU source-version comparison revealed a material difference in the reported hot-utility target associated with a conflicting earlier stream-table version. These results support reporting engineering targets together with provenance, dependency and lineage information.

The study does not establish raw-historian validation, temporal fouling prediction, a full refinery HEN optimum or confirmed novelty. Further work requires independent review of the source transcriptions, broader literature screening, additional reproducible sensitivity analysis and access to licensed raw industrial data with tag and maintenance metadata.

## 7. Data and code availability

The analysis code, source-preserving transcriptions, provenance manifest, PTA outputs and quality-assurance records are maintained in the project repository:

https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration

The PTA reference cases can be regenerated with `python scripts/run_pta_reference_cases.py`. Copyright and licence conditions differ by source; repository availability does not imply that every source transcription may be redistributed. Exact branch commit, dependency versions and final output hashes must be inserted after the final clean reproduction run.

## References (working list; verify metadata and citation formatting before submission)

[1] Bergamini, R., Nguyen, T. V., & Elmegaard, B. (2019). Uncertainty and sensitivity analysis in process integration retrofit studies. *Frontiers in Energy Research*, 7, 108. https://doi.org/10.3389/fenrg.2019.00108

[2] Al Ismaili, R., Lee, M. W., Wilson, D. I., & Vassiliadis, V. S. (2019). Optimisation of heat exchanger network cleaning schedules: Incorporating uncertainty in fouling and cleaning model parameters. *Computers & Chemical Engineering*, 121, 409–421. https://doi.org/10.1016/j.compchemeng.2018.11.009

[3] Lozano Santamaria, F., & Macchietto, S. (2020). Stability of optimal closed-loop cleaning scheduling and control with application to heat exchanger networks under fouling. *Processes*, 8(12), 1623. https://doi.org/10.3390/pr8121623

[4] Dekebo, S. B., Oh, G.-T., & Lee, M.-W. (2023). Cleaning schedule optimization of heat exchanger network using moving window decision-making algorithm. *Applied Sciences*, 13(1), 604. https://doi.org/10.3390/app13010604

[5] Performance monitoring of heat exchanger networks using excess thermal and hydraulic loads (2023). *Chemical Engineering Research and Design*, 200, 225–243. https://doi.org/10.1016/j.cherd.2023.10.031

[6] Dologlu, P., Tabak, A., Vedin, A. E., & Kayar, G. (2023). Data-driven fouling modeling in crude oil heat exchanger. *Computer Aided Chemical Engineering*, 52, 685–690. https://doi.org/10.1016/B978-0-443-15274-0.50109-8

[7] Khorshidi, Zare & Khademi (2016). Shiraz distillation case, Table I, printed p.1270. https://zenodo.org/records/1128147/files/10006068.pdf

[8] Eltnay et al. (2026). Zawia naphtha reforming case, Table 1. https://doi.org/10.26629/jtr.2026.03

[9] Ali et al. (2026). Zawiya CDU case, Tables 1–2. DOI as displayed by journal: 10.5281/bjwzfy38. https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/view/181

[10] Svensson, E., Morandin, M., Harvey, S., & Papadokonstantakis, S. (2020). Studying the role of system aggregation in energy targeting: A case study of a Swedish oil refinery. *Energies*, 13(4), 958. https://doi.org/10.3390/en13040958

[11] Åsblad et al. (2014). *Pinch analysis at Preem LYR II — Modifications*. Chalmers University of Technology. https://research.chalmers.se/en/publication/198580
