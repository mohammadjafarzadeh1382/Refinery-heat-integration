# Refinery Preheat-Train Fouling — Cleaning Scheduling and Industrial Operations Review

**Prepared:** 2026-12-17  
**Scope:** Cleaning scheduling, dynamic operation, monitoring-to-maintenance decision pathways, uncertainty and real-refinery evidence.  
**Evidence rule:** A real-refinery case study is not automatically an openly available raw dataset. Model-generated case studies, measured historian records, reconciled values and inferred fouling indicators are classified separately.

## 1. Why this review was added

The initial literature matrix covers fouling detection and prediction. A separate review is needed because prediction accuracy alone does not establish that a cleaning decision is technically or economically justified. The operational decision layer must account for network interactions, furnace duty, cleaning outage/cost, hydraulic constraints, fouling uncertainty, crude changes and cleaning effectiveness.

## 2. Comparative evidence register

| ID | Reference | Data / case evidence | Method / decision | Main contribution | Evidence class and limitations |
|---|---|---|---|---|---|
| CS-01 | Ishiyama, Pugh, Melo & Seguer (2018), *Benefits of optimizing the cleaning schedule in crude preheat trains*. HTRI technical paper. | ENAP Refinerías, Concón, Chile: Topping 1 (~54,000 bbl/day) and Topping 2 (~36,000 bbl/day); temperature and flow monitoring over Jan 2014–Jan 2018. Sparse instrumentation; monitoring data reconciled to heat/mass balances. | Thermohydraulic HEN simulation, dynamic fouling model fitted to operating conditions, economic penalty and cleaning-schedule scenarios. | Demonstrates an operational path from sparse measurements → reconciliation → exchanger performance/fouling estimation → energy penalty → cleaning decisions. | Real refinery operating-data case, but reconciled/generated missing values must not be relabelled as direct measurements. The published paper is HTRI-copyrighted; do not redistribute the full text without permission. The scheduling method described is heuristic. |
| CS-02 | Trafczynski, Markowski & Urbaniec (2023), *Energy saving and pollution reduction through optimal scheduling of cleaning actions in a heat exchanger network*. Renewable and Sustainable Energy Reviews 173, 113072. DOI: https://doi.org/10.1016/j.rser.2022.113072 | Three years of historical operating records from a real CDU-connected refinery HEN with 26 shell-and-tube exchangers. Fouling thermal-resistance histories identified using measurement-aided monitoring. | Least-squares measurement-aided fouling monitoring; schedule optimization maximizes avoided HEN operating cost under cleaning-time constraints. | Particularly valuable bridge between multi-exchanger plant records, estimated fouling trajectories and economically optimized cleaning schedules. | Real industrial case and historical data are reported, but the article does not make the underlying raw historian dataset openly downloadable. Fouling resistance is inferred from monitoring, not a direct deposit measurement. Retrospective optimization is not prospective field deployment. |
| CS-03 | Dekebo, Oh & Lee (2023), *Cleaning Schedule Optimization of Heat Exchanger Network Using Moving Window Decision-Making Algorithm*. Applied Sciences 13(1), 604. DOI: https://doi.org/10.3390/app13010604 | A 10-unit HEN adopted from earlier literature; parameterized simulation case, not a new measured refinery historian dataset. Time horizons from 12 to 84 months, with comparisons extending to five years. | Moving-window decision-making embedded in a multi-period optimal-control framework; DAE model and gradient-based optimization. Objective includes furnace fuel penalty and cleaning cost. | Shows how sequential optimization reduces decision-variable burden; the optimal moving-window size is consequential and must be tuned rather than assumed. | Algorithmic/simulation benchmark. Do not count as an independent industrial dataset or plant validation. Reported case settings (fuel price, cleaning cost, furnace efficiency, target temperature) are assumptions inherited/adapted from prior work. |
| CS-04 | Al Ismaili, Lee, Wilson & Vassiliadis (2018), *Heat exchanger network cleaning scheduling: From optimal control to mixed-integer decision making*. Computers & Chemical Engineering. DOI: https://doi.org/10.1016/j.compchemeng.2017.12.004 | Refinery crude-preheat HEN modeling; optimization framework rather than an openly released historian dataset. | Bang-bang optimal-control formulation; relaxed MINLP / mixed-integer optimal-control treatment and feasible-path solution strategy. | Foundational route from multi-period binary cleaning decisions to continuous-time optimal-control structure. | Methodological/optimization evidence, not independent measured-data validation. Nonconvexity and convergence remain relevant implementation concerns. |
| CS-05 | Al Ismaili, Lee, Wilson & Vassiliadis (2019), *Optimisation of heat exchanger network cleaning schedules: Incorporating uncertainty in fouling and cleaning model parameters*. Computers & Chemical Engineering 121, 409–421. DOI: https://doi.org/10.1016/j.compchemeng.2018.11.009 | 10-unit and 25-unit refinery-PHT representative HEN case studies. | Multi-scenario feasible-path MIOCP; shared cleaning decisions across parameter scenarios. | Shows deterministic schedules can have materially different financial performance from schedules that account for uncertain fouling/cleaning parameters. | Model-based case studies, not new plant historian releases. Strong justification for uncertainty/scenario analysis before a schedule is recommended. |
| CS-06 | Diaby, Miklavcic & Addai-Mensah (2016), *Optimization of scheduled cleaning of fouled heat exchanger network under ageing using genetic algorithm*. Chemical Engineering Research and Design. DOI: https://doi.org/10.1016/j.cherd.2016.07.013 | 14-unit crude-oil refinery HEN case study; fouling and deposit-ageing scenarios. | Specialized genetic algorithm; cleaning decisions include which unit, when and how to clean. | Explicitly includes deposit ageing and compares slow/fast ageing effects on thermal and economic behavior. | Optimization case study; not evidence of a newly acquired raw plant time series. Ageing assumptions and cleaning efficacy should be independently calibrated for any real application. |
| CS-07 | Lozano-Santamaria & Macchietto (2018), *Integration of Optimal Cleaning Scheduling and Flow Split Control for Crude Oil Fouling Mitigation in the Operation of Refinery Heat Exchanger Networks*. Computer Aided Chemical Engineering 44, 1087–1092. DOI: https://doi.org/10.1016/B978-0-444-64241-7.50176-2 | Crude-oil preheat-train case study using a dynamic HEN model. | Simultaneous optimization of flow distribution in parallel branches and cleaning schedule; MINLP reformulated as MPCC. | Demonstrates that flow-split control and cleaning are coupled decisions; reported 25% operational-cost saving in its case study. | Model-based case result. The 25% is case-specific, not a general expected saving and not independently measured field performance. |
| CS-08 | Lozano-Santamaria & Macchietto (2019), *Integration of optimal cleaning scheduling and control of heat exchanger networks under fouling: MPCC solution*. Computers & Chemical Engineering. DOI: https://doi.org/10.1016/j.compchemeng.2019.04.012 | Refinery HEN process model and optimization case studies. | Integrates continuous flow-control actions and discrete cleaning scheduling in a continuous-time formulation; MPCC solution. | Supports integrated rather than sequential decision-making for cleaning and operation. | Model-based optimization evidence; distinguish simulation/optimization case results from plant implementation. |
| CS-09 | Lozano-Santamaria & Macchietto (2020), *Online Optimal Cleaning Scheduling and Control of Heat Exchanger Networks under Fouling with Large Disturbances*. Computer Aided Chemical Engineering 48, 1201–1206. DOI: https://doi.org/10.1016/B978-0-12-823377-1.50201-9 | Dynamic refining HEN model tested under large process disturbances, including ±50% inlet temperature and flow changes and crude changes. | Online NMPC/MHE framework integrating flow control and cleaning scheduling. | Highlights that model mismatch and process disturbances can make static schedules suboptimal or infeasible; online state estimation and adaptation matter. | Model-based disturbance testing, not proof of deployed autonomous cleaning at a refinery. |
| CS-10 | Wilson et al. (2001), *Mitigation of Fouling in Refinery Heat Exchanger Networks by Optimal Management of Cleaning*. Energy & Fuels 15(5), 1038–1056. DOI: https://doi.org/10.1021/ef010052p | Large continuously operating HEN / refinery crude preheat-train formulation. | Discretized operating horizon, cleaning decisions by period, MINLP and multiple-start solution strategy. | Early foundational formulation of refinery cleaning schedule optimization. | Optimization methodology; historic cost and performance assumptions should not be transferred without updating. |

