# Evidence-aware reproducibility and heat-integration assessment of published refinery cases

**Assembled manuscript:** v0.2  
**Date:** 2026-12-19  
**Status:** Complete section assembly for internal review; NOT submission-ready.  
**Target:** Complete, internally audited manuscript by 1405-10-01 (2026-12-22).  
**Authors and corresponding author:** To be confirmed and approved by all contributors.  
**Working repository branch:** `feature/pta-engine-v0.1`

---

## Abstract

Published refinery stream tables are frequently used to estimate heat-integration targets, but reproducibility of the calculation does not by itself establish the reliability of the source data or the feasibility of a complete exchanger network. This study develops an evidence-aware computational workflow to reproduce selected published refinery Problem Table Algorithm (PTA) cases, audit source consistency and examine restricted heat-exchanger-network (HEN) allocation. Three refinery case lineages were assessed: Shiraz distillation, a Zawia catalytic reformer and the Zawiya crude-distillation unit (CDU). The constant-heat-capacity PTA calculations were archived with source provenance and machine-readable outputs, then checked using an independent interval-overlap implementation, energy-balance identities, source-table arithmetic audits and displayed-precision sensitivity experiments.

The canonical Zawiya CDU calculation at ΔTmin = 20 °C yielded minimum hot and cold utility targets of 23,457.156 and 10,882.814 kW, respectively, and maximum process heat recovery of 47,800.391 kW. The source audit identified unresolved exchanger-side duty discrepancies in the Shiraz case and conflicting C-1/C-2 enthalpy values in the 2022 Zawiya CDU publication lineage. A restricted CDU lower-pinch HEN formulation produced a feasible local allocation with ten exchanger-stage assignments and 17,716.679 kW of local heat recovery. The corresponding above-pinch MILP did not produce a primal incumbent within the tested solver limits and remains NOT_SOLVED; this is not evidence of infeasibility.

The workflow supports reproducible targeting and transparent evidence qualification from published steady-state inputs. It does not constitute independent industrial validation, a complete CDU network synthesis or temporal fouling validation, because raw refinery historian data with verified tags and maintenance-event records were not available.

**Keywords:** refinery heat integration; Problem Table Algorithm; pinch analysis; heat-exchanger network; reproducibility; source-data audit; utility targeting; computational optimization.

---

## 1. Introduction

Heat recovery in refinery process units is commonly studied through heat-integration methods that identify thermodynamic targets and guide the design or retrofit of heat-exchanger networks (HENs). Pinch analysis and the Problem Table Algorithm (PTA) provide a systematic route from hot- and cold-stream data to minimum utility targets, heat-recovery estimates and pinch locations. HEN synthesis, however, is a distinct and more demanding task: a thermodynamic target does not by itself specify a feasible exchanger network, establish equipment-level constraints, or demonstrate that a proposed topology can be implemented under process and operational restrictions. Structural optimization approaches to heat-recovery networks have therefore treated network configuration as an explicit optimization problem rather than as an automatic consequence of targeting (Papoulias and Grossmann, 1983). More recent super-targeting work has explicitly incorporated stream splitting and mixing into the pre-design and energy–capital trade-off (Ulyev et al., 2023).

A further complication is that the numerical outputs of a published case study are only as reproducible as the underlying stream data, definitions and source record. Stream tables may be transcribed from figures or tables, rounded to different precisions, calculated from other reported quantities, or repeated across later publications describing the same process unit. A small algebraic residual can confirm that a calculation is internally consistent with its inputs, but it cannot establish that the inputs are independent measurements or that the reconstructed case represents the refinery's operating state. Similarly, multiple papers describing one refinery unit should not be treated as independent plant replications merely because they have different publication dates. These distinctions matter when reported utility targets are compared, when source versions disagree, and when a calculation is presented as validation rather than reproduction.

Fouling adds a time-dependent layer to this problem. Deposits alter heat-transfer performance and can interact with flow distribution, operating conditions and cleaning interventions. Prior work has addressed refinery preheat-train dynamic modelling and optimization (Lozano-Santamaria and Macchietto, 2022), closed-loop cleaning scheduling (Lozano Santamaria and Macchietto, 2020), constrained state estimation for refinery HEN monitoring (Apio et al., 2023), and data-driven fouling detection or modelling (Dologlu et al., 2023; Ujević Andrijić and Rimac, 2025). Network-level thermal and hydraulic indicators have also been investigated (Patil et al., 2023), as have measurement-aided fouling monitoring and cleaning scheduling for a real-life 26-exchanger refinery CDU network (Trafczynski et al., 2023). Real-time refinery HEN leak monitoring using static and dynamic PCA/PLS has also been reported (Mohammed and Bin Shams, 2025). Deposition/removal-informed temporal estimation and cleaning-triggered multi-period prediction have been reported by the Ren–Han research group (Ren et al., 2025, 2026). The accessible records do not establish whether the industrial dataset in the 2026 study overlaps with either crude-oil dataset in the 2025 study. Accordingly, generic claims that data-driven fouling detection, dynamic refinery modelling, or cleaning-aware estimation are themselves new would not be justified by the present study.

Despite this established body of work, reproducing a published heat-integration case and assessing whether its evidence can support a stronger operational claim are not the same exercise. A published steady-state stream table can support a transparent PTA calculation, source-version comparison and sensitivity analysis to stated input precision. It does not, without the underlying timestamped records, provide the temporal observations required to estimate process variability, identify fouling trajectories, test chronological generalization, or validate cleaning-event effects. For example, the 2025 refinery preheat-train study by Ujević Andrijić and Rimac reports a substantial five-minute observation series, but its data-availability statement makes the underlying data available on request rather than as an openly downloadable dataset (Ujević Andrijić and Rimac, 2025). The 2025 refinery HEN leak-detection study by Mohammed and Bin Shams also states that its data are available from the corresponding author on reasonable request rather than publicly downloadable (Mohammed and Bin Shams, 2025). The distinction between a dataset described in a paper and a dataset actually available for independent analysis is therefore material to the design and scope of a reproducible study.

The present work addresses this issue through an evidence-aware computational workflow for refinery heat-integration cases. The workflow preserves source values separately from normalized inputs and project-derived quantities; records bibliographic version and case lineage; checks the arithmetic consistency of reported stream duties where the relevant basis is available; executes a reproducible constant-heat-capacity PTA; and quantifies selected source-version and displayed-precision sensitivities. It then treats exchanger-network formulation as a separate feasibility-screening problem, with explicit reporting of solver outcomes and unresolved cases. In particular, a time-limited optimization run without a primal incumbent is reported as **not solved**, not as infeasible. This distinction prevents computational limits from being misrepresented as physical impossibility.

The computational study currently uses three published refinery case-data lineages: the Shiraz distillation case, the Zawia catalytic-reformer case, and the Zawiya crude-distillation-unit (CDU) case. The 2022, 2024 and 2026 Zawiya CDU publications are treated as versions of one lineage, not as three independent refineries. The primary targeting set is restricted to cases for which the published stream tables provide the fields required by the constant-CP sensible-heat PTA. Source conflicts and incomplete exchanger-side information are retained as limitations or quarantined comparisons rather than resolved by undocumented imputation.

The study does not claim independent industrial validation, raw-Historian-based fouling prediction, temporal validation, or a completed retrofit HEN for every case. The available evidence is primarily published steady-state stream tables; raw timestamped refinery historian data with a verified tag crosswalk and maintenance-event record have not been obtained for the present analysis. The optimization experiments therefore assess the behaviour and limits of declared mathematical formulations on the archived case inputs. They do not establish that the resulting candidate allocations are plant-ready designs.

### 1.1 Aim and research questions

The aim is to establish a reproducible and evidence-traceable workflow for evaluating what published refinery heat-integration cases can—and cannot—support computationally.

The study is guided by four research questions:

1. **Reproducibility:** To what extent can selected published refinery stream tables be transcribed, provenance-tracked and reproduced using a constant-CP PTA implementation with machine-readable outputs and automated checks?
2. **Evidence sensitivity:** How do publication-version conflicts and explicitly modelled displayed-precision perturbations affect the calculated utility targets, heat-recovery estimates and their interpretation?
3. **Targeting-to-synthesis boundary:** When the PTA results are used to formulate restricted exchanger-network screening models, which cases and pinch regions yield feasible solutions, and which remain unresolved under the declared formulation and computational limits?
4. **Claim readiness:** Which conclusions are supportable from published steady-state tables alone, and which require raw timestamped historian data, tag definitions, process-property information or maintenance-event records?

### 1.2 Contributions

The contributions are deliberately framed around reproducibility and evidence qualification rather than an unsupported claim of a new universal fouling model:

1. **A provenance-aware case representation.** Published inputs, source-calculated values, project-calculated quantities and alternative publication versions are recorded separately, with explicit lineage rules to avoid counting repeated publications as independent refinery cases.
2. **A reproducible PTA calculation and audit workflow.** A constant-CP sensible-heat implementation, case runner, structured outputs, source guards, schema validation and regression tests provide a repeatable calculation path for the eligible published cases.
3. **Quantified source and display-resolution sensitivity.** The Zawiya CDU publication lineage is compared field-by-field, and deterministic perturbation experiments quantify sensitivity to the printed precision of the canonical stream table without treating those ranges as empirical measurement uncertainty.
4. **A separated targeting and network-formulation assessment.** Pinch targeting, candidate exchanger screening and restricted optimization formulations are reported as distinct analytical stages. Feasible solutions, time-limited unresolved models and proven infeasibility are not conflated.
5. **An explicit evidence boundary for fouling-related claims.** The study distinguishes prior literature that reports industrial fouling observations from raw datasets that are actually accessible for independent fitting or temporal validation, and specifies the data requirements for such validation.

The contribution is therefore a transparent computational and evidence-audit framework applied to selected refinery cases. The study does not claim that the current case set is statistically representative of refineries, that a source-table reproduction validates plant performance, or that a time-limited MILP proves the absence of a feasible network.

### 1.3 Paper organization

Section 2 describes the evidence classification, source acquisition and lineage rules, case eligibility, PTA implementation, sensitivity experiments and network-formulation workflow. Section 3 presents the published case inputs and source-quality findings. Section 4 reports PTA reproduction, source-version and precision sensitivity results, followed by the restricted HEN screening experiments. Section 5 discusses the implications for reproducibility, evidence quality and the targeting-to-synthesis boundary. Section 6 summarizes the conclusions and identifies the additional data and independent review required before operational or temporal fouling claims can be made.

---

## 2. Materials and methods

### 2.1 Study design and analytical boundary

This study uses a computational, source-audited, multi-case design to examine how provenance, arithmetic consistency, publication lineage and documented source conflicts affect the reproducibility and interpretation of refinery heat-integration targets. The analytical workflow links source records to admissible calculation inputs, performs steady-state heat-cascade calculations, and evaluates the sensitivity of utility targets to the minimum temperature approach.

The unit of analysis is a published process case or a separately identified publication version—not an individual refinery observation. Repeated publications describing the same underlying process data are grouped into a common lineage and are not counted as independent refinery replications. Cases from different plants are analysed separately; their absolute heat duties are not pooled as if they represented a common network.

The present evidence base consists primarily of published steady-state stream tables and process descriptions. It does not contain a complete, openly accessible, timestamped refinery historian cohort with a corresponding tag dictionary and verified cleaning-event log. Accordingly, the study is designed to assess reproducibility and evidence sensitivity of published heat-integration cases. It is not designed to train or independently validate a time-series fouling predictor.

### 2.2 Source acquisition, transcription and provenance classification

For each candidate case, the source record stores the bibliographic reference, DOI or stable URL, publication version, table/figure/page location, process boundary, source-file identifier or hash where available, licence/reuse status, and publication-lineage group. Numerical values are retained as source transcriptions; normalization is performed in separate fields and does not overwrite the original values.

Each field used in a calculation is assigned an evidence class:

1. **Reported-measured-origin:** the publication states that the value originated from plant or laboratory measurements; the underlying raw observation is not thereby considered available to this study.
2. **Source-reported:** a value explicitly printed in the publication without a demonstrated independent measurement basis.
3. **Transcribed:** a value copied from a source table, figure or document.
4. **Source-calculated:** a value calculated by the source authors from other reported quantities.
5. **Project-calculated:** a value derived by the present workflow from declared inputs.
6. **Simulated:** a value produced by a process or numerical model.
7. **Aggregate:** a site- or unit-level summary without row-level stream representation.
8. **Synthetic:** generated data; such data are not treated as evidence of industrial operation.

A separate dependency flag identifies whether a heat duty is independent of the heat-capacity flow rate and temperature endpoints used to check it. For example, when a source calculates duty as (Q=CP|T_s-T_t|), agreement with that same identity is an arithmetic reproduction, not an independent energy-balance validation.

### 2.3 Case eligibility and lineage control

A case is eligible for the primary constant-(CP) Problem Table Algorithm (PTA) analysis only when its process boundary is identifiable and each included sensible-heat stream has a defined hot/cold role, supply temperature, target temperature, usable heat-capacity flow rate, and consistent units. Missing values are retained as missing; no heat-capacity flow rate, pressure, composition, enthalpy, timestamp or cleaning event is imputed.

The primary calculation set currently comprises:
- Shiraz refinery distillation (2016), represented by seven published streams;
- Zawia naphtha reforming (2026), represented by seven published streams and five declared ΔTmin sensitivity runs; and
- Zawiya CDU (2026 publication version), represented by nine published streams.

The 2022, 2024 and 2026 Zawiya CDU publications are treated as one publication lineage. The 2022 stream-table inconsistencies are retained in a separate source-version audit and are not silently substituted into the 2026 base input. Kaduna VDU and academic HEN examples are retained as secondary method-reproduction or software-regression evidence where appropriate; they are not treated as independent measured-duty validation. PINCHCO Case 23 C10 remains quarantined from the base calculation because of a material source discrepancy.

