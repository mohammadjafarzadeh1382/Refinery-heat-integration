# Manuscript Methods Draft — Evidence-Aware Refinery Heat Integration

**Version:** 0.1 (working manuscript text)  
**Prepared:** 2026-12-18  
**Status:** Internal draft; requires author verification and independent technical review  
**Repository branch:** `feature/pta-engine-v0.1`  
**Scope note:** This draft describes the analyses currently supported by archived evidence and the reproducible PTA implementation. It does not claim raw historian access, experimental validation, or temporal fouling-model validation.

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

Each result records the case identifier, source reference, input path and hash, evidence class, ΔTmin basis, stream count, interval cascade, utility targets, pinch information and energy-identity residual. The output is checked against a JSON Schema. Regression tests cover analytical and edge cases. Two separately transcribed educational examples (NPTEL Tutorial-02 Problem 1 and the Cornell/Towler–Sinnott example) provide teaching-target regression checks. Separately, two HEN stream-table cases from Xu et al. (2022) provide literature-based numerical implementation benchmarks: the modified Tjoe–Linnhoff Case Study 1 (Table 2; ΔTmin = 19 °C) and the simplified crude-oil preheat-train Case Study 2 (Table 4; ΔTmin = 10 °C). These reproduce published utility targets from rounded stream inputs; they are not raw refinery Historian datasets, newly acquired plant data, or independent industrial validation.

The verification checkpoint reports 14 passing tests, successful bytecode compilation, successful schema validation for all seven case runs, and a maximum absolute energy-identity residual of approximately (3.64\\times10^{-12}) kW. Historical GitHub-hosted Actions runs on the implementation revision used at that time passed: push run [50187189655](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50187189655) and pull-request run [50187197131](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50187197131). The push run completed regeneration, schema validation, output-commit and artifact-upload steps; the pull-request run independently completed tests, reproduction and schema validation. The committed seven-run interval-level JSON is retained with the summary CSV and provenance manifest. These checks establish computational reproducibility of the declared inputs, not independent industrial validation.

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

## 3. References to be formatted in the final manuscript

- Khorshidi, J., Zare, E., & Khademi, A. R. (2016). *Analysis of Heat Exchanger Network of Distillation Unit of Shiraz Oil Refinery*. International Journal of Energy and Power Engineering, 10(9). Source table: Table I, printed p. 1270. Archived source: https://zenodo.org/records/1128147/files/10006068.pdf
- Eltnay, E., Alhanish, H., Alrameh, M., Alazrag, T., & Almode, M. (2026). *Heat Exchanger Network Retrofit for Energy Savings in a Catalytic Reforming Naphtha Unit at Zawia Oil Refinery Using Pinch Technology*. Journal of Technology Research, 4(1), 24–33. https://doi.org/10.26629/jtr.2026.03
- Rahouma, A. A., Krir, N. A. M., & Abduallah, A. (2022). *Optimizing Design of Heat Exchanger Network Grassroots for Crude Oil Distillation Unit at Zawia Oil Refining Plant*. International Science and Technology Journal, 31. Table 1, printed p. 7; utility targets, printed p. 10. https://www.stcrs.com.ly/istj/docs/volumes/Heat%20Exchanger%20Network.pdf.
- Rashed, A., Sakal, S., Ali, A., & Abduallah, A. (2024). *Simplified Superstructure Approach for Designing Heat Exchanger Network in Heating Systems of Distillation Crude Oil Unit: Zawiya Refinery Plant Case Study*. Journal of Applied Science, 13, 109–127. https://jas.sabu.edu.ly/index.php/JS/article/view/20.
- Ali, A. M., Sultan, R. H., Omar, N. M. A., & Abduallah, A.-B. (2026). *Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery: A Comparison of Pinch Analysis and a Simplified Superstructure Approach*. Alqalam Almoner Journal of Humanities and Applied Sciences, 2(2), 154–177. https://doi.org/10.5281/bjwzfy38.
- NPTEL. *Tutorial-02: Problem Table Analysis*, Problem 1. https://archive.nptel.ac.in/content/storage2/courses/103107094/module4/lecture2/Problem%20Table%20Analysis.pdf
- Cornell University Process Design. *Pinch analysis* (example attributed to Towler and Sinnott). https://design.cbe.cornell.edu/index.php?title=Pinch_analysis
- Lozano Santamaria & Macchietto (2020). *Processes*, 8(12), 1623. https://doi.org/10.3390/pr8121623
- Lozano-Santamaria & Macchietto (2022). *Heat Transfer Engineering*, 43(15–16), 1349–1364. https://doi.org/10.1080/01457632.2021.1963537
- Ujević Andrijić & Rimac (2025). *Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting*. *Sensors*, 25(16), 4936. https://doi.org/10.3390/s25164936