## 3. Cross-study findings

### 3.1 Evidence streams must remain distinct

At least four different evidence types appear in this literature:

1. **Direct plant historian measurements:** measured temperatures, flows, pressures and operating timestamps.
2. **Reconciled or inferred plant quantities:** missing tags reconstructed through heat/mass balances, inferred fouling resistance, estimated clean-state performance and derived energy penalties.
3. **Physics-based or optimization simulations:** model-generated trajectories and counterfactual cleaning schedules.
4. **Laboratory/controlled experiments:** useful for mechanism and parameter studies, but not a substitute for refinery operating evidence.

A study may combine several classes. Every variable in a future dataset should carry provenance at the field/row level where possible; a single dataset-level label is insufficient.

### 3.2 The operational decision is multi-objective and constrained

The reviewed work consistently indicates that a useful cleaning decision cannot be based on a fouling-resistance threshold alone. The decision layer may need to account for:

- furnace fuel and energy cost;
- crude throughput and production loss;
- exchanger thermal duty and network heat recovery;
- pressure drop / hydraulic restriction and pumping constraints;
- cleaning cost, duration, method and outage;
- cleaning effectiveness and residual fouling;
- deposit ageing and the possibility that ageing changes thermal conductivity;
- crude blend/property changes and operating disturbances;
- uncertainty in fouling kinetics, measurement quality and model parameters;
- operational restrictions on how many exchangers can be isolated simultaneously.

### 3.3 Optimization methods are not themselves a novelty claim