Aggregate-only refinery studies and partial stream inventories are not converted into complete stream networks. In particular, reported stream counts or site-level targets are not used to reconstruct unavailable row-level process data.

### 2.4 Arithmetic consistency and source-data quality checks

For a sensible-heat stream with a reported heat-capacity flow rate, the project calculates:

[
Q_{calc}=CP,|T_s-T_t|
]

where (Q_{calc}) is in kW, (CP) is in kW K(^{-1}), and temperatures are in °C (temperature differences are numerically equivalent in K). Where a comparable source duty (Q_{source}) is available and non-zero, the relative arithmetic discrepancy is:

[
epsilon_Q=100\frac{|Q_{calc}-Q_{source}|}{|Q_{source}|}.
]

This metric is used to identify transcription, rounding, definition or source-version discrepancies. It is not interpreted as measurement uncertainty, a confidence interval or a physical tolerance. The independence status of each comparison is reported explicitly. Rows with incompatible boundaries, phase change, ambiguous units or insufficient inputs are marked not checkable rather than forced into the balance.

Original source values, calculated comparisons, and any alternative publication values remain separate. Material unresolved conflicts are quarantined from the base case and, where useful, retained as explicitly labelled sensitivity scenarios.

### 2.5 Constant-(CP) Problem Table Algorithm

The baseline targeting method is a constant-(CP), sensible-heat PTA. For a specified minimum approach temperature ΔTmin, hot-stream temperatures are shifted downward and cold-stream temperatures upward:

[
T_{h,shift}=T_{h,actual}-\frac{\Delta T_{min}}{2},
\qquad
T_{c,shift}=T_{c,actual}+\frac{\Delta T_{min}}{2}.
]

The sorted unique shifted supply and target temperatures define the temperature intervals. Within interval (k), the net heat-capacity flow rate is:

[
\Delta CP_k=\sum_i CP_{h,i,k}-\sum_j CP_{c,j,k},
]

and the interval heat balance is:

[
\Delta H_k=\Delta CP_k\,\Delta T_k.
]

The interval enthalpy changes are accumulated in a heat cascade. The minimum hot utility is the non-negative correction required to eliminate the minimum negative value of the unadjusted cascade. The minimum cold utility is the final cascade residual after this correction. The pinch is identified from the zero-residual cascade boundary, with shifted pinch temperature converted back to the corresponding actual hot- and cold-side temperatures.

The implementation explicitly handles interval ordering, stream participation, equal-temperature boundaries, zero-length intervals, sign conventions and numerical tolerances. The energy identity is checked for each run by reconciling total hot-side duty, total cold-side duty, heat recovery and utility targets. The calculation is limited to constant-(CP) sensible-heat streams; phase-change or variable-property streams require source-supported enthalpy segmentation and are not silently approximated by this implementation.

The source-reported ΔTmin is evaluated where it is specified and reproducible. A common sensitivity grid of 10, 15, 20, 25 and 30 °C is applied only where the archived stream data support the same constant-(CP) assumptions. A grid value is not described as the source optimum unless the source explicitly reports it as such.

### 2.6 Computational implementation and reproducibility controls

The PTA engine is implemented in Python and maintained in the repository as a versioned calculation module. A repository-relative runner loads the archived stream tables, verifies their Git blob identifiers against predeclared source guards, executes the declared case/ΔTmin combinations, and exports machine-readable result objects, a summary table and a provenance manifest.

Each result records the case identifier, source reference, input path and hash, evidence class, ΔTmin basis, stream count, interval cascade, utility targets, pinch information and energy-identity residual. The output is checked against a JSON Schema. Regression tests cover analytical and edge cases, while two separately transcribed educational examples (NPTEL Tutorial-02 Problem 1 and the Cornell/Towler–Sinnott example) are used as external numerical implementation benchmarks (NPTEL, n.d.; Zuckerman, 2015). These examples test algorithmic arithmetic against published teaching targets; they are not refinery cases, experiments or industrial validation.

The PTA baseline verification checkpoint reported 14 passing tests, successful bytecode compilation, successful schema validation for all seven case runs, and a maximum absolute energy-identity residual of approximately (3.64\\times10^{-12}) kW. Historical GitHub-hosted push run [50187189655](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50187189655) and pull-request run [50187197131](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50187197131) passed on the implementation revision used at that time. The push run completed regeneration, schema validation, output-commit and artifact-upload steps; the pull-request run independently completed tests, reproduction and schema validation. The committed seven-run interval-level JSON is retained with the summary CSV and provenance manifest. These checks establish computational reproducibility of the declared inputs, not independent industrial validation.

### 2.7 Sensitivity, uncertainty and scenario interpretation

Three conceptually different sources of variation are kept separate:

- **Operating or measurement variability:** variation in actual process measurements. It cannot be estimated from the currently archived steady-state tables alone.
- **Epistemic/source uncertainty:** ambiguity caused by missing fields, source rounding, conflicting publication versions, transcription uncertainty or uncertain data lineage.
- **Model/parameter uncertainty:** uncertainty in assumed model structure or parameters, including ΔTmin when treated as a design variable.

The ΔTmin grid is a deterministic design-sensitivity analysis, not a probability distribution. Source-version alternatives are only included when the alternative is documented in a primary source and the affected inputs can be traced. No probability distribution is assigned to a source discrepancy without evidence supporting that distribution. Where a defensible interval cannot be established, the result is reported as a discrete scenario comparison rather than a probabilistic uncertainty interval.

Cross-case comparisons use within-case changes relative to each case's own baseline. Absolute MW values from differently sized process units are not pooled as a common performance measure. Any decision ranking is reported only when objective functions, system boundaries and required economic inputs are complete.

### 2.8 Fouling evidence and conditional analysis

Fouling studies are evaluated separately from the PTA stream cases. The REF-X refinery preheat-train publication lineage provides exchanger geometry, model parameters, selected stream inlet conditions and fluid-property correlations, while describing 1,240 daily-average observations across five flow and seventeen temperature channels. The underlying row-level historian series, complete tag crosswalk and actual maintenance-event log are not available in the archived public sources.

Consequently, the REF-X evidence can support source/equation review and potentially a bounded, source-faithful nominal scenario only after the remaining model-equation and initial-state checks are completed. It cannot support exact reproduction of the published 1,240-day trajectory, parameter re-estimation from observations, or independent temporal validation. Rijeka's reported 61,170 five-minute observations are likewise not used for model fitting because the raw series is available only on request and is not present in the repository. No synthetic series is substituted for either industrial dataset.

The fouling component will be retained in the final manuscript only to the extent that every required model input and unit can be traced to a source. If that condition is not met, the analysis will be narrowed to an evidence/readiness assessment and the unavailable dynamic simulation will be excluded from the empirical results.

### 2.9 Reporting and claim boundaries

For each case, the manuscript reports the source lineage, stream count, evidence class, ΔTmin basis, total process duties, minimum hot and cold utilities, heat recovery, pinch temperatures, energy-identity residual, source discrepancies and exclusions. Tables and figures are regenerated from the version-controlled machine-readable outputs.

The following claims are outside the scope of the present evidence: independent industrial validation, sensor-level energy-balance validation, raw-historian-based fouling prediction, temporal generalization, and a universal refinery fouling model. The results are interpreted as reproducible calculations on published source tables with explicit evidence and provenance limitations.

### 2.10 Source-version and displayed-precision experiment

For the Zawiya CDU lineage, the 2022 and 2026 published stream tables were compared field-by-field using stream identifier, hot/cold role, supply temperature, target temperature and heat-capacity flow rate. The archived tables contain identical values for these five CP/T fields at displayed precision. PTA was therefore executed on both CP/T tables at ΔTmin = 20 °C. The 2022 calculation is explicitly classified as an arithmetic reconstruction from its printed CP/T values; it is not a reproduction of the 2022 article's reported utility target because that article's C-1/C-2 enthalpy-change entries conflict with its own CP×|ΔT| basis (Rahouma et al., 2022; Rashed et al., 2024; Ali et al., 2026).

A separate deterministic Monte Carlo experiment perturbed each canonical 2026 CP and temperature independently within half of its last displayed decimal unit, using 10,000 samples and a fixed seed. The resulting empirical distribution describes only the consequences of this explicitly assumed display-rounding model. It is not a measurement-uncertainty distribution, confidence interval, instrument-accuracy specification or process-variability model. No correlation structure or hidden source precision is inferred. Outputs include the input SHA-256 hashes, seed, sample count and full summary statistics.

The method is limited to assessing numerical sensitivity to publication precision. It does not estimate uncertainty in the actual refinery operating state and does not establish economic or operational materiality.


### 2.11 One-at-a-time printed-resolution sensitivity (EXP-13)

A deterministic one-at-a-time (OAT) analysis was performed on the canonical nine-stream Zawiya CDU 2026 table at the source-reported ΔTmin of 20 °C. For each stream, CP, supply temperature and target temperature were perturbed independently by plus and minus half of the last displayed decimal unit, leaving all other fields unchanged. The design therefore comprised 27 input parameters and 54 endpoint PTA executions. Integer-displayed temperatures were perturbed by ±0.5 °C. CP perturbations used half of the last displayed decimal unit for each individual source cell (e.g., H-3 CP 95.13: ±0.005 kW/K; H-1 CP 68.711: ±0.0005 kW/K). Each endpoint was checked for preservation of hot/cold temperature direction, positive CP and closure of the PTA energy identity.

The OAT ranking is metric-specific and reports absolute output changes in kW. Because input fields have different units and source display resolutions, these absolute changes are not normalized parameter sensitivities and should not be interpreted as intrinsic physical importance. EXP-13 is complementary to the simultaneous independent-uniform rounding propagation in EXP-12: it isolates individual input fields but does not estimate interactions among simultaneous perturbations. Neither experiment supplies empirical measurement uncertainty, sensor accuracy or process variability.

### 2.12 Restricted exchanger-network formulation and solver-status protocol

The network-screening stage is treated separately from PTA targeting. The PTA supplies thermodynamic utility targets and pinch-zone information; it does not prescribe a unique exchanger topology. Candidate-match enumeration and isolated exchanger-duty bounds are therefore used only as screening diagnostics. Individual candidate duties are not summed when they may draw on the same parent stream, and a candidate list is not interpreted as a complete or feasible network.

The subsequent restricted optimization experiments formulate stage-indexed exchanger-allocation problems for declared pinch regions and stream-segment structures. Where a parent stream is divided into equal branches, branch-level duties and parent-stream duty conservation are checked separately. The formulation includes explicit terminal-approach constraints and, in selected experiments, branch-cover cuts and branch-permutation symmetry-breaking constraints. These restrictions define the mathematical problem actually solved; results are not generalized to unrestricted HEN synthesis or a plant-ready retrofit design.

The experiments use SciPy/HiGHS (Virtanen et al., 2020; Huangfu and Hall, 2018) and, for the independent alternative-backend experiment, PySCIPOpt (Maher et al., 2016) with SCIP 10.0.2 (Hojny et al., 2025). Solver status is recorded together with time limit, incumbent availability, objective value, and physical residual checks. A time-limit termination without a primal incumbent is classified as **NOT_SOLVED**. It is not classified as infeasible, because no proof of infeasibility is supplied. An LP-relaxation optimum is reported only as a lower bound for the corresponding integer model and is not interpreted as a physical exchanger network. A feasible solution to a restricted region or structure is reported only for that declared formulation and is not generalized to the entire network.

For the CDU above-pinch model, the latest archived alternative-backend run used three equal branches per parent stream, nine stages, 90 candidate branch edges, 15 mandatory branch-cover cuts and 14 symmetry-breaking constraints. SCIP 10.0.2 reached its 300 s time limit without a primal incumbent. The result is therefore **NOT_SOLVED**; no above-pinch utility target, heat-recovery value or feasible allocation is inferred from that run. The associated run and artifact identifiers are recorded in the experiment report and repository workflow records.

All restricted optimization results are accompanied by formulation identifiers, source/input references, model dimensions where audited, solver and version, time limit, termination status, incumbent availability, and applicable branch/parent energy residuals. The present stage is a computational feasibility-screening investigation, not a complete synthesis, economic optimization or independent industrial validation.

---

## 3. Results

### 3.1 Admissible cases and computational coverage

The current PTA runner defines seven executions across three published refinery case lineages: one Shiraz distillation case, five ΔTmin sensitivity runs for the Zawia naphtha reformer, and one Zawiya CDU case. These seven executions do not represent seven independent plants or seven independent datasets. The five Zawia runs reuse one seven-stream source table, while the Zawiya CDU result belongs to one publication lineage whose earlier versions are separately audited.

The archived summary contains all seven declared execution rows. The provenance manifest identifies the source table paths, source references, input SHA-256 values, Git blob identifiers and software artifact hashes. The committed summary reports energy-identity residuals between zero and approximately (3.64\times10^{-12}) kW. These residuals indicate numerical closure of the implemented PTA identity for the archived calculations; they do not establish the accuracy of the source measurements or the completeness of the process boundary.

### 3.2 Shiraz distillation case

The Shiraz case contains seven transcribed streams (five hot and two cold) and was evaluated at the source-reported ΔTmin of 22.3 °C. The PTA returned a total hot process duty of 25,813.089 kW and a total cold process duty of 25,812.816 kW. The corresponding minimum hot utility was 0.000 kW, minimum cold utility was approximately 0.273 kW, and maximum process heat recovery was 25,812.816 kW (Khorshidi et al., 2016).