- Apio, A., Martinelli, G. B., Trierweiler, L. F., Farenzena, M., & Trierweiler, J. O. (2023). *Fouling monitoring of a heat exchanger network of an actual crude oil distillation unit by constrained extended Kalman filter with smoothing*. Chemical Engineering Communications, 210(12), 2229–2248. https://doi.org/10.1080/00986445.2023.2202316
- Apio, A. (2020). *Estimação de parâmetros em tempo real através de filtro de Kalman com janela robusta suavizante e estimadores de estados não lineares* [Doctoral dissertation, Universidade Federal do Rio Grande do Sul], Chapter 4, pp. 53–74. https://lume.ufrgs.br/bitstream/10183/218188/1/001122209.pdf
- Dologlu, P., Tabak, A., Vedin, A. E., & Kayar, G. (2023). *Data-driven fouling modeling in crude oil heat exchanger*. Computer Aided Chemical Engineering, 52, 685–690. https://doi.org/10.1016/B978-0-443-15274-0.50109-8
- Patil, P., Srinivasan, B., & Srinivasan, R. (2022). *Monitoring fouling in heat exchangers under temperature control based on excess thermal and hydraulic loads*. Chemical Engineering Research and Design, 181, 41–54. https://doi.org/10.1016/j.cherd.2022.02.032
- Patil, P., Srinivasan, B., & Srinivasan, R. (2023). *Performance monitoring of heat exchanger networks using excess thermal and hydraulic loads*. Chemical Engineering Research and Design, 200, 225–243. https://doi.org/10.1016/j.cherd.2023.10.031
- Lozano Santamaria, F., & Macchietto, S. (2020). *Stability of Optimal Closed-Loop Cleaning Scheduling and Control with Application to Heat Exchanger Networks under Fouling*. Processes, 8(12), 1623. https://doi.org/10.3390/pr8121623
- Lozano-Santamaria, F., & Macchietto, S. (2022). *Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling*. Heat Transfer Engineering, 43(15–16), 1349–1364. https://doi.org/10.1080/01457632.2021.1963537
- Ren, C., Han, J., Sun, L., & Yang, C. (2025). *A deposition–removal-informed hybrid temporal model for online fouling estimation of industrial heat exchangers under parameter variability and nonstationarity*. Energy, 337, 138367. https://doi.org/10.1016/j.energy.2025.138367
- Virtanen, P., et al. (2020). *SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python*. Nature Methods, 17(3), 261–272. https://doi.org/10.1038/s41592-019-0686-2
- Huangfu, Q., & Hall, J. A. J. (2018). *Parallelizing the dual revised simplex method*. Mathematical Programming Computation, 10(1), 119–142. https://doi.org/10.1007/s12532-017-0130-5
- Maher, S., et al. (2016). *PySCIPOpt: Mathematical Programming in Python with the SCIP Optimization Suite*. Mathematical Software—ICMS 2016, 301–307. https://doi.org/10.1007/978-3-319-42432-3_37
- Hojny, C., et al. (2025). *The SCIP Optimization Suite 10.0*. https://doi.org/10.48550/arXiv.2511.18580

**Editorial note:** This remains a methods draft, not a submission-ready manuscript section. The seven-run batch, provenance manifest, figure-data tables and five SVG figure drafts are committed and computationally checked. Remaining pre-submission work includes final journal-style formatting and source-page citation checks, independent source-transcription/equation review, journal-specific figure preparation, and final case-eligibility and novelty review. The current 20-record BibTeX library and claim-to-source map have been cross-checked against the CSV register.
