# REF-X fouling-model input sufficiency audit — 2026-12-17

**Case:** refinery preheat-train hot end (REF-X), five physical exchangers represented by nine model sections  
**Sources:** Lozano Santamaria et al. (2020), *Processes* 8(12), 1623; Lozano-Santamaria & Macchietto (2022), *Heat Transfer Engineering* 43(15–16), 1349–1364.  
**DOI:** https://doi.org/10.3390/pr8121623 ; https://doi.org/10.1080/01457632.2021.1963537  
**Status:** PARTIAL INPUT COVERAGE — NOT READY FOR 1,240-DAY REPRODUCTION OR INDEPENDENT VALIDATION.

## 1. Decision summary

The public papers contain substantially more than a generic description of a refinery fouling case. They publish:
- a refinery preheat-train topology with five physical exchangers, four double-shell units, and nine modeled sections;
- detailed shell-and-tube geometry for the nine sections;
- exchanger-specific deposition/removal parameters, activation energy, ageing terms, cleaning durations and cleaning costs;
- five stream inlet conditions (flow rates and temperatures);
- temperature-dependent correlations for density, thermal conductivity, heat capacity and viscosity;
- an Ebert–Panchal fouling-rate formulation and a description of two dynamic exchanger models.

The papers also state that the plant operating series contains 1,240 daily-average points across five flow and seventeen temperature channels. However, the row-level series is not supplied as a public downloadable file. Exact timestamps, original tag names, quality codes, raw/filtered/imputed values and maintenance-event logs are therefore unavailable to this repository.

**Final ruling:**
- Source/equation and parameter audit: **READY**.
- A carefully bounded nominal or analyst-defined scenario calculation: **POTENTIALLY FEASIBLE, SUBJECT TO A MODEL-EQUATION AND INITIAL-STATE CHECK**.
- Exact reproduction of the published 1,240-day refinery trajectory: **NOT FEASIBLE FROM CURRENT PUBLICLY ARCHIVED DATA**.
- Re-estimation of model parameters from refinery observations: **NOT FEASIBLE**.
- Independent temporal or plant-level validation: **NOT FEASIBLE**.
- Repetition of the original closed-loop cleaning/control optimization as the paper's main novelty: **NOT RECOMMENDED**; closely related published work already does this.

## 2. Source-specific evidence inventory

| Required element | Publicly described / published evidence | Project archive status | Assessment |
|---|---|---|---|
| Physical exchanger count and HEN topology | Figure 6: five physical exchangers, four double shells; nine modeled shells/sections and a parallel-branch arrangement | Network description and source links are present; topology still needs a controlled machine-readable crosswalk | Available for source reconstruction |
| Exchanger geometry | Table 3 in the 2022 article; Table A2 in the 2020 *Processes* paper | Nine-section geometry transcription is stored in `datasets/refinery-preheat-train-2020/processed/heat-exchanger-parameters.csv` | Available, subject to field/unit QA |
| Fouling parameters | Deposition constant, removal constant, activation energy, ageing terms | Converted parameter values are archived in the same CSV | Available as source-reported/model parameters, not independently re-estimated |
| Cleaning specification | Cleaning durations and costs by section | Archived in the same CSV | Available as published economic/model assumptions, not actual maintenance records |
| Economic assumptions | Fuel cost, production cost, carbon price, emission factor, furnace efficiency (2020 Appendix Table A3) | `processed/economic-parameters.csv` | Available as source-reported assumptions; check price year and currency basis before comparing |
| Stream inlet flow and temperature | Table 4 in the 2022 article: five fluid streams (Crude, SS4, BPA, RS, SS5) | Table values are available in publisher-rendered HTML/PDF, but have not been transcribed into the repository because of the source's CC BY-NC-ND terms and the need for a permissions-compatible reproduction route | Publicly readable; not yet project-normalized |
| Fluid-property models | Table 4 gives linear correlations for density, thermal conductivity and heat capacity, and an exponential correlation for viscosity | Published in article; not yet independently implemented or unit-tested in the repository | Potentially sufficient for nominal model calculations after formula/unit implementation |
| Enthalpy | The article's dynamic network model uses inlet enthalpy; temperature-dependent Cp correlations are published | Enthalpy may be calculated by integrating the published Cp(T) relation with an explicit reference convention | Derived input, not a directly published enthalpy time series |
| Daily operating variability | 1,240 daily-average values, 5 flow channels and 17 temperature channels, 3.5-year period | Summary metadata only; no row-level series | Not available for calibration/replay |
| Tag and sensor metadata | Original tag names, units, side/location crosswalk and quality codes needed for reproducible data intake | Not published in a usable row-level form in the reviewed sources | Missing |
| Cleaning event history | Published optimal schedule/cleaning decisions are shown for a simulated one-year optimization | Not actual historian maintenance logs; not independent evidence of executed refinery cleanings | Model decision output only |
| Initial dynamic states | The simulation requires initial fouling/deposit states and consistent initial network conditions | Must be separately verified from the complete source equations/initialization description; do not assume zero fouling | Open model-input gate |
| Pressure/pressure-drop data | Source says direct pressure measurements were not available in the refinery case; some pressure-drop profiles are predicted/soft-sensed by the model | No measured pressure-drop series in repository | Do not call modeled pressure drop measured |