The difference between the total hot and cold duties is approximately 0.273 kW, which is very small relative to the process duty scale. The near-zero utility result is therefore sensitive to the printed precision and source-duty basis. It should not be interpreted as evidence that the physical refinery section operates with no external heating requirement. Applying each published stream FCP to the terminal temperatures printed for individual exchangers does not reproduce several exchanger schedule duties. The largest absolute diagnostic residual is 1,156.9 kW on the cold side of E104; H4 hot-side residuals are +224.468 kW on E104 and −224.312 kW on E105 and largely cancel across the two segments. These discrepancies remain unresolved because the paper does not provide sufficient information on flow splitting or exchanger-side stream basis. No source value was altered. Figure 4 visualizes these calculated-minus-reported diagnostics; they are not independent measured errors. The result is a reproduction of the transcribed stream-table calculation, not an independent validation of exchanger-level duties.

### 3.3 Zawia naphtha reformer: ΔTmin sensitivity

The seven-stream Zawia reformer table was evaluated at five declared ΔTmin values (10, 15, 20, 25 and 30 °C). These values form a sensitivity grid; except where independently stated by the source, they are not described as source-optimal design values (Eltnay et al., 2026).

| ΔTmin (°C) | QHmin (kW) | QCmin (kW) | Heat recovery (kW) |
|---:|---:|---:|---:|
| 10 | 4,158.104 | 3,640.845 | 4,469.398 |
| 15 | 4,255.414 | 3,738.156 | 4,372.088 |
| 20 | 4,352.725 | 3,835.466 | 4,274.777 |
| 25 | 4,450.035 | 3,932.777 | 4,177.467 |
| 30 | 4,547.346 | 4,030.087 | 4,080.156 |

Across the tested grid, increasing ΔTmin from 10 to 30 °C increased QHmin by approximately 389.242 kW (9.36%) and QCmin by approximately 389.242 kW (10.69%), while reducing maximum process heat recovery by approximately 389.242 kW (8.71%). The monotonic direction is consistent with the expected trade-off between a larger minimum approach temperature and reduced process-to-process heat recovery under the PTA assumptions.

The near-equal absolute changes in hot utility, cold utility and heat recovery follow from the fixed stream duties and the heat-cascade energy identity. They are not three independent effects. The sensitivity is specific to this published stream table and cannot be generalized to other refinery units without further cases and uncertainty analysis.

### 3.4 Zawiya CDU 2026 publication version

The Zawiya CDU case contains nine published streams (six hot and three cold) and was evaluated at the source-reported TAC optimum ΔTmin of 20 °C. The PTA returned total hot process duty of 58,683.205 kW, total cold process duty of 71,257.547 kW, QHmin of 23,457.156 kW, QCmin of 10,882.814 kW and maximum heat recovery of 47,800.391 kW (Ali et al., 2026).

The heat-recovery and utility values close the stream-duty identity at the precision recorded in the summary. The source audit separately identifies a small displayed-CP versus enthalpy-change rounding difference in the 2026 table. The 2022 publication reports QHmin = 23,831.5 kW and QCmin = 10,882.8 kW, compared with 23,457.156 and 10,882.814 kW in the matching 2024/2026 lineage. Thus the reported hot-utility target differs by −374.344 kW, while the reported cold-utility target differs by only +0.014 kW. This is a descriptive comparison of published targets, not a controlled sensitivity experiment: the 2022 C-1/C-2 enthalpy changes conflict with that same paper's CP×ΔT values, and the original HINT input is unavailable. The 2022 version is therefore retained as a comparison-only source record; the 2026 table is the canonical input for this PTA run. The 2024 and 2026 tables match at displayed precision and are treated as one data lineage, not independent replications (Rahouma et al., 2022; Rashed et al., 2024; Ali et al., 2026). Figure 5 compares the published utility targets but explicitly does not treat the 2022 target as independently reproduced.

### 3.5 Independent numerical implementation benchmarks

Two educational examples with explicit stream temperatures, heat-capacity flow rates and published utility/pinch targets were added as regression benchmarks. The independent interval-cascade calculations reproduce the NPTEL Tutorial-02 Problem 1 targets (QHmin = 3,025 kW; QCmin = 3,575 kW; shifted pinch = 35 °C) and the Cornell/Towler–Sinnott example targets (QHmin = 2,900 kW; QCmin = 600 kW; shifted pinch = 90 °C). Their corresponding actual hot/cold pinch temperatures also match the published examples (NPTEL, n.d.; Cornell University Process Design, n.d.).

These checks support the numerical implementation against known teaching examples. They do not validate the refinery source transcriptions, the refinery process boundaries, the physical accuracy of published data, or model performance under real plant operation.

### 3.6 Reproducibility and software verification status

The verification checkpoint reports 14 passing tests, successful Python compilation, successful validation of all seven result objects against the repository JSON Schema, and a maximum absolute energy-identity residual of approximately (3.64\\times10^{-12}) kW. The seven-run interval-level JSON, seven-row summary CSV, two figure-data CSVs and provenance manifest are committed. The JSON SHA-256 is `9b946291ae3a8e4894acb1e647c786fb6fc8a1efc01e5e3f48c8db0a0e43f4a7`; the summary CSV SHA-256 is `5bd6e1b1ee3fdc04212d43fdd45b7f0125c873edab4b9aecca3417e27163cf7a`.

The interval-level batch JSON `results/pta/CASE-RUNS-2026-12-18.json` is present in the current branch. Its SHA-256 and Git blob SHA-1 match the values recorded in the provenance manifest. A fresh download of the latest successful push-run artifact independently reproduced the same JSON SHA-256 and the same summary CSV SHA-256; the ZIP digest also matched the artifact metadata.

Historical GitHub-hosted Actions runs [50187189655](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50187189655) and [50187197131](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50187197131) passed on the implementation revision used at that time. The push run completed regeneration, schema validation, output commit and artifact upload; the pull-request run passed tests, case reproduction and schema validation, with the output-commit step correctly skipped for a pull-request event. These historical runs verify that declared PTA implementation revision only. Later manuscript and figure changes did not trigger a new hosted workflow because of the workflow path filters; they must not be described as tested by those runs.

### 3.7 Reproducible figure set

Seven editable vector figures are maintained under `manuscript/figures/` and are derived from committed PTA results, the source-lineage audit and the aligned-curve coordinate checks:

- **Figure 1 — Utility targets:** [`FIGURE-1-ZAWIA-UTILITY-TARGETS.svg`](figures/FIGURE-1-ZAWIA-UTILITY-TARGETS.svg). QHmin and QCmin are plotted against the five ΔTmin sensitivity values for the same Zawia seven-stream input.
- **Figure 2 — Heat recovery:** [`FIGURE-2-ZAWIA-HEAT-RECOVERY.svg`](figures/FIGURE-2-ZAWIA-HEAT-RECOVERY.svg). Maximum process heat recovery is plotted against ΔTmin for the same sensitivity runs.
- **Figure 3 — Evidence lineage:** [`FIGURE-3-EVIDENCE-LINEAGE.svg`](figures/FIGURE-3-EVIDENCE-LINEAGE.svg). The diagram distinguishes the three published refinery case lineages from the seven computational executions and states the raw-Historian/temporal-validation boundary.
- **Figure 4 — Shiraz exchanger-side diagnostic:** [`FIGURE-4-SHIRAZ-EXCHANGER-RESIDUALS.svg`](figures/FIGURE-4-SHIRAZ-EXCHANGER-RESIDUALS.svg). Calculated-minus-reported duties for each exchanger side; the E103 cold-side (+1,028.760 kW) and E104 cold-side (−1,156.900 kW) discrepancies remain unresolved.
- **Figure 5 — Zawiya publication-version targets:** [`FIGURE-5-ZAWIYA-SOURCE-VERSION-TARGETS.svg`](figures/FIGURE-5-ZAWIYA-SOURCE-VERSION-TARGETS.svg). Published 2022 versus 2024/2026 targets; the 2022 values are comparison-only and not reconstructed from a self-consistent source input. The hot- and cold-utility panels use independent vertical scales; interpret the printed values and percentage annotations rather than comparing bar heights across panels.

**Figure 6 — Zawia reformer aligned composite curves:** [`FIGURE-6-ZAWIA-REFORMER-ALIGNED-COMPOSITE-CURVE-2026-12-18.svg`](figures/FIGURE-6-ZAWIA-REFORMER-ALIGNED-COMPOSITE-CURVE-2026-12-18.svg). Shifted-temperature hot/cold composite-curve coordinates at ΔTmin = 25 °C; this is a targeting graphic, not an exchanger-network design.\n\n**Figure 7 — Zawiya CDU aligned composite curves:** [`FIGURE-7-ZAWIYA-CDU-ALIGNED-COMPOSITE-CURVE-2026-12-18.svg`](figures/FIGURE-7-ZAWIYA-CDU-ALIGNED-COMPOSITE-CURVE-2026-12-18.svg). Shifted-temperature hot/cold composite-curve coordinates at ΔTmin = 20 °C; the source is the published 2026 stream table.\n\nThe figures are vector SVG drafts. Before submission, review typography, journal column sizing, grayscale legibility, exact caption terminology and consistency with the final manuscript template. They do not add new empirical observations or independent validation.


### 3.8 EXP-12 — source-version and displayed-precision sensitivity

The archived 2022 and 2026 Zawiya CDU stream tables contain identical CP/T inputs for all nine streams at displayed precision. Running the constant-CP PTA at ΔTmin = 20 °C on both tables produced identical targets: QHmin = 23,457.156 kW, QCmin = 10,882.814 kW and heat recovery = 47,800.391 kW. Both energy-identity residuals were zero at reported floating-point precision. This is a CP/T-only arithmetic reconstruction of the 2022 input and not a reproduction of its published QHmin = 23,831.5 kW. The 2022 reported QHmin remains 374.344 kW above the PTA result from the CP/T values printed in its own table. The calculation does not identify the reason for the discrepancy.

The canonical 2026 table was then subjected to 10,000 independent uniform perturbation draws bounded by half the last displayed decimal unit of each temperature and CP field (seed 20261218). The baseline and 2.5th–97.5th percentile ranges were:

| Metric | Baseline (kW) | 2.5th percentile (kW) | 97.5th percentile (kW) | Relative percentile width |
|---|---:|---:|---:|---:|
| QHmin | 23,457.156 | 23,217.503 | 23,695.359 | 2.04% |
| QCmin | 10,882.814 | 10,674.217 | 11,093.997 | 3.86% |
| Heat recovery | 47,800.391 | 47,657.578 | 47,943.652 | 0.60% |
| Total hot duty | 58,683.205 | 58,474.329 | 58,890.889 | 0.71% |
| Total cold duty | 71,257.547 | 71,005.721 | 71,504.062 | 0.70% |

The percentile width is calculated relative to each baseline. Under this assumed display-rounding model, the utility targets vary more than the maximum heat-recovery estimate. Integer-displayed temperatures (±0.5 °C under the model) are a major contributor to the propagated spread. These percentiles are not empirical measurement uncertainty, confidence intervals, instrument accuracy or operating variability. They must not be used as probability statements about the refinery's actual performance.

The run used the canonical and historical input SHA-256 values recorded in the JSON output, and all 10,000 samples completed. Full numerical results and exact settings are archived under `results/source-sensitivity/`. This experiment quantifies display-precision sensitivity only; it does not demonstrate economic materiality or explain the historical source discrepancy.



### 3.9 EXP-13 — one-at-a-time printed-resolution sensitivity

The canonical nine-stream Zawiya CDU 2026 input was evaluated at ΔTmin = 20 °C using 27 one-at-a-time input perturbations (CP, supply temperature and target temperature for each of nine streams), with both low and high endpoints evaluated for each field. Thus, 54 perturbed PTA executions were completed in addition to the baseline. Integer-displayed temperatures were perturbed by ±0.5 °C. CP perturbations used half of the last displayed decimal unit separately for each source cell (e.g., H-3 CP 95.13: ±0.005 kW/K; H-1 CP 68.711: ±0.0005 kW/K). No parameter was excluded, and all perturbed streams retained their original hot/cold direction and positive CP. The maximum absolute energy-identity residual across the 54 endpoint calculations was (1.46\times10^{-11}) kW.

The baseline targets were QHmin = 23,457.156 kW, QCmin = 10,882.814 kW and maximum heat recovery = 47,800.391 kW. Total hot and cold process duties were 58,683.205 and 71,257.547 kW, respectively. The largest individual effects for each metric are summarized below; each value is the maximum absolute difference from the unperturbed baseline across the two endpoints.

| Output metric | Most influential input field(s) | Maximum absolute change (kW) |
|---|---|---:|
| QHmin | C-2 supply or target temperature | 119.282 |
| QCmin | H-6 target temperature | 114.798 |
| Heat recovery | C-1 supply temperature | 100.563 |
| Total hot duty | H-6 supply or target temperature | 114.798 |
| Total cold duty | C-2 supply or target temperature | 119.282 |

For comparison, the largest CP-only changes were 0.345 kW for QHmin (H-3), 0.460 kW for QCmin (H-5), 0.345 kW for heat recovery (H-3), 0.695 kW for total hot duty (H-5), and 0.108 kW for total cold duty (C-2). The larger temperature effects are conditional on the source table's integer-degree temperature display and the cell-specific CP display precision (two or three decimal places); they do not establish greater operational uncertainty or normalized physical importance. The detailed signed endpoint effects and per-metric rankings are archived in `results/oat-sensitivity/ZAWIYA-CDU-OAT-DETAIL-2026-12-18.csv`, with the experiment metadata and source hashes in `results/oat-sensitivity/EXP-13-ZAWIYA-CDU-OAT-2026-12-18.json`.

EXP-13 complements EXP-12 by isolating one source field at a time; it does not estimate interactions among simultaneous perturbations. These are deterministic printed-resolution sensitivity results, not empirical measurement uncertainty, confidence intervals, sensor-accuracy estimates, process variability or raw-Historian/independent industrial validation. The case remains a published steady-state stream-table reproduction under constant-CP PTA assumptions.