MINLP, MILP, GA, moving-window OCP, MPCC and NMPC/MHE approaches are already established in the refinery-PHT literature. A new study should not claim novelty merely by applying one of these optimizers to a refinery cleaning problem.

A defensible contribution would need to demonstrate a specific unresolved gap, such as a reproducible uncertainty-aware bridge between noisy/sparse historian data, fouling-state estimation, hydraulic and thermal constraints, cleaning-event effectiveness, and prospective economic decision evaluation.

### 3.4 Monitoring and cleaning labels are separate targets

A predicted fouling trajectory is not the same target as a cleaning recommendation. A cleaning recommendation additionally requires a cost model, constraints, a decision horizon and a counterfactual comparison. Historical cleaning dates also do not prove that the historical action was optimal.

## 4. Implications for data collection and validation

The following fields should be prioritized when assessing industrial data access:

| Data group | Minimum useful fields | Why required |
|---|---|---|
| Time and operating state | timestamp with timezone, unit operating state, startup/shutdown, throughput | Distinguishes fouling trends from transient operation and missing-data artifacts. |
| Exchanger process measurements | hot/cold inlet and outlet temperatures, both-side flow, inlet/outlet pressure or differential pressure | Supports thermal and hydraulic monitoring. |
| Equipment metadata | exchanger/shell/tag identity, area, geometry, pass arrangement, material, fouling-side assignment | Enables equipment-level calculations and cross-asset comparisons. |
| Fluid/crude context | crude blend ID, density, viscosity, sulfur/asphaltenes/salts/water where available, temperature-dependent properties | Fouling kinetics and heat-transfer properties depend on feed composition and conditions. |
| Maintenance and cleaning | exact start/end, method, scope, shell identity, chemical/mechanical method, inspection result, post-cleaning performance | Enables event-aware evaluation and cleaning-effectiveness estimation. |
| Utilities and economics | furnace duty/fuel flow, fuel composition or heating value, energy prices, throughput margin, cleaning cost/duration | Converts a fouling estimate into a defensible decision objective. |
| Data quality | raw tag, units, calibration history, quality flag, missingness, sensor replacement, source hash | Prevents sensor faults and reconciled estimates being mistaken for true fouling. |

### Required validation protocol

1. Preserve raw historian exports unchanged and checksum each source file.
2. Establish tag dictionaries, units, timestamp conventions and sensor quality before calculating fouling indicators.
3. Perform heat/mass-balance reconciliation and gross-error detection; retain both raw and reconciled values with provenance.
4. Validate thermal indicators against independent evidence where available (inspection, deposit measurements, cleaning reports or post-cleaning performance).
5. Evaluate hydraulic indicators separately from thermal resistance; do not collapse pressure-drop restriction and thermal fouling into one unqualified label.
6. Use chronological, rolling-origin evaluation. Do not randomly shuffle adjacent time-series records across train/test sets.
7. Hold out complete exchanger assets, operating cycles or crude campaigns where sample coverage permits.
8. Compare a no-cleaning baseline, historical schedule, fixed-threshold rule and optimized schedule using the same operating and cost assumptions.
9. Report sensitivity/uncertainty for fouling kinetics, energy prices, cleaning duration, cleaning effectiveness and model mismatch.
10. Label retrospective counterfactual optimization separately from prospective or field-tested recommendations.

## 5. Priority follow-up sources

- Ishiyama et al. (2018), HTRI paper: https://s3.amazonaws.com/htri.net-production/ckeditor/attachment_files/data/000/001/921/original/2018Ishiyamaetal_Benefits.pdf
- Trafczynski et al. (2023), DOI: https://doi.org/10.1016/j.rser.2022.113072
- Dekebo et al. (2023), full open article: https://www.mdpi.com/2076-3417/13/1/604
- Al Ismaili et al. (2018), DOI: https://doi.org/10.1016/j.compchemeng.2017.12.004
- Al Ismaili et al. (2019), DOI: https://doi.org/10.1016/j.compchemeng.2018.11.009
- Diaby et al. (2016), DOI: https://doi.org/10.1016/j.cherd.2016.07.013
- Lozano-Santamaria & Macchietto (2018), DOI: https://doi.org/10.1016/B978-0-444-64241-7.50176-2
- Lozano-Santamaria & Macchietto (2019), DOI: https://doi.org/10.1016/j.compchemeng.2019.04.012
- Wilson et al. (2001), DOI: https://doi.org/10.1021/ef010052p

## 6. Current conclusion and next work package

The literature contains mature methods for cleaning-schedule optimization and several real-refinery case studies. The key unresolved practical issue is not simply selecting an optimizer; it is establishing reliable, traceable, uncertainty-aware fouling and cleaning-effectiveness states from plant data and proving that decisions outperform operational baselines.

**Next work package:** conduct a source-level audit of the 26-exchanger, three-year refinery case (CS-02) and the four-year ENAP Topping 1/2 case (CS-01). Determine the exact public data availability, tag/variable inventory, reported cleaning-event chronology, whether fouling resistance is directly measured or inferred, and what can be independently reproduced. Do not claim either raw dataset has been acquired unless the underlying files are actually obtained and permission is established.