## 3. Model structure and implications

The 2022 paper describes two shell-and-tube models:
- Model A: a high-fidelity 2D distributed dynamic model;
- Model B: a reduced 1D dynamic model.

The Ebert–Panchal form is presented as:

`dR_f/dt = alpha Re^{-0.66} Pr^{-0.33} exp[-E_f/(R T_f)] - gamma tau`

where the deposition contribution depends on Reynolds number, Prandtl number and film temperature, and the removal contribution depends on shear stress. The paper explicitly states that fouling parameters should be estimated from plant or experimental data and that predictive validity depends on the dataset used for parameter estimation.

A valid implementation therefore requires more than the published `alpha`, `gamma` and activation energy. It must also calculate or define, with consistent units and side-specific mapping:
- Reynolds number;
- Prandtl number;
- film temperature;
- tube/shell velocity and shear stress;
- physical properties at the correct temperature;
- thermal resistance/deposit thickness and hydraulic consequences;
- network flow split and boundary conditions;
- initial fouling/deposit state and cleaning state.

The source's Table 4 property correlations materially improve nominal model input availability. They do not reconstruct the 1,240 daily operating trajectory or provide measurement-based parameter fitting.

## 4. Critical distinction between three possible studies

### A. Reproduce the published 1,240-day study
**Not accepted with current data.**

The missing daily time series prevents exact replay, fitting on the original estimation horizon, testing on its prediction horizon, or an independent reproduction of the reported daily trajectory. Digitizing Figure 15 would not recover the original 1,240 × 22 panel or its quality/imputation history.

### B. Build a nominal-conditions or parameterized scenario model
**Potentially feasible, but not yet passed.**

The combination of HEN topology, geometry, Table 4 conditions/property correlations, fouling coefficients and exchanger equations may be enough to build a single operating-point or explicitly scenario-based simulation. Before acceptance, the project must:
1. complete a source-by-source equation and variable dictionary;
2. resolve the exact mapping of five fluids to tube/shell sides and network nodes;
3. verify unit conventions for every geometry and fouling parameter;
4. reproduce the published no-fouling/clean reference state or another source-defined reference;
5. establish initial fouling resistance and deposit assumptions from the paper, or clearly label any analyst-defined initial state;
6. close exchanger and network mass/energy balances;
7. run independent dimensional and limiting-case checks.

Any constant flow split, initial fouling state, unreported property or operating boundary chosen by the project must be labelled an analyst-defined scenario, not an observed plant condition. Such a model may support conditional sensitivity analysis; it is not an industrial prediction or validation.

### C. Refit and validate the model against plant observations
**Not feasible without authorized raw data.**

This requires the actual daily observations, timestamps, tag crosswalk, operating modes, data-quality flags, cleaning/shutdown events and permitted use. Model fitting and independent prediction must use temporally distinct observations. No data should be generated from published summary statistics to fill the gap.

## 5. Units and provenance issues to check before implementation