### 3.10 EXP-14 — primary-source transcription cross-check

A single-reviewer desk audit compared the four archived stream tables used by the three refinery PTA case lineages directly with their primary source PDFs: seven Shiraz rows, seven Zawia catalytic-reformer rows, nine Zawiya CDU 2022 rows and nine Zawiya CDU 2026 rows. No numeric transcription mismatch was identified in the checked stream IDs, classifications, endpoint temperatures, heat-capacity flow rates or source duty/enthalpy fields. The row-level CP×|ΔT| calculations and source-specific discrepancies are recorded in `research-management/EXP-14-PRIMARY-SOURCE-TRANSCRIPTION-CROSSCHECK-2026-12-18.md`.

The source cross-check confirms rather than removes the existing limitations. In the Shiraz case, the paper states that stream heat duties were calculated from operating temperature/flow inputs; they are not independent duty-meter observations. Applying the global stream FCP to individual exchanger-side terminal intervals still leaves unresolved discrepancies, including the E104 cold-side residual. In the Zawia reformer case, all seven table rows match the source and the row-wise CP×|ΔT| checks remain within printed rounding, but raw operating records are not supplied. In the 2022 Zawiya CDU table, the C-1 and C-2 enthalpy values conflict with the source's own CP×ΔT definition; those values remain preserved and the 2022 target is not claimed as independently reproduced. In the 2026 Zawiya CDU table, the source explicitly identifies the 0.006 and 0.008 kW cold-stream row differences and the 0.014 kW utility-balance residual as consequences of displayed CP rounding; the PTA calculation based on printed CP and temperatures therefore uses a slightly different total cold duty from the source enthalpy-column sum.

The audit also identified a Shiraz bibliographic pagination conflict: the primary PDF's printed pages run 1269–1276, while a WASET bibliographic export lists 1277–1284. The project records the PDF pagination and retains the conflict for final metadata resolution. EXP-14 is a desk audit by one reviewer, not an independent second-person review, independent industrial validation or raw-Historian validation.


### 3.11 EXP-15 — independent algorithmic cross-implementation verification

A separate interval-overlap implementation recomputed the constant-CP PTA without importing the repository engine or reusing its active-stream and cascade routines. It reproduced the three canonical refinery cases and all five Zawia reformer ΔTmin sensitivity executions at displayed precision. For the canonical Shiraz, Zawia reformer at ΔTmin = 25 °C, and Zawiya CDU cases, independently calculated QHmin/QCmin/maximum heat recovery were respectively 0.000/0.273/25,812.816 kW; 4,450.035/3,932.777/4,177.467 kW; and 23,457.156/10,882.814/47,800.391 kW. The complete seven-run comparison, interval counts and residuals are archived in the EXP-15 report.

The independent calculation integrated each stream's overlap with every shifted-temperature interval, accumulated the resulting net enthalpy cascade, and derived the utility targets and heat recovery from the cascade identities. The energy-identity residuals remained at approximately 10⁻¹² kW. The review found no numerical discrepancy in the reviewed engine equations or results within the constant-CP sensible-heat scope.

EXP-15 is an independent computational formulation, not an independent second-person review: both calculation paths use the same archived source transcriptions and modelling assumptions. It does not resolve the Shiraz exchanger-side discrepancy, the Zawiya 2022 source-duty conflict, or the absence of raw timestamped Historian and maintenance-event data. It does not constitute plant validation, exchanger-network design validation or fouling-model validation.

### 3.12 EXP-16 — pinch and heat-cascade verification

Independent reconstruction of the shifted-temperature intervals identified no internal pinch for Shiraz, one pinch for each of the five Zawia reformer sensitivity runs, and one pinch for the Zawiya CDU case. The Zawia reformer pinch pairs were (hot/cold actual temperatures) 210/200, 215/200, 220/200, 225/200 and 230/200 °C for ΔTmin values of 10, 15, 20, 25 and 30 °C, respectively. The Zawiya CDU pair was 126/106 °C at ΔTmin = 20 °C. Each pair satisfies the declared approach-temperature difference. The reformer pinch coincides with the C3 cold-stream supply endpoint after shifting; the CDU pinch coincides with the H-6 hot-stream supply endpoint after shifting.

All 81 interval heat-cascade rows were independently reconstructed from the source CSVs and matched the archived interval records within floating-point precision. Separate hot and cold composite-curve coordinate datasets were generated with independent enthalpy origins. They are not horizontally aligned, so no composite-curve utility-gap reading is claimed. Figure 1 and Figure 2 plotted coordinates match the five-run summary. Their revised versions use zero-based vertical axes to avoid exaggerating the modest changes across the ΔTmin grid.

No internal pinch was identified in the Shiraz transcription; its upper zero-cascade boundary is terminal and is not classified as an internal pinch. This is a mathematical result for the archived stream table, not proof that the physical refinery section lacks a pinch. EXP-16 does not establish measured operating temperatures, exchanger matches, network design, fouling behaviour or field performance.

### 3.13 Horizontally aligned composite curves and utility-gap verification (EXP-17)

The hot and cold composite curves were reconstructed for the Zawia reformer at ΔTmin = 25°C and the Zawiya CDU at ΔTmin = 20°C. Each curve was represented by cumulative enthalpy from its own lower shifted-temperature endpoint. The cold curve was then translated horizontally by QCmin so that the two curves coincide at the internal pinch. This construction reproduces the expected endpoint overhangs: QHmin at the upper end and QCmin at the lower end.

For the Zawia reformer, the shifted pinch is 212.5°C. The hot and cold cumulative enthalpies at the pinch before translation are 6,650.5861 and 2,717.8094 kW, respectively; their difference is QCmin = 3,932.7767 kW. The upper and lower endpoint gaps are 4,450.035 and 3,932.7767 kW, matching the PTA targets.

For the Zawiya CDU, the shifted pinch is 116°C. The corresponding hot and cold enthalpies before translation are 28,599.493 and 17,716.679 kW; their difference is QCmin = 10,882.814 kW. The upper and lower endpoint gaps are 23,457.156 and 10,882.814 kW, matching the PTA targets.

Figures 6 and 7 show the aligned curves; the coordinate and target checks are archived in the EXP-17 CSV outputs. This is an independent coordinate reconstruction from the same published stream tables, not independent validation of those source data. The constant-CP assumption remains, and the figures are energy-targeting graphics rather than a heat-exchanger-network design. Shiraz is not shown as a pinch-aligned curve because it has no internal pinch; its terminal cascade zero is not a valid internal pinch anchor. EXP-17 therefore closes the aligned-curve check only for the two selected internal-pinch cases.


### 3.14 Preliminary pinch-based HEN feasibility screen (EXP-18)

A preliminary above-/below-pinch segmentation was completed for the Zawia reformer (ΔTmin = 25°C; shifted pinch 212.5°C) and Zawiya CDU (ΔTmin = 20°C; shifted pinch 116°C). For both cases, the difference between cold demand and hot supply above the pinch reproduces QHmin; the difference between hot supply and cold demand below the pinch reproduces QCmin.

The aggregate heat-capacity-flow screens also have the expected sign. Above the pinch, total cold CP exceeds hot CP by 21.2944 kW/K for the reformer and 172.790 kW/K for the CDU. Below the pinch, total hot CP exceeds cold CP by 9.1488 and 178.141 kW/K, respectively. These are preliminary necessary-condition checks, not proof of an individually feasible exchanger-match topology.

EXP-18 does not specify exchanger matches, stream splits, exchanger count, area, pressure drop, metallurgy, fouling allowance, control strategy or economics. Detailed network synthesis must still allocate matches interval by interval, close exchanger duties and terminal temperatures, and verify the no-cross-pinch constraint. The archived results are a feasibility screen only, based on the same published steady-state stream tables and constant-CP assumption.

### 3.15 EXP-21 — restricted HEN allocation formulations and solver outcomes

The HEN stage was advanced from candidate-match screening to a sequence of restricted stage-indexed allocation formulations. These experiments were designed to test whether selected pinch-region and branch structures could produce allocations satisfying the declared thermal and conservation constraints. They do not constitute an unrestricted HEN synthesis model.

For the CDU above-pinch region, the initial nine-stage, three-equal-branch formulation contained 180 candidate branch edges. The HiGHS run reached its 120 s limit without a primal solution (EXP-21D). Subsequent runs increased the time limit to 300 s (EXP-21F), added an active exchanger-stage objective (EXP-21G), and introduced branch-permutation symmetry-breaking constraints (EXP-21H); none returned a primal incumbent. The symmetry-breaking set comprised 14 constraints and passed its toy-network and deterministic-regeneration checks, but did not resolve the CDU model.

A subsequent matrix audit (EXP-21I) characterized the CDU above-pinch MILP as 1,830 variables, including 1,020 continuous and 810 binary variables, with 2,858 constraints and 12,132 nonzero matrix entries (density 0.0023196). Its root LP relaxation was optimal with objective lower bound 15.664909 active matches, while 30 of the 810 relaxed binary variables were fractional. This is an LP-relaxation result only; it is not an integer-feasible network or a physical design.

Mandatory branch-cover cuts were then added in EXP-21J. Fifteen mandatory hot branches were represented by 15 cover cuts, each with six eligible edges. The sum of the branch-wise integer lower bounds was 24, and the root LP objective increased from 15.664909 to 24.000000 active matches. This strengthens the relaxation but does not establish integer feasibility or infeasibility. The combined cover-cut and symmetry-breaking HiGHS experiment (EXP-21K) again reached its 300 s limit without a primal incumbent.

Finally, EXP-21L repeated the CDU above-pinch MILP using an independent SCIP backend (PySCIPOpt 6.3.0 / SCIP 10.0.2), retaining the three-branch parent structure, nine stages, 90 branch-edge candidates, 15 cover cuts and 14 symmetry constraints. SCIP terminated at the 300 s time limit with no primal incumbent. The archived status is **NOT_SOLVED**; objective value, process heat recovery and minimum hot utility for this restricted above-pinch allocation are consequently null. This result is not evidence that the region is physically infeasible.

The lower-pinch CDU formulation in EXP-21E did return a feasible restricted allocation: ten exchanger-stage assignments and 17,716.679 kW of local heat recovery. The reported shifted terminal-gap violation was 0 °C relative to the declared shifted-temperature constraint; maximum branch and parent conservation residuals were 9.09 × 10⁻¹³ and 1.82 × 10⁻¹² kW, respectively. This is a feasible solution to the lower-pinch restricted formulation only. It does not resolve the separate above-pinch model or demonstrate feasibility of a complete CDU network.

The Zawia reformer formulation in EXP-21B/21C was reported feasible under its declared structures. CDU outcomes vary by region and formulation: the lower-pinch case above is feasible, whereas the above-pinch model remains unresolved under the tested formulations and solver limits. These findings must not be collapsed into a single claim that the full CDU HEN is either feasible or infeasible.

**Interpretation.** The experiments establish that restricted formulations can produce a physically checked allocation in some declared regions, while the CDU above-pinch model remains computationally unresolved. The LP lower bound, cut strengthening and alternative solver run provide formulation diagnostics, not a complete network solution. No total CDU heat recovery, total exchanger count, capital cost, retrofit recommendation or plant-ready topology is inferred from the partial lower-pinch solution.

**Reproducibility record.** The latest EXP-21L CI run is [50375143244](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50375143244), which completed successfully for the tests and SCIP diagnostic workflow. The archived EXP-21L report is `research-management/EXP-21L-CDU-ABOVE-PINCH-SCIP-ALTERNATIVE-SOLVER-2026-12-18.md`; the machine-readable result is `results/hen-screening/EXP-21L-CDU-ABOVE-PINCH-SCIP-2026-12-18.json`. A successful CI run verifies the declared software checks and artifact workflow; it does not convert the time-limited optimization into a solved model.

### 3.16 EXP-21N — structural matrix and continuous root-LP audit

EXP-21N intercepted the assembled CDU above-pinch MILP before integer optimization and captured the exact matrix with and without the 15 mandatory branch-cover cuts. The baseline model contains 1,830 variables (810 binary and 1,020 continuous), 2,858 constraint rows and 12,132 nonzero coefficients. Enabling the 15 cover cuts leaves the variable set unchanged and increases the model to 2,873 rows and 12,942 nonzeros. Thus, the cuts add exactly 15 rows and 810 nonzero coefficients; the matrix densities are 0.00231963 and 0.00246158, respectively.

The 60-second continuous relaxation of the strengthened model returned OPTIMAL (HiGHS status 7), with an objective/lower bound of 24.000000 active-match units. The sum of the relaxed activation variables is the same value, but 84 of the 810 activation variables are fractional. This confirms that the optimal LP point is not an integer activation pattern. The output is archived in `results/hen-screening/EXP-21N-CDU-ABOVE-PINCH-STRUCTURAL-LP-AUDIT-2026-12-19.json` and workflow artifact `pta-and-sensitivity-outputs-50508740185`.

EXP-21N does not run the full CDU MILP. It establishes a structural count reconciliation and a continuous-relaxation lower bound only; it does not prove integer feasibility, infeasibility or a physical exchanger network. The separate full above-pinch SCIP run remains **NOT_SOLVED** after 300 seconds without a primal incumbent. N1 (matrix capture/count reconciliation) and N2 (root-LP diagnostic) are complete; controlled symmetry/stage sensitivity and any further full MILP attempt remain open.

---

## 4. Discussion

### 4.1 Reproducible targeting is not equivalent to industrial validation

The results show that a constant-heat-capacity Problem Table Algorithm can be implemented as a reproducible computational workflow and applied consistently to selected published refinery stream tables. The canonical Shiraz, Zawia reformer and Zawiya CDU calculations were independently recomputed using a separate interval-overlap implementation, with utility targets and heat-recovery values agreeing at the displayed precision and energy-identity residuals on the order of 10⁻¹² kW (EXP-15). The independent pinch reconstruction and interval-cascade checks provide further evidence that the implementation is internally consistent for the archived inputs (EXP-16). These checks are important because they reduce the likelihood that the reported targets arise from a coding error specific to one implementation.

However, both computational paths use the same archived source transcriptions, case definitions and constant-CP assumptions. Their agreement therefore supports algorithmic reproducibility, not independent confirmation that the source tables represent measured plant operation. The distinction is especially important in refinery studies, where published stream tables can contain rounded values, derived duties, incomplete stream-side definitions or inherited values from earlier publications. The study's strongest defensible claim is consequently that the stated calculations can be reproduced from the stated published inputs under the declared assumptions. It cannot claim that the resulting targets have been validated against independent refinery historian measurements.

This boundary is consistent with the broader distinction between heat-integration targeting and network synthesis. Pinch targets identify thermodynamic utility requirements under a specified stream representation, whereas a feasible exchanger network requires additional decisions about matches, stream splitting, stage structure and equipment constraints. Structural optimization of heat-recovery networks has long treated network configuration as a separate synthesis problem (Papoulias and Grossmann, 1983). The present workflow adopts that separation explicitly rather than interpreting a PTA result as a completed network.

### 4.2 Source lineage and internal arithmetic consistency affect case interpretation

The three refinery case lineages do not provide three equally clean or independent evidence records. The Shiraz case has a near-zero calculated hot-utility target in the archived transcription, but the exchanger-side audit retains a 1,156.9 kW discrepancy for the E104 cold side. This quantity is a calculated-minus-reported diagnostic under the available transcription; it is not an independently measured error. Without the missing flow-split or exchanger-side basis, the discrepancy cannot be reconciled by assuming an undocumented allocation. The case remains useful for PTA reproduction and source-quality analysis, but its exchanger schedule should not be used as if every side duty had been independently verified.

The Zawia reformer case exhibits close arithmetic consistency between the reported stream data and the constant-CP calculation. Its maximum reported duty-consistency residual is approximately 0.00753% under the audited basis. This supports internal consistency of the tabulated case, but it does not establish independent measurement accuracy or operational representativeness. The distinction between an internally consistent published case and an independently validated plant dataset must therefore remain explicit.

The Zawiya CDU literature requires a further lineage qualification. The 2022, 2024 and 2026 publications describe the same refinery unit and should not be counted as three independent refinery replications. The 2024 and 2026 stream tables agree at displayed precision, whereas the 2022 source contains two material cold-stream enthalpy conflicts in C-1 and C-2: the source-reported magnitudes differ from CP×|ΔT| by +2,011.296 and −2,385.592 kW, respectively (calculated minus source). Using the printed CP and temperature values as PTA inputs gives QHmin = 23,457.156 kW and QCmin = 10,882.814 kW. Relative to these reconstructed values, the 2022 paper's reported QHmin of 23,831.5 kW is 374.344 kW higher, while its reported QCmin of 10,882.8 kW is 0.014 kW lower. The 2026 stream table is therefore used as the canonical input for the principal calculation, with the earlier version retained as a comparison-only source record rather than silently averaged or substituted. This is a practical example of why source version and case lineage are part of the numerical evidence, not merely bibliographic metadata.

Taken together, these cases indicate that automated arithmetic checks and provenance records can reveal where a result is reproducible but its source basis remains qualified. A low residual is useful evidence of calculation closure; it is not a general certificate of data quality. Conversely, a source discrepancy should not be hidden by choosing whichever value produces the most convenient target. The appropriate response is to preserve the conflicting values, identify the affected calculation, and narrow the claim.

### 4.3 Displayed-precision sensitivity should not be interpreted as process uncertainty

The displayed-precision perturbation experiment (EXP-12) sampled 10,000 seeded perturbations consistent with the reported decimal resolution of the canonical CDU stream table. The resulting P2.5–P97.5 ranges were 2.04% for minimum hot utility, 3.86% for minimum cold utility and 0.60% for heat recovery. These ranges quantify sensitivity to the chosen representation of printed values. They are not confidence intervals, sensor-accuracy intervals, estimates of process variability or empirical uncertainty distributions.

The one-at-a-time parameter experiment (EXP-13) further identified which reported stream quantities most strongly influence each target within the tested perturbation design. The largest QHmin response was associated with the C-2 supply/target temperature perturbations (119.282 kW); the largest QCmin response was associated with the H-6 target-temperature perturbation (114.798 kW); and the largest heat-recovery response was associated with the C-1 supply-temperature perturbation (100.563 kW). The maximum energy-identity residual across the perturbations was 1.46 × 10⁻¹¹ kW, indicating numerical closure of the implemented calculations over the tested input changes.

These findings are useful for prioritizing source-data review: parameters with larger target sensitivity deserve particular attention when checking transcription, unit conventions and source precision. They do not identify which input is actually uncertain in the operating plant, because the perturbation magnitudes are based on displayed precision rather than instrument calibration or operating records. A future empirical uncertainty analysis would require sensor accuracy specifications, calibration histories, timestamped process data, covariance or dependence information where relevant, and a declared uncertainty-propagation model. It should not be conflated with EXP-12 or EXP-13.

### 4.4 The HEN experiments expose the boundary between targeting and restricted network feasibility

The HEN experiments provide a more qualified result than the PTA calculations. Preliminary pinch-region screens and candidate-match diagnostics establish useful necessary conditions and identify potential matches, but they do not prove that a complete exchanger topology exists. Candidate exchanger duties also cannot be summed indiscriminately where multiple candidates share a parent stream, because this can double-count the same thermal capacity. The subsequent stage-indexed models were therefore treated as explicit restricted formulations with declared branch, stage and terminal-approach constraints.

Within these restrictions, the Zawia reformer formulations reported feasible allocations, and the CDU lower-pinch model produced a feasible local allocation with ten exchanger-stage assignments and 17,716.679 kW of local heat recovery. The reported shifted terminal-gap violation was zero, and the maximum branch and parent conservation residuals were 9.09 × 10⁻¹³ and 1.82 × 10⁻¹² kW, respectively. This is meaningful evidence that the particular lower-pinch formulation can produce an allocation satisfying its declared thermal and conservation checks. It is not evidence that the complete CDU network has been synthesized, because the above-pinch region remains a separate unresolved problem and the current formulation does not represent every equipment, hydraulic, control or retrofit constraint.

The CDU above-pinch model remained unresolved through a sequence of computational diagnostics. Extending the HiGHS time limit, changing the active-stage objective, adding branch-permutation symmetry-breaking constraints, auditing the matrix, strengthening the root relaxation with mandatory branch-cover cuts, and switching to the SCIP backend did not produce a primal incumbent within the declared time limits. The matrix audit found 1,830 variables, including 810 binary and 1,020 continuous variables. EXP-21N reconciled 2,858 baseline rows and 12,132 nonzeros against 2,873 rows and 12,942 nonzeros after adding 15 cover cuts. The root LP relaxation supplied a lower bound, and the cover cuts raised its objective from 15.664909 to 24 active matches. The strengthened LP optimum still contains 84 fractional activation variables. These are useful formulation diagnostics: they show that the relaxation can be strengthened and characterize the size and structure of the mathematical problem. They do not supply an integer-feasible network.

Most importantly, the SCIP run terminated at its 300 s time limit without a primal incumbent. The correct status is **NOT_SOLVED**. A time-limit termination without an incumbent is not an infeasibility proof, and the root LP relaxation is not a physical network. The inability of the tested solvers to find an incumbent may reflect formulation size, symmetry, branching difficulty, weak bounds or other computational characteristics; the present results do not isolate one definitive cause. It would therefore be incorrect to infer that no physically feasible CDU above-pinch network exists.

The contrast between the feasible lower-pinch subproblem and unresolved above-pinch subproblem also cautions against reporting one aggregate CDU HEN status. A complete design claim would require compatible solutions across the relevant pinch regions, consistent integration at the pinch boundary, parent-stream duty conservation, and equipment-level checks. The present partial allocation cannot support total CDU heat recovery, total exchanger count, capital cost, retrofit savings or a plant-ready topology.

### 4.5 Relationship to fouling monitoring and data-driven refinery studies

The literature already includes dynamic refinery preheat-train modelling and optimization under fouling (Lozano-Santamaria and Macchietto, 2022), closed-loop cleaning scheduling (Lozano Santamaria and Macchietto, 2020), constrained state estimation for monitoring an actual crude-distillation HEN (Apio et al., 2023), data-driven crude-oil exchanger fouling modelling (Dologlu et al., 2023), and neural-network or gradient-boosting fouling detection (Ujević Andrijić and Rimac, 2025). Network-level thermal and hydraulic monitoring (Patil et al., 2023), measurement-aided cleaning scheduling on a 26-exchanger CDU HEN (Trafczynski et al., 2023), real-time refinery HEN leak detection (Mohammed and Bin Shams, 2025), and deposition/removal-informed temporal estimation (Ren et al., 2025) have also been reported. The present study therefore does not claim that dynamic fouling modelling, machine-learning detection, cleaning-aware optimization or refinery HEN monitoring are novel in themselves.

The accessible publisher-indexed material for Dologlu et al. (2023) further narrows the data-driven novelty boundary. The study predicts daily overall heat-transfer rate up to 15 days ahead for a real-refinery crude-oil preheat train, using processed and planned crude-oil information, online sensor measurements and laboratory samples. Its described configuration contains eight identical parallel multi-pass shell-and-tube exchangers, with fouling described on both sides. The eight selected inputs include lagged shell-side temperature difference, lagged overall heat-transfer rate, lagged and rolling viscosity statistics, and a cumulative-sum feature whose exact variable is not visible in the indexed excerpt. The authors compare XGBoost, multiple linear regression, random forest, extra trees, gradient boosting, decision tree, LightGBM and multilayer perceptron, and report multiple linear regression as the best-performing model. Forecasts support cleaning scheduling and operating-condition changes. Crucially, the accessible source names the prediction target as overall heat-transfer rate calculated using a theoretical model; it does not establish a directly measured R_f target. Consequently, the present study cannot claim novelty for combining refinery crude-planning data, online measurements and laboratory samples in a data-driven heat-transfer/fouling predictor, or for using such predictions to support cleaning. The refinery identity, sample count, date span, cadence, exchanger pooling, exact cumulative-sum variable, temporal split, forecast errors, leakage controls and data-availability statement remain unverified because the complete chapter is inaccessible; no performance comparison against this study is made.

The Apio et al. (2023) publisher abstract confirms a real crude-distillation preheat-train application of constrained Kalman filtering with smoothing, but the publisher full text was not accessible for a direct equation-by-equation audit in this pass. A publicly accessible 2020 doctoral dissertation by the same lead author provides a detailed technical chapter on a closely related Brazilian refinery case (Apio, 2020, Chapter 4). The case is the second preheat battery downstream of the desalter; that battery has two mirrored branches, but only one branch is modeled, comprising five series counter-current shell-and-tube exchangers. The chapter describes 255 days of OSIsoft PI ProcessBook operating data sampled every 10 minutes, equipment-datasheet geometry and physical properties, and a CEKF followed by backward Rauch–Tung–Striebel smoothing. The estimator reconstructs missing temperatures and estimates fouling resistance. Its model contains 15 equations/states, eight output measurements and 19 inputs. Shell-side HE-2 temperatures are unavailable, so the chapter uses only a limited network connection and estimates missing values rather than independently validating them. Crucially, fouling resistance is augmented as a constant state with dRf/dt = 0; it is not governed by a mechanistic deposition/removal kinetic equation. Fluid properties are held constant despite acknowledged variation with temperature and crude API gravity. The thesis reports that the estimated HE-5 heat-exchange temperature difference falls from about 80 °C to 60 °C over 255 days, while HE-3 and HE-4 show near-zero estimated fouling slopes; the authors also warn that random resistance variations may reflect unmodelled process-property changes. These details narrow the interpretation: Apio is strong prior art for soft-sensor/state-estimator monitoring of refinery PHT fouling, but it does not establish a public raw-data benchmark, full-network measured energy-balance closure, a deposition-kinetics model, or a predictive cleaning optimizer. The 2020 dissertation and 2023 article are treated as a likely shared case lineage pending direct full-text comparison, not as independent refinery validations.

The full-text assessment of Lozano-Santamaria and Macchietto (2022) makes this boundary especially clear. Their Model A is a high-fidelity two-dimensional distributed thermo-hydraulic model, whereas Model B is a lower-order dynamic model with radial distribution and axial lumping; both are coupled to an Ebert–Panchal deposition/removal representation. Their comparison across 37 exchangers in eight literature HENs uses synthetic operating trajectories generated by Model A; it is not a set of 37 independent plant datasets. A separate industrial hot-end refinery case comprises five exchanger units represented by nine shells. The 2020 companion paper reports actual daily-average inlet-stream flow-rate and temperature measurements spanning 1,240 days for this same case lineage. Importantly, the 2020 study then uses a predictive plant model with time-varying fouling-deposition parameters as the simulated plant; simulated outlet responses must not be presented as raw measured historian outputs. The 2022 paper uses the same industrial case and reports 1,240-day daily-average plant measurements, then assesses one-year cleaning/flow-split optimization by comparing Model B predictions with Model A simulations. Its reported 0.31 K furnace-inlet crude-temperature difference and 1.4% operating-cost difference are model-to-model assessment results, not independently reproduced results here or direct validation against measured plant economics. The 2020 paper further establishes prior art in closed-loop schedule stability through metrics for task allocation, task sequence and task timing, and compares terminal-cost penalties, freezing selected future decisions, and explicit penalties on schedule changes. The matching equipment tags and 1,240-day horizon mean the 2020 and 2022 papers must be treated as one industrial case lineage, not independent replications. The present manuscript must therefore keep its contribution focused on source provenance, reproducibility of published steady-state cases, bounded network-allocation formulations, and explicit evidence-readiness limits—not on a new fouling-control method.