1. **Deposition/removal units:** the 2022 table expresses parameters on a per-day basis while the archived 2020 CSV uses converted SI-like per-second/per-joule forms. Validate every conversion against the original source units. For day-to-second conversion, use 86,400 s/day only where the dimensional expression warrants it.
2. **Surface roughness:** the article's table labels the roughness unit as metres while the printed magnitude is 0.046. This is physically suspicious for a surface-roughness measure and may reflect a source-unit or transcription issue. Preserve the printed number and flag the unit; do not silently relabel it as millimetres without source confirmation.
3. **Geometry semantics:** distinguish physical exchanger shells, model sections, tube passes, shell passes, baffle count and stream branches. Do not equate nine model sections with nine independent physical exchangers.
4. **Property correlations:** implement the exact source functions and units, including the exponential viscosity expression; do not infer missing pressure or composition from the fluid labels.
5. **Enthalpy:** if derived by integration of Cp(T), declare the reference temperature and enthalpy datum. Do not treat this as source-reported measured enthalpy.
6. **Fouling coefficients:** preserve exchanger-specific values. Do not average them across equipment without a tested rationale.
7. **Cleaning variables:** published cleaning costs/durations and optimized schedules are model assumptions/decision outputs, not proof of actual executed refinery maintenance events.
8. **Pressure:** the source does not provide direct measured plant pressure/pressure-drop series. Predicted or soft-sensed pressure must remain labelled as modelled.

## 6. Proposed limited research role

The REF-X case may be retained as a **separate fouling-methodology case** to assess:
- implementation and dimensional consistency of the published fouling-rate formulation;
- how published exchanger-specific parameter differences change nominal fouling-rate estimates;
- sensitivity of model outputs to documented parameter variation;
- whether a bounded scenario changes an energy/utility conclusion under a source-defined boundary.

It must not be merged into the steady-state refinery stream cases as if they were the same HEN dataset. It should not be used to claim new cleaning-schedule optimization or dynamic model validation without a clear contribution beyond the published REF-X studies.

## 7. Gates and next actions

| Gate | Action | Acceptance criterion | Current status |
|---|---|---|---|
| RX-01 | Complete equation/variable inventory from Model B and supporting Model A references | Every state, parameter, input, unit and boundary identified | OPEN |
| RX-02 | Build topology and fluid-side crosswalk | Every section, stream, node and side mapped without ambiguity | OPEN |
| RX-03 | Reconcile parameter-unit conversions | Archived 2020 values map to 2022 values within printed rounding; suspicious units flagged | IN PROGRESS |
| RX-04 | Establish initial states and reference scenario | Source-supported initial state or explicitly labelled scenario; mass/energy closure | OPEN |
| RX-05 | Implement and test property correlations | Exact functions, units, valid temperature ranges and unit tests documented | NOT STARTED |
| RX-06 | Reproduce one source-defined nominal result | Independent script reproduces a published output within stated rounding/tolerance | NOT STARTED |
| RX-07 | Obtain authorized raw time series (optional external dependency) | 1,240 rows × 22 original channels, tags/timestamps/quality/event metadata and data-use terms | BLOCKED / NOT PUBLIC |
| RX-08 | Independent temporal validation | Frozen time split, no leakage, untouched test period and raw source traceability | BLOCKED UNTIL RX-07 |

## 8. Scientific disposition

The evidence supports a defensible, bounded model-input and sensitivity investigation. It does **not** presently support exact dynamic reproduction of the REF-X 1,240-day data, parameter refitting against plant observations, or independent validation.

The project should first complete RX-01 through RX-06. If those gates fail, REF-X remains a literature-based fouling case used only for methodological discussion and source-supported parameter sensitivity. The core multi-case heat-integration study may proceed independently.

## 9. Primary source anchors

- Lozano-Santamaria, F. & Macchietto, S. (2022), *Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling*, Heat Transfer Engineering, 43(15–16), 1349–1364. https://doi.org/10.1080/01457632.2021.1963537
- Lozano Santamaria, F. et al. (2020), *Stability of Optimal Closed-Loop Cleaning Scheduling and Control with Application to Heat Exchanger Networks under Fouling*, Processes 8(12), 1623. https://doi.org/10.3390/pr8121623
- Primary source evidence and limits already archived in `datasets/refinery-preheat-train-dynamic-model-2022/1240-DAY-PRIMARY-SOURCE-EVIDENCE.md`.