The contribution is narrower: it examines the reproducibility and evidential limits of published steady-state heat-integration cases, then separates their thermodynamic targeting results from restricted HEN allocation experiments and from the data requirements of temporal fouling validation. This is complementary to temporal monitoring studies rather than a replacement for them. The case-table workflow can establish a transparent steady-state baseline and identify which additional process information is needed before a time-dependent model can be evaluated.

The distinction between reported industrial observations and accessible raw data is material here. Ujević Andrijić and Rimac (2025) report 61,170 five-minute observations for an industrial exchanger, but the underlying data are available on request rather than as an open direct download. The repository does not currently contain a raw historian export with a verified tag dictionary, units, timestamp convention and cleaning/maintenance event chronology. Accordingly, no training, temporal holdout evaluation or independent fouling-prediction validation can be claimed from that series at this stage. The prepared data request remains unsent, and acquisition is an external dependency rather than a completed research task.

If such data are obtained, the validation protocol requires preservation of raw and cleaned files, immutable hashes, tag and unit checks, timestamp and missingness audits, independent hot- and cold-side energy-balance calculations, and chronological rather than random row-wise evaluation. Cleaning and overhaul events must be retained as explicit temporal boundaries. A single-site time-ordered holdout could support a carefully bounded single-site validation claim if the data pass the stated gates; cross-refinery generalization would require a second independent site. A laboratory mini-plant dataset may provide a separate robustness test but cannot substitute for refinery historian validation.

### 4.6 Implications for reproducible process-integration research

The combined evidence suggests four practical implications. First, stream-table provenance and publication lineage should be treated as part of the model input, because version conflicts can materially change utility targets. Second, reproducibility should be tested at more than one level: code-level tests, independent algorithmic implementation, interval/cascade reconstruction, source arithmetic audits and explicit solver-status recording answer different questions and should not be collapsed into one generic validation label. Third, sensitivity ranges must be named according to the source of perturbation; displayed-precision sensitivity is not empirical uncertainty. Fourth, optimization outcomes should be reported with the exact formulation, solver, time limit and incumbent status so that a computational timeout is not misrepresented as physical infeasibility.

The current repository workflow supports these practices through machine-readable results, source records, regression tests, schema checks and archived experiment reports. The successful continuous-integration run confirms that the declared software tests and diagnostic workflow executed successfully for the recorded revision. It does not independently verify the scientific validity of the source publications, prove a full HEN solution, or establish industrial performance. CI is evidence of software-process reproducibility, not a substitute for scientific peer review or independent plant data.

### 4.7 Limitations and next research steps

Several limitations delimit the conclusions. The principal PTA cases are drawn from a small number of published case-data lineages and are not a statistically representative sample of refineries. The calculations use constant heat capacities and sensible-heat stream representations; they do not yet establish the effect of temperature-dependent properties, phase change, composition variation or pressure-dependent enthalpy. The Shiraz exchanger-side discrepancy and the Zawiya 2022 duty inconsistency remain source limitations. The HEN models use restricted stage and branch structures and omit several equipment and operational constraints needed for a retrofit design. The CDU above-pinch MILP remains computationally unresolved. Finally, no raw refinery historian dataset with verified tags and event records has been acquired for independent temporal fouling validation.

The next research steps should therefore be sequenced rather than conflated: (i) complete independent source-transcription and equation review; (ii) verify bibliographic metadata and exact source-page support for every manuscript claim; (iii) decide whether the CDU above-pinch model warrants a physically justified reformulation, decomposition or alternative superstructure rather than further unstructured time-limit increases; (iv) obtain and quality-audit a permitted raw industrial dataset; and (v) only then evaluate temporal fouling models using leakage-resistant chronological tests. Until those steps are complete, the manuscript should remain framed as an evidence-aware reproducibility and bounded computational assessment of published refinery cases.


### 4.8 Updated fouling-monitoring prior art and narrowed novelty

Recent primary-source checks materially narrow the novelty space. Dologlu et al. (2023) already describe a real-refinery crude-oil PHT model that uses crude-planning, online sensor and laboratory data to forecast daily overall heat-transfer rate up to 15 days ahead and support cleaning scheduling. The complete chapter remains inaccessible, so its exact validation protocol and metrics cannot be compared; nevertheless, the broad combination of these data streams and forecast-informed cleaning is not a defensible first-of-kind claim.

The Tehran case reported by Bayat et al. (2012) provides a useful but bounded industrial reference. The source describes one CDU pre-heater with 618 tubes, one shell pass and 24 baffles; the fouling CFD itself is reduced to a single 0.5 m tube domain. The plant inputs are both-side inlet/outlet temperatures, crude tube-side volumetric flow, crude composition and cumulative operating time during the first three months after overhaul. The article reports average conditions of 490 K crude inlet, 538 K shell inlet, 0.79 m/s crude velocity and 455 W m⁻² K⁻¹ shell-side heat-transfer coefficient. However, the timestamped historian rows, sampling cadence and numerical fouling-resistance series are not released; the plotted resistance is calculated from shell- and tube-side effects. Thus this source supports an operating-point and mechanism-level comparison, not reproducible independent time-series validation or a full HEN energy/utility balance. Fukumoto et al. (2025) use two industrial refinery cases, but neither should be counted as two new independent historian datasets. Their Tehran pre-heater case is explicitly reused from Bayat et al. (2012; DOI 10.1016/j.enconman.2012.05.003), making the two publications one Tehran case lineage. Their second case is an anonymized Japanese refinery supplied by one member company of the Society of Chemical Engineers, Japan Fouling Prevention Committee, with two exchangers (A/B) and operating conditions assembled from one year of data; only a small portion of the series is plotted, and the row count, cadence, dates and company identity are undisclosed. Asphaltene and salt fractions in the Japanese crude were not measured and were assumed from the Tehran case. Fukumoto's bibliography explicitly cites Kansha et al. (2022) and Mei et al. (2023), while the acknowledgement identifies the Japanese committee data-provider pool; this supports ecosystem continuity but does not prove the same company, exchanger or rows. The work is a weak-coupling CFD simulator calibrated against fouling resistance, not a public raw historian release. Similarly, Ren et al. (2026) report one industrial exchanger dataset and share lead authors with Ren et al. (2025), but the accessible publisher record does not identify the plant or time series. Neither paper can be counted as an independent additional refinery validation without case-level provenance. The Rijeka literature must be grouped by site rather than publication. The 2022 Ujević Andrijić et al. paper, the 2024-online/2025-issue Rimac and Ujević Andrijić paper, and the 2025 Sensors paper all acknowledge INA/MOL–Refinery Rijeka and share the same research group. They constitute one identified Rijeka site lineage, not three independent industrial sites. Only the 2025 Sensors paper exposes a detailed case: one AES exchanger and 61,170 five-minute observations over slightly more than seven months; the 2024 and 2022 records do not establish whether the same exchanger or non-overlapping historian windows were used. Ujević Andrijić and Rimac (2025) provide full-text evidence of refinery virtual sensing using clean-operation LSTM/XGBoost outlet-temperature baselines, followed by calculation of fouling resistance from clean-versus-real heat-transfer coefficients. Their single Rijeka exchanger series contains 61,170 five-minute observations over slightly more than seven months, but the publisher states that the data are available on request rather than as an open download. Their chronological development/deviation-detection design and the reported extrapolation limitation of XGBoost are relevant methodological constraints, not evidence that the present project has independently validated a refinery model.

Patil et al. (2022, 2023) establish excess thermal/hydraulic monitoring under feedback control and its extension to exchanger networks with interactions. The 2023 paper's indexed case-study description identifies HEN-2 from Smaïli et al. (2002), a ten-exchanger benchmark network tested under flow/setpoint scenarios with 5% measurement noise; it should not be described as a new refinery historian validation. Ren et al. (2025) establish a hybrid deposition/removal plus TCN-BiGRU framework with cleaning-triggered online adaptation and monotonicity constraints. These sources rule out broad claims to be first in refinery fouling monitoring, virtual sensing, HEN thermal/hydraulic monitoring, cleaning-aware prediction, or hybrid temporal deposition/removal modelling.

Accordingly, the paper's defensible contribution must remain centered on the specific reproducible process-integration assessment actually delivered by the repository: source-audited published stream tables, transparent heat/energy-balance reconstruction, constrained HEN/utility calculations, and explicit computational-status reporting. It must not be presented as a new refinery fouling predictor, a raw-historian validation, or an industrially deployed cleaning optimizer. The Dologlu, Patil and Ren full-text/data gaps remain explicit limitations; the Rijeka series remains inaccessible to this project unless a documented request and permitted transfer are completed.


### 4.9 Additional soft-sensor prior art and dataset independence

Mei et al. (2023) also report a data-driven soft sensor for crude-oil fouling monitoring in a heat-exchanger network, using online industrial operating data and predicting future fouling for cleaning-schedule support (reported R² approximately 0.90). This means the paper must not claim first use of data-driven soft sensing for crude-oil HEN fouling or first use of fouling forecasts to inform cleaning. The accessible record does not identify the plant, time window, sample count or public raw-data location, so its overlap with the Rijeka, Apio, Dologlu or Ren datasets remains unresolved. A later 2024 CFD paper's secondary discussion describes Mei's method as splitting a refinery shell-and-tube exchanger history into an induction period up to 100 days and a crude-oil fouling period from 100 days onward, with separate linear regressions for overall heat-transfer coefficient U. This is secondary evidence only because Mei et al. (2023)'s full text remains unavailable here; it does not prove reuse of the Kansha dataset rows. A full-text predecessor by the same substantially overlapping author group (Kansha et al., 2022) documents historical online data from four Japanese refinery companies (Cosmo Oil, ENEOS, Idemitsu Kosan and Taiyo Oil), with 31 exchanger/data cases distributed across four refinery cases (14/12/3/2). It derives R_f from U and relates it to cumulative processed crude volume; the detailed validation is on refinery A. The 2022 and 2023 papers should therefore be treated as one probable shared Japanese refinery-data lineage, not independent datasets, unless the 2023 full text establishes distinct sites or periods. Exact row-level reuse is not yet proven, and the raw historian series are not publicly downloadable from the reviewed source.

The Ren et al. (2025) publisher preview confirms three evaluation datasets: two crude-oil cases cited as references [39] and [40], plus a crystalline-fouling case from a sodium-aluminate evaporation process at an alumina plant in southwest China. The preview does not expose the identities of references [39] and [40] or the dataset-level sample and split details. Consequently, the three cases cannot be counted as three independent refinery sites; the alumina case is not refinery validation, and the crude-oil case lineages must be matched before any independent-site generalization claim.

The literature audit therefore reports a publication lineage ledger rather than a raw count of papers or datasets. Shared-case possibilities are kept explicit, and the manuscript does not claim independent industrial validation from published case descriptions alone.


### 4.10 Ren-group dataset lineage: unresolved references and possible reuse

The publisher preview for Ren et al. (2025) states that its two crude-oil datasets are sourced from references [39] and [40], but the accessible preview does not expose those final bibliography entries or the Table 1 case identifiers. A secondary IDEAS/RePEc record lists only references matched to its database; that partial list is not the complete numbered bibliography and cannot be used to identify the publisher's [39] and [40]. Their identities therefore remain unresolved.

A related 2026 article by Ren, Han and co-authors reports one industrial heat-exchanger dataset and a cleaning-triggered multi-period ConvBiLSTM model. The shared lead authorship and research-group lineage make reuse of one industrial dataset plausible, but neither accessible abstract identifies the plant, exchanger, feed, or observation period sufficiently to prove overlap. These publications must be treated as potentially related case lineages, not as independent industrial validations, until the full texts or authors' dataset descriptions establish otherwise.

This uncertainty reinforces the paper's evidence rule: publication count is not dataset count, and dataset count is not independent-site count. No numerical claim about the number of independent crude-oil refinery sites is made.

### 4.11 Rijeka refinery case: one site lineage, one documented exchanger series, and a balance-data boundary

The Rijeka publications provide a useful industrial reference but must be counted by site lineage rather than by paper. Ujević Andrijić et al. (2022), Rimac and Ujević Andrijić (published online in 2024 and in a 2025 issue), and Ujević Andrijić and Rimac (2025) all acknowledge INA/MOL Refinery Rijeka. The accessible records do not establish whether the same exchanger or historian window is reused in all three studies. They therefore represent one identified refinery-site lineage, not three independent industrial validations. Only the 2025 *Sensors* article discloses a detailed data count: 61,170 five-minute observations from one AES shell-and-tube exchanger over slightly more than seven months after overhaul and cleaning. The six process channels are the hot- and cold-side inlet/outlet temperatures and the two stream mass flow rates. The article also reports four crude categories and laboratory measurements of density, BSW, asphaltene, nitrogen, salt and water. It does not publish the raw historian rows; its data statement says that the data are available on request.

This case is relatively well specified for one-exchanger thermal-performance analysis: the exchanger area is 207 m², with 556 tubes, one shell pass, two tube passes and 13 baffles; atmospheric residue is on the hot side and reduced crude on the cold side. Nevertheless, the six process channels do not by themselves permit independent energy-balance closure. The hot- and cold-side duties require synchronized heat capacities or enthalpy functions, and the article's enumerated laboratory variables do not establish complete Cp(T, composition) information for both streams. The published fouling resistance is calculated from measured versus model-predicted clean heat-transfer coefficients; it is not an independent sensor or laboratory measurement. Its clean baseline is fitted to the first 5,000 observations, followed by a 1,000-point deviation-detection segment, so the latter should not be described as a conventional independent generalization test.

Compared with Apio's five-exchanger branch, Rijeka provides all four terminal temperatures and both flow rates for its single documented exchanger, while Apio's case has missing shell-side temperatures around HE-2 and estimates some unmeasured states. Compared with Lozano-Santamaria and Macchietto's nine-shell refinery case, Rijeka provides finer five-minute sampling, whereas Lozano reports daily-average inlet-stream measurements over 1,240 days and uses model-generated plant responses in parts of its assessment. These cases are complementary, not interchangeable: Rijeka is strongest for single-exchanger process-channel structure; Apio and Lozano provide richer network-level model/topology context. None supplies this project with a public raw historian export and complete synchronized enthalpy/property package. The project therefore cannot claim independent reconstruction, energy-balance closure or validation using Rijeka data. Its manuscript use is bounded to industrial prior art, a source-audited data-requirement comparison and a clear statement of the remaining data-access dependency.

### 4.12 Lozano refinery case: 1,240-day measured inputs are not a public historian dataset

Lozano-Santamaria and Macchietto describe a real refinery hot-end preheat train comprising five exchanger units represented by nine shells (E01A/B through E05A/B). The 2020 and 2022 papers report daily-average plant measurements of inlet-stream flow rates and temperatures over 1,240 days; matching equipment tags and horizon identify one shared industrial case lineage. The 2020 schedule-stability study subsequently uses a predictive plant model with deliberately modified fouling-deposition parameters as its simulated plant. The 2022 model-assessment study also generates synthetic operating trajectories with distributed Model A for the 37-exchanger/eight-network model comparison. Such simulated outlet responses and model-to-model errors are not raw historian observations or independent field-validation data. The 2020 Appendix A, Table A2 and the 2022 equipment/stream tables do provide valuable nominal geometry, fouling/cleaning parameters, stream conditions and physical-property specifications. The 2022 Table 3 CSV is an equipment/model specification table, not a 1,240-day process-data download. The accessible publications do not provide a synchronized row-level historian export, complete measured exchanger outlet/pressure-drop matrix, timestamp quality flags or full time-varying thermophysical-property histories. They therefore support a reproducible literature-model reconstruction and source-audited topology/equipment benchmark, but not independent measured network energy-balance closure or raw time-series training/validation. The 1,240-day case is one industrial lineage shared by the 2020 and 2022 papers, not two independent refinery datasets. The source text also contains an unresolved inlet-stream count inconsistency (five streams versus “crude oil and five recycle streams”); stream identifiers must be transcribed from the figure/table rather than inferred from that sentence.


### 4.13 Preem and the Swedish 212-stream case: published inventories are not raw historian datasets

The Preem Lysekil inventory illustrates why the provenance of a published stream table must be retained alongside its numerical values. The 2013 report (Andersson et al., 2013) describes an inventory assembled from process-flow diagrams, process-computer screenshots, internal studies and process-engineer input. The screenshots were captured on 23 April 2010 under a stable operating situation, while the inventory work was carried out during November–December 2011. Stream duties were calculated using flow and physical-property information; the report explicitly states that flow or composition could be unavailable and that some values were estimated using nearby equipment information and engineer input. It also identifies missing instrumentation, instrument accuracy, uncertain composition/phase behaviour and instrument-location ambiguity as sources of duty mismatch. The underlying per-unit extraction workbook is administered by CIT Industriell Energi, and the complete stream sheet is referenced in a separate *Pinch Analysis at LYR-Data* document rather than supplied as a public machine-readable workbook. The 2014 companion report (Åsblad et al., 2014) does publish selected ICR 810 and MHC 240 stream tables, but these are partial unit-level tables, not a complete refinery inventory. Accordingly, the present study may reproduce these published subsets with explicit table provenance; it cannot treat them as a full refinery historian dataset or claim independent stream-level energy-balance closure.

A separate 2020 Swedish refinery study (Svensson et al., 2020) reports an inventory of 212 thermal streams (90 cold and 122 hot), with aggregate cold and hot duties of 1,226 MW and 1,372 MW. The authors state that temperatures and heat loads for most refinery exchangers were collected in 2008 with process-engineer assistance. The reviewed full text does not disclose a complete 212-row stream table or raw time-series export. These aggregate totals are therefore useful as a published system-level benchmark, but they cannot be expanded into invented stream-level records or independently audited enthalpy balances. The source also describes steam-flow indications as rough estimates. Finally, the reviewed sources do not establish that this unnamed Swedish refinery is the same site or data lineage as Preem Lysekil; the two cases are kept separate. These boundaries reinforce the manuscript's evidence-aware position: published inventory data can support reproducible targeting only to the extent that the underlying stream definitions and numeric fields are actually disclosed.


The selected Preem source tables were transcribed into the repository as `datasets/Preem-LYR-2014/selected-streams-ICR810-MHC240.csv` (31 rows across ICR 810 and MHC 240). For PTA reproduction, the published duty and temperature span imply an apparent heat-capacity flow, but this derived quantity is not a measured physical property. The adjacent dataset README preserves the table-specific exclusions and prevents the partial transcription from being misrepresented as a full refinery dataset.


### 4.14 Preem HCU: a useful reconciliation benchmark, not a historian validation set

The 2015 Chalmers thesis (Murcia Mayo, 2015) provides a second, more focused Preem Lysekil source: a Hydrocracker Unit stream appendix with 19 published stream records (including the split entries 810-5A and 810-5B) and a separate table of 32 temperature variables and bounds. This makes the case useful for demonstrating source-faithful stream transcription, uncertainty handling, and data reconciliation alongside the existing 31-row ICR 810/MHC 240 transcription from the 2014 report. The thesis reports that the proposed reconciled network places all but two of the 32 temperature values within specified bounds, with two gross errors identified; however, the authors describe the result as preliminary and a recommendation. These tables are steady-state/process-data evidence, not a public timestamped historian series. The published material does not supply a complete synchronized set of pressure, composition, flow, thermophysical properties, and paired exchanger-side measurements, so independent measured energy-balance closure remains unavailable. The 2015 HCU appendix must also remain distinct from the 2014 ICR/MHC tables until stream-level overlap is explicitly mapped. Finally, the separate 2020 Swedish refinery paper reports 212 thermal streams, but its reviewed source does not establish Preem Lysekil as the site; the manuscript must not call these "212 Preem streams."


### 4.15 SOPC Suez ADU: a valuable aggregate HEN benchmark with confidential stream data

Abo-mousa et al. (2023) identify SOPC (Suez, Egypt) as the provider of actual industrial data for an atmospheric crude-distillation unit processing more than 5,000 t/day. Two operating modes are examined. The paper states that supplementary Table S1 and Table S5 contain process-stream supply and target temperatures, heat duties, flow rates and specific heat capacities; however, its data-availability statement explicitly classifies the data used as confidential, and the accessible institutional repository copy reviewed here did not provide the supplementary workbook. We therefore retain the case as an aggregate-level HEN benchmark rather than claiming possession of the stream table. The first mode reports 23.94 MW fired-heater duty and 26.09 MW total cooling, with ΔTmin about 25°C; the second reports 28.24 MW total hot utility and 30.3941 MW total cooling, with pinch temperatures of 195°C/170°C. These reported utility targets and retrofit savings are literature-derived scenario results, not independent measurements of realized post-retrofit savings. A separate 2021 paper on a “Middle East Petroleum Refinery” reports a ten-exchanger CDU and aggregate utilities (Hussein et al., 2021), but its site identity is not established as SOPC and it must remain a separate unresolved refinery lineage.

### 4.16 Egyptian delayed-coker and CDU cases: HEN reconstruction candidates, not historian datasets

Alazmi et al. (2024) describe an unnamed Egyptian delayed-coker unit with 29 exchanger units and approximately 36 process streams. Their Pinch-based graphical revamp reports 4.72 MW hot-energy savings, 4.83 MW equivalent electricity savings, and 11%/13% relative energy/CO2 reductions. These are modeled scenario outcomes, not measured post-retrofit results. The accessible publisher record supports the case scale and aggregate outcomes, but the complete stream table and supplementary-data status were not verified row by row in this audit. The case is therefore a high-priority candidate for source-faithful steady-state HEN reconstruction once the article's tables are obtained; it is not a raw historian dataset. The refinery identity is not disclosed in the accessible record and must not be equated with SOPC Suez.

Gadalla et al. (2015) report a rigorous simulation of an Egyptian 100,000 bbl/day CDU and associated HEN, with source-author validation against actual column, product-cut and HEN operating details and a maximum reported error of 5%. The paper reports a 50.3 MW minimum heating requirement at deltaTmin = 24 C and an approximately 16% energy reduction in one optimization case. This source-authored model validation is not equivalent to this project's access to raw plant data. No public raw historian export or complete machine-readable stream table was established in the reviewed material. The refinery identity remains undisclosed and separate from SOPC and the 2024 delayed-coker case.

The Egyptian literature register consequently keeps four distinct records: SOPC Suez ADU (2023), unnamed Egyptian delayed coker (2024), unnamed Egyptian CDU (2015), and the “Middle East Petroleum Refinery” CDU (2021). No evidence currently proves a shared physical site. The 2024 and 2015 papers may support reproducible steady-state HEN/model reconstruction if the source stream tables can be extracted; none supplies a verified public timestamped historian dataset for time-series fouling training or independent field validation.

The 2024 delayed-coker source also has a version-control issue: its 15 May SSRN preprint reports rounded hot-energy and equivalent electricity savings of 4.8 MW and 4.8 MW, while the final journal version reports 4.72 MW and 4.83 MW. These are two versions of one case, not independent evidence. The final journal publication is the canonical citation and its values are used here; the preprint figures are retained only in the audit ledger.

### 4.17 Composite delayed-coker benchmark for deterministic Pinch verification

The 2012 Natural Resources Canada/CanmetENERGY delayed-coker example supplies a transparent source for software-level Pinch verification: 18 exchanger/service records, segmented 9 barg steam utility data, existing and target utility loads, cross-pinch duties and selected retrofit economics. Its provenance must remain explicit: the report amalgamates four existing delayed-coker units and states that the composite is identical to none. The records therefore support deterministic regression and source-transcription QA, not claims about one refinery, raw historian access or independent industrial validation. The 18 rows are exchanger services rather than 18 independent streams, and the tables do not disclose the flow, Cp, composition, area, U, pressure-drop or time-series data needed for a complete measured network balance or fouling analysis.

The archived arithmetic reproduces the source totals at displayed precision: 42.66 MW existing hot demand, 69.04 MW existing cold demand, 65.89 MW target cold utility, 8.88 MW steam-pinch crossing and 10.58 MW air-cooling-pinch crossing. The selected-project summary totals 9.57 MW, CAN$1.293 million/year credit and CAN$1.640 million investment. These are source-table arithmetic checks, not independent thermodynamic validation; the retrofit savings remain modeled engineering outcomes. The report's Crown copyright status is retained, and no blanket open redistribution permission is presumed.

---

## 5. Conclusions

This study developed and documented an evidence-aware computational workflow for reproducing published refinery heat-integration targets and examining the boundary between thermodynamic targeting and restricted heat-exchanger-network (HEN) allocation. Across the three refinery case lineages considered—Shiraz distillation, the Zawia catalytic reformer and the Zawiya crude-distillation unit (CDU)—the constant-heat-capacity Problem Table Algorithm (PTA) calculations were archived with source provenance, machine-readable outputs and numerical checks. A separate interval-overlap implementation reproduced the canonical calculations at the reported precision, while energy-identity residuals remained close to floating-point numerical tolerance. These results support reproducibility of the implemented calculations from the transcribed published inputs; they do not establish independent accuracy of the underlying plant data or validate the targets against refinery historian measurements.

The case audits demonstrate why numerical reproducibility must be interpreted together with source quality and publication lineage. In the Shiraz case, the stream-table PTA calculation is reproducible, but the exchanger-side comparison retains an unresolved 1,156.9 kW E104 cold-side discrepancy because the published information does not establish the necessary flow-split or exchanger-side basis. The Zawia reformer table is internally consistent with its reported stream duties to within the audited printed precision, with a maximum relative difference of approximately 0.00753%; this is an arithmetic consistency result rather than independent measurement validation. The 2022, 2024 and 2026 Zawiya CDU publications represent one case lineage, not three independent refinery replications. The 2022 source contains conflicting C-1 and C-2 enthalpy values relative to its stated CP×ΔT relation, and its reported hot-utility target is 374.344 kW above the PTA reconstruction from its printed CP and temperature values. The 2026 table was therefore retained as the canonical CDU input, while the earlier publication was preserved as a qualified comparison record.

For the canonical Zawiya CDU case, the PTA calculation at ΔTmin = 20 °C yielded QHmin = 23,457.156 kW, QCmin = 10,882.814 kW and maximum process heat recovery of 47,800.391 kW. The 10,000-draw displayed-precision experiment and the one-at-a-time perturbation study show that the calculated utility targets are sensitive to the printed resolution of selected stream temperatures and heat-capacity flow rates. Those experiments characterize sensitivity to a declared rounding model only; they do not quantify instrument uncertainty, operating variability or confidence intervals. The five-point Zawia reformer sensitivity grid likewise provides a case-specific illustration of the effect of ΔTmin under the adopted PTA assumptions, not a general refinery-wide relationship.

The HEN investigations show that a reproducible PTA target does not by itself establish a complete exchanger network. The restricted CDU lower-pinch formulation produced a feasible local allocation with ten exchanger-stage assignments and 17,716.679 kW of local heat recovery, satisfying the reported terminal-gap and branch/parent energy-balance checks. In contrast, the tested CDU above-pinch MILP formulations did not produce a primal incumbent within the specified solver limits. Their status remains **NOT_SOLVED**; neither the solver timeouts nor the strengthened LP relaxation establish physical infeasibility or a complete network design. Consequently, the current results do not support claims of a fully synthesized CDU HEN, total network heat recovery, retrofit savings, capital cost or plant-ready topology.

The study's contribution is therefore methodological and evidential: it combines reproducible PTA calculations, explicit publication-lineage handling, source-arithmetic diagnostics, printed-precision sensitivity, independent computational cross-checking and carefully qualified HEN optimization outcomes in one traceable workflow. It also makes explicit the evidence needed to move from published steady-state stream tables toward industrial fouling analysis. Because the repository does not contain a permitted raw refinery historian export with verified tag definitions, units, timestamps and maintenance-event chronology, no temporal fouling prediction, time-ordered industrial validation or cross-refinery generalization is claimed.

Future work should prioritize (i) independent review of the source transcriptions, equations and case boundaries; (ii) resolution of the remaining bibliographic and source-page checks; (iii) a physically justified reformulation or decomposition of the CDU above-pinch problem, with solver status and incumbent evidence reported transparently; and (iv) acquisition and quality assurance of raw industrial historian data, including tag crosswalks and cleaning/maintenance events. Only after these prerequisites are met should temporal fouling models be trained and evaluated using chronological holdouts, with a separate site required for any cross-refinery generalization claim.

In summary, the present work establishes a reproducible and auditable computational baseline for selected published refinery cases and identifies the limits of the available evidence. It does not claim independent industrial validation or a complete CDU exchanger-network solution. Maintaining that distinction is central to the reliability and interpretability of the reported findings.

---

## 6. Data and code availability

The analysis code, source-preserving transcriptions, provenance manifests, machine-readable PTA outputs, sensitivity experiments, solver diagnostics and figure drafts are maintained in the project repository:

https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration

The PTA reference cases are regenerated with `python scripts/run_pta_reference_cases.py`. Other experiment-specific reproduction commands and environment/solver requirements are recorded in the corresponding experiment protocols and reports. Source-specific copyright and licence restrictions remain applicable; repository availability does not imply permission to redistribute every source transcription or publisher document.

The final manuscript must identify the exact commit used for the clean reproduction run, software/dependency versions, input and output hashes, and the licence conditions of every shared dataset and supplementary file.\n\nThe manuscript-wide numerical text-to-output audit is documented in `research-management/MANUSCRIPT-NUMERICAL-CROSSCHECK-2026-12-19.md`; it records the selected PTA, sensitivity, composite-curve and HEN values checked against committed machine-readable outputs. This is a consistency audit, not an independent second-person scientific review.

---

## 7. References

**Working bibliography generated from the repository's central BibTeX register (38 records).** The author lists are abbreviated for this working draft. Before submission, remove uncited records, expand author lists to the target journal's rules, verify all author/title/volume/page/DOI metadata, and apply the selected journal's reference style. Records reviewed only at abstract or metadata level must not be described as full-text reviewed.

1. Apio, A., Martinelli, G. B., Trierweiler, L. F., et al. (2023). Fouling monitoring of a heat exchanger network of an actual crude oil distillation unit by constrained extended Kalman filter with smoothing. Chemical Engineering Communications, 210(12), 2229–2248. https://doi.org/10.1080/00986445.2023.2202316

2. Ujević Andrijić, Ž., & Rimac, N. (2025). Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting. Sensors, 25(16), 4936. https://doi.org/10.3390/s25164936

3. Ren, C., Han, J., Sun, L., & Yang, C. (2025). A deposition–removal-informed hybrid temporal model for online fouling estimation of industrial heat exchangers under parameter variability and nonstationarity. Energy, 337, 138367. https://doi.org/10.1016/j.energy.2025.138367

4. Dologlu, P., Tabak, A., Vedin, A. E., & Kayar, G. (2023). Data-driven fouling modeling in crude oil heat exchanger. Computer Aided Chemical Engineering, 52, 685–690. https://doi.org/10.1016/B978-0-443-15274-0.50109-8

5. Patil, P., Srinivasan, B., & Srinivasan, R. (2023). Performance monitoring of heat exchanger networks using excess thermal and hydraulic loads. Chemical Engineering Research and Design, 200, 225–243. https://doi.org/10.1016/j.cherd.2023.10.031

6. Rahouma, A. A., Krir, N. A. M., & Abduallah, A. (2022). Optimizing Design of Heat Exchanger Network Grassroots for Crude Oil Distillation Unit at Zawia Oil Refining Plant. International Science and Technology Journal, 31. https://www.stcrs.com.ly/istj/docs/volumes/Heat%20Exchanger%20Network.pdf

7. Rashed, A., Sakal, S., Ali, A., & Abduallah, A. (2024). Simplified Superstructure Approach for Designing Heat Exchanger Network in Heating Systems of Distillation Crude Oil Unit: Zawiya Refinery Plant Case Study. Journal of Applied Science, 109–127. https://jas.sabu.edu.ly/index.php/JS/article/view/20

8. Ali, A. M., Sultan, R. H., Omar, N. M. A., & Abduallah, A.-B. (2026). Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery: A Comparison of Pinch Analysis and a Simplified Superstructure Approach. Alqalam Almoner Journal of Humanities and Applied Sciences, 2(2), 154–177. https://doi.org/10.5281/bjwzfy38

9. Khorshidi, J., Zare, E., & Khademi, A. R. (2016). Analysis of Heat Exchanger Network of Distillation Unit of Shiraz Oil Refinery. International Journal of Energy and Power Engineering, 10(9), 1277–1284. https://doi.org/10.5281/zenodo.1339582

10. Eltnay, E., Alhanish, H., Alrameh, M., et al. (2026). Heat Exchanger Network Retrofit for Energy Savings in a Catalytic Reforming Naphtha Unit at Zawia Oil Refinery Using Pinch Technology. Journal of Technology Research, 4(1), 24–33. https://doi.org/10.26629/jtr.2026.03

11. NPTEL (n.d.). Tutorial-02: Problem Table Analysis. Process Integration course tutorial PDF, IIT Roorkee. https://archive.nptel.ac.in/content/storage2/courses/103107094/module4/lecture2/Problem%20Table%20Analysis.pdf

12. Zuckerman, M. (2015). Pinch Analysis. Cornell University Process Design, online teaching resource. https://design.cbe.cornell.edu/index.php?title=Pinch_analysis

13. Lozano Santamaria, F., & Macchietto, S. (2020). Stability of Optimal Closed-Loop Cleaning Scheduling and Control with Application to Heat Exchanger Networks under Fouling. Processes, 8(12), 1623. https://doi.org/10.3390/pr8121623

14. Lozano-Santamaria, F., & Macchietto, S. (2022). Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling. Heat Transfer Engineering, 43(15–16), 1349–1364. https://doi.org/10.1080/01457632.2021.1963537

15. Patil, P., Srinivasan, B., & Srinivasan, R. (2022). Monitoring fouling in heat exchangers under temperature control based on excess thermal and hydraulic loads. Chemical Engineering Research and Design, 181, 41–54. https://doi.org/10.1016/j.cherd.2022.02.032

16. Papoulias, S. A., & Grossmann, I. E. (1983). A structural optimization approach in process synthesis–-II: Heat recovery networks. Computers & Chemical Engineering, 7(6), 707–721. https://doi.org/10.1016/0098-1354(83)85023-6

17. Virtanen, P., Gommers, R., & Oliphant, T. E. (2020). SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python. Nature Methods, 17(3), 261–272. https://doi.org/10.1038/s41592-019-0686-2

18. Huangfu, Q., & Hall, J. A. J. (2018). Parallelizing the dual revised simplex method. Mathematical Programming Computation, 10(1), 119–142. https://doi.org/10.1007/s12532-017-0130-5

19. Maher, S., Miltenberger, M., Pedroso, J. P., et al. (2016). PySCIPOpt: Mathematical Programming in Python with the SCIP Optimization Suite. Mathematical Software – ICMS 2016, 301–307. https://doi.org/10.1007/978-3-319-42432-3_37

20. Hojny, C., Besancon, M., Bestuzheva, K., et al. (2025). The SCIP Optimization Suite 10.0. Optimization Online. https://doi.org/10.48550/arXiv.2511.18580

21. Apio, A. (2020). Estimação de parâmetros em tempo real através de filtro de Kalman com janela robusta suavizante e estimadores de estados não lineares. Universidade Federal do Rio Grande do Sul. https://lume.ufrgs.br/bitstream/10183/218188/1/001122209.pdf

22. Mei, X., Kiyomoto, H., Kato, S., & Kansha, Y. (2023). Data-Driven Soft Sensor for Crude Oil Fouling Monitoring in Heat Exchanger Networks. IEEE Sensors Journal, 23(21), 26336–26346. https://doi.org/10.1109/JSEN.2023.3317936

23. Ren, C., Han, J., Zhu, L., et al. (2026). Prior knowledge-driven multi-period fouling prediction with online adaptation triggered by cleaning events in industrial heat exchangers. Journal of the Taiwan Institute of Chemical Engineers, 180, 106481. https://doi.org/10.1016/j.jtice.2025.106481

24. Kansha, Y., Horikoshi, S., Kiyomoto, H., et al. (2022). Fouling Management in Crude Oil Heat Exchangers using Plant Data. Chemical Engineering Transactions, 94, 937–942. https://doi.org/10.3303/CET2294156

25. Rimac, N., & Ujević Andrijić, Ž. (2025). Monitoring of heat exchangers in preheat trains using neural networks. Petroleum Science and Technology, 43(19), 2609–2627. https://doi.org/10.1080/10916466.2024.2399738

26. Fukumoto, K., Zhang, W., Choi, C., et al. (2025). CFD simulation of crude oil fouling from laboratory- to industrial-scale heat exchangers using a weak coupling approach. Applied Thermal Engineering, 258(Part B), 124614. https://doi.org/10.1016/j.applthermaleng.2024.124614

27. Bayat, M., Aminian, J., Bazmi, M., et al. (2012). CFD modeling of fouling in crude oil pre-heaters. Energy Conversion and Management, 64, 344–350. https://doi.org/10.1016/j.enconman.2012.05.003

28. Andersson, E., Franck, P.-Å., Åsblad, A., & Berntsson, T. (2013). Pinch analysis at Preem LYR. Chalmers University of Technology. https://publications.lib.chalmers.se/records/fulltext/193621/193621.pdf

29. Åsblad, A., Andersson, E., Eriksson, K., et al. (2014). Pinch analysis at Preem LYR II: Modifications. Chalmers University of Technology. https://publications.lib.chalmers.se/records/fulltext/198580/198580.pdf

30. Svensson, E., Morandin, M., Harvey, S., & Papadokonstantakis, S. (2020). Studying the Role of System Aggregation in Energy Targeting: A Case Study of a Swedish Oil Refinery. Energies, 13(4), 958. https://doi.org/10.3390/en13040958

31. Murcia Mayo, C. (2015). Process Stream Data Analysis: Data Reconciliation and Gross Error Detection for Process Integration Studies. Chalmers University of Technology. https://upcommons.upc.edu/server/api/core/bitstreams/836b6916-707b-453f-8fed-86b033e67bb4/content

32. Patil, P., Srinivasan, B., & Srinivasan, R. (2022). A simple model-based methodology to characterize foulants in heat exchangers using excess thermal and hydraulic loads. Chemical Engineering Research and Design, 185, 326–343. https://doi.org/10.1016/j.cherd.2022.07.011

33. Ujević Andrijić, Ž., Bolf, N., Rimac, N., & Brzović, A. (2022). Fouling Detection in Industrial Heat Exchanger Using Number of Transfer Units Method, Neural Network, and Nonlinear Finite Impulse Response Models. Heat Transfer Engineering, 43(21), 1852–1866. https://doi.org/10.1080/01457632.2021.2016149

34. Abo-mousa, A. G., Kamel, D. A., Elazab, H. A., et al. (2023). Graphical analysis and revamping of crude distillation units under variable operational scenarios. Case Studies in Chemical and Environmental Engineering, 8, 100490. https://doi.org/10.1016/j.cscee.2023.100490

35. Hussein, M., Elzahid, N. M., Esmail, E., et al. (2021). Retrofitting design of heat exchanger networks using Aspen-HYSYS: A case study of crude oil refining process. Journal of Advanced Engineering Trends, 40(1), 15–20. https://jaet.journals.ekb.eg/article_82184_994ea42aa723f8416892f9cd4416c3ed.pdf

36. Alazmi, R. H., Gadalla, M., Wang, B., et al. (2024). Graphical revamping of a delayed coker unit: A case study from an Egyptian refinery. Thermal Science and Engineering Progress, 55, 102913. https://doi.org/10.1016/j.tsep.2024.102913

37. Gadalla, M. A., Abdelaziz, O. Y., Kamel, D. A., & Ashour, F. H. (2015). A rigorous simulation-based procedure for retrofitting an existing Egyptian refinery distillation unit. Energy, 83, 756–765. https://doi.org/10.1016/j.energy.2015.02.085

38. Natural Resources Canada, & CanmetENERGY (2012). Energy Recovery at a Delayed Coker Unit. Natural Resources Canada. https://natural-resources.canada.ca/sites/nrcan/files/canmetenergy/files/pubs/delayed-coker-unit.pdf

39. Trafczynski, M., Markowski, M., & Urbaniec, K. (2023). Energy saving and pollution reduction through optimal scheduling of cleaning actions in a heat exchanger network. Renewable and Sustainable Energy Reviews, 173, 113072. https://doi.org/10.1016/j.rser.2022.113072

40. Mohammed, A., & Bin Shams, M. (2025). Real-time framework to detect leaks in industrial heat exchanger networks. Process Safety Progress, 44(3), 394–405. https://doi.org/10.1002/prs.12690

41. Ulyev, L., Boldyryev, S., & Kuznetsov, M. (2023). Investigation of process stream systems for targeting energy-capital trade-offs of a heat recovery network. Energy, 263, 125954. https://doi.org/10.1016/j.energy.2022.125954

