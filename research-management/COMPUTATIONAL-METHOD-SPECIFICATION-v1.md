# Computational method specification — provisional v1

**Date:** 2026-12-17  
**Parent design:** `RESEARCH-DESIGN-CHARTER-v1.md`  
**Status:** DESIGN SPECIFICATION — no new model results are claimed.

## 1. Computational architecture

The calculation pipeline is separated into six layers:

1. **Immutable source layer:** original publications, permitted archived binaries and unchanged source values.
2. **Evidence layer:** source/page/table, licence, publication lineage, evidence class, derivation dependency and confidence/limitation flags.
3. **Normalized case layer:** canonical units, stream roles, case boundary and explicit missing values.
4. **Physics layer:** heat-capacity-flow checks, Pinch targeting and (only after its gate) a fouling-rate model.
5. **Scenario layer:** source alternatives, justified input intervals and analyst-defined stress cases.
6. **Decision/reporting layer:** utility targets, pinch location, sensitivity, robustness and claim-to-evidence tables.

Each result must retain its parent case, source rows, equations, parameters, units, software version and scenario ID.

## 2. Units and canonical data contract

### 2.1 Stream record

Required fields for a constant-`CP` sensible-heat stream:
- `case_id`, `site_id`, `process_unit`, `source_stream_id`;
- `stream_role` (hot/cold);
- `T_supply_C`, `T_target_C`;
- `CP_kW_per_K`;
- optional `Q_source_kW`, with original source unit and original sign retained;
- `CP_provenance`, `Q_provenance`, `temperature_provenance`;
- `Q_CP_independence` (independent / source-calculated / derived / unknown);
- `phase_or_service`, `boundary_id`, `source_ref`, `page_table`, `licence`;
- `qa_status`, `exclusion_reason`, `lineage_group`.

Do not fill optional fields when the source has no value. Null is not zero.

### 2.2 Unit conventions
- Temperature: °C in stream tables; absolute K for Arrhenius and temperature-dependent property correlations.
- Temperature differences: K (numerically identical to °C intervals).
- Heat duty: kW.
- Heat-capacity flow: kW/K.
- Mass flow: kg/s.
- Pressure: Pa or bar only after explicit conversion and unit preservation.
- Fouling resistance: m² K/W.
- Thermal conductivity: W/(m K).
- Dynamic model time: days if reproducing the source equation as written; if converting to seconds, convert every time-based fouling coefficient consistently.

Store both the original source unit/value and the normalized value; conversion must be executable and reversible within stated rounding.

## 3. Source-quality and dependency calculations

For applicable sensible-heat rows:

`Q_calc = CP × |T_supply − T_target|`

`epsilon_Q = 100 × |Q_calc − Q_source| / |Q_source|`

This is an arithmetic consistency metric, not measurement uncertainty.

Classification:
- **Independent source consistency check:** Q, CP and both endpoints are separately source-reported and the source does not define one from the others.
- **Source-calculated check:** source explicitly calculated Q or enthalpy from CP and endpoints.
- **Derived check:** this project calculated one of the checked fields.
- **Not checkable:** phase change, incompatible boundary, missing CP, missing endpoint, or ambiguous units.

Use the currently documented 0.1% and 1% boundaries only as transcription/review flags. They are not confidence limits, metrological tolerances or physical measurement error bands.

### 3.1 Evidence-weighted eligibility

No single numeric quality score is assigned at v1. Instead, use a transparent gate for each application:

- **Pinch-ready:** valid stream role, supply/target temperatures, usable CP or enthalpy segmentation, consistent unit basis and a defined stream boundary.
- **Fouling-ready:** identifiable exchanger, side-specific operating and physical-property inputs, geometry, fouling model/parameters and initial state.
- **Temporal-validation-ready:** raw timestamped observations, tag crosswalk, quality flags, operating/maintenance events, data-use rights and a predeclared untouched test horizon.

A case may pass one gate and fail another.

## 4. Pinch targeting specification

### 4.1 Admissible input

The base Problem Table Algorithm (PTA) uses only constant-`CP` sensible-heat streams with compatible process boundaries. Phase changes, variable heat capacity, mixed duty definitions and uncertain split/merge representations are excluded or segmented only where the source provides adequate enthalpy data.

For each eligible case, calculate the source-reported `ΔTmin` first. Then run a common comparison grid only where the case data support it:
`ΔTmin = 10, 15, 20, 25, 30 °C`.

If a paper's optimum is outside this grid or uses different conventions, preserve the original result separately.

### 4.2 Temperature shifting

For a trial minimum approach temperature:

`T_hot,shifted = T_hot,actual − ΔTmin/2`

`T_cold,shifted = T_cold,actual + ΔTmin/2`

Construct the sorted unique interval boundaries from all shifted supply/target temperatures. In each interval (k), calculate:

`ΔH_k = (Σ CP_hot,k − Σ CP_cold,k) × ΔT_k`

Use a heat cascade with a non-negative residual after adding minimum hot utility. The minimum hot utility is the magnitude of the minimum negative unadjusted cascade; the minimum cold utility is the final cascade residual after the hot-utility correction. Recover pinch temperatures from the zero-cascade interval boundary and shift them back to actual hot/cold temperatures.

Every implementation must document endpoint inclusion, equal-temperature handling, zero-length intervals, hot/cold sign conventions and numerical tolerance.

### 4.3 Reported outputs

For each case and ΔTmin:
- total hot and cold process duty;
- minimum hot utility and minimum cold utility;
- heat recovery;
- hot/cold pinch temperatures;
- heat cascade residual and non-negativity check;
- stream participation around the pinch;
- number and identity of streams excluded from the calculation;
- differences from source-reported targets, where available.

Do not compare absolute MW savings across differently sized refineries as if they were scale-normalized. Primary cross-case comparison is within-case relative change from the same case baseline. Specific energy per tonne is allowed only where a compatible throughput denominator is published.

### 4.4 Network-level distinctions

Keep the following boundaries separate:
- process-to-process heat recovery;
- fired-heater/furnace heat supplied to process;
- boiler/steam utility contribution;
- minimum hot utility target;
- cooling-water/air-cooler duty;
- post-HEN cold utility.

A site-wide inventory sum difference is not automatically an energy-balance residual. Never use aggregate hot/cold totals as a row-level network closure without exchanger and utility mapping.

## 5. Source-conflict and uncertainty scenarios

Three uncertainty families must not be conflated.

### U1 — Measurement / operating variability
Use only raw data or source-reported distributions with a documented sampling basis. Summary means, standard deviations and extrema do not define a multivariate temporal process and cannot be expanded into synthetic records.

### U2 — Epistemic / source uncertainty
Represent source-version alternatives, table conflicts, uncertain topology, rounded values and missing fields as named discrete cases. Keep literal source values unchanged. Do not average publication versions unless a source owner explicitly confirms that operation.

### U3 — Model / parameter uncertainty
Use source-supplied intervals or distributions where available. Otherwise:
- report local sensitivity around the source value; or
- define an explicitly labelled analyst stress range with rationale;
- do not convert the stress range into a probability distribution or confidence interval.

### 5.1 Minimum scenario set
1. Literal-source baseline.
2. Quality-screened baseline, excluding or quarantining rows with unresolved material conflicts.
3. Source-alternative scenario for each documented conflicting value/version.
4. Parameter sensitivity case for each fouling parameter that passes the input gate.
5. Combined adverse scenario only if joint combinations are physically and source-wise admissible.

No scenario may silently replace the source value. Every result table must include a scenario ID and the exact changed fields.

## 6. Fouling model specification — conditional

The source Ebert–Panchal formulation is:

`dR_f/dt = α Re^{-0.66} Pr^{-0.33} exp[-E_f/(R T_f)] − γ τ`

Required terms:
- `Re`: dimensionless Reynolds number based on the correct side/geometry;
- `Pr`: dimensionless Prandtl number;
- `T_f`: absolute film temperature in K;
- `τ`: wall shear stress in Pa;
- `α`, `γ`, `E_f`: exchanger-specific source parameters with the original time basis and units.

Before numerical use:
1. confirm tube/shell-side fluid assignment and flow direction;
2. verify property correlations and valid temperature ranges;
3. derive velocity, Reynolds number, Prandtl number and shear stress consistently;
4. verify geometry and roughness units;
5. identify initial fouling resistance/deposit thickness;
6. identify clean/dirty and bypass/operating boundary conditions;
7. test the zero-fouling, zero-flow and zero-cleaning limiting cases;
8. compare any reproducer output with an explicitly published nominal output.

For REF-X, RX-01–RX-06 in the dedicated input audit must pass before simulation results are used. Dynamic 1,240-day fitting and validation remain blocked without the original series.

## 7. Sensitivity and robustness analyses

### 7.1 Local sensitivity
For a model output (y) and input (x_i), use a normalized local sensitivity only where (x_i 
eq 0) and the model is sufficiently smooth:

`S_i = (∂y/∂x_i) × (x_i/y)`

For near-zero outputs or discontinuous pinch changes, report absolute perturbation effects instead of unstable normalized ratios.

### 7.2 Global sensitivity
Use variance-based indices only when input ranges/distributions and their dependencies are defensible. Otherwise use structured one-at-a-time or scenario-based perturbations. Do not report Sobol indices for arbitrary, unweighted scenario choices.

### 7.3 Decision robustness
Where the objective and all cost terms are complete, report:
- ranking of candidate actions by baseline and scenario;
- rank reversals;
- maximum/minimum benefits over admissible scenarios;
- worst-case regret only when the action set and objective are fully specified.

Where economics are incomplete or cost years/currencies differ, report energy-only outcomes and put economic extrapolation outside the primary conclusions.

## 8. Verification and acceptance tests

### 8.1 Software/unit tests
- CSV parser preserves blanks, quotes, signs and source identifiers.
- °C↔K and kJ/h↔kW conversions round-trip.
- Hot streams cool; cold streams heat unless a source-defined special service is documented.
- `Q = CP × |ΔT|` is calculated only for applicable sensible-heat rows.
- A zero stream or zero duty does not crash the PTA.
- Stream-order permutation does not change aggregate targeting.
- Splitting one stream into two identical-`CP` segments with contiguous intervals preserves the expected duty and cascade.
- Utility cascade remains non-negative after adding QHmin.
- Published source values never mutate during normalization or scenario execution.

### 8.2 Benchmark/regression
- Run established academic cases including 10SP1 and selected OpenHENS/PINCHCO problems.
- Check stream totals and heat-cascade values against independently calculated reference outputs where licence and source data permit.
- Reproduce at least three eligible refinery published targets before comparative analysis.
- Do not use the same source-derived outputs as both calibration and an independent validation reference.

### 8.3 Scientific acceptance
A result is accepted only when:
- input provenance is complete;
- unit conversions and signs are tested;
- boundary assumptions are explicit;
- a second independent calculation or benchmark exists where possible;
- all source discrepancies are retained in the output;
- claims are mapped to specific result and source evidence.

The thresholds used for engineering result matching must be defined by source precision, model purpose and physical significance before the full result set is examined. The existing dataset-audit screening limits are not automatically reused as model-acceptance limits.

## 9. Planned result tables and figures

1. **Table 1:** dataset/case lineage, process boundary, evidence class and eligibility.
2. **Table 2:** field-level source completeness and calculation dependency.
3. **Table 3:** source-Q/CP consistency residuals and quarantined rows.
4. **Table 4:** reproduced baseline Pinch targets per case.
5. **Table 5:** source-conflict and data-quality scenario comparison.
6. **Table 6:** sensitivity ranking and pinch/utility shifts.
7. **Table 7:** REF-X model input sufficiency and conditional fouling results (only if gates pass).
8. **Figure 1:** evidence-to-decision workflow.
9. **Figure 2:** case lineage/provenance map.
10. **Figure 3:** composite curves and heat cascades for eligible cases.
11. **Figure 4:** target/pinch variation across ΔTmin.
12. **Figure 5:** source-conflict scenario target range.
13. **Figure 6:** sensitivity/robustness map.
14. **Figure 7:** conditional REF-X fouling scenario response (only after RX gates pass).

## 10. Current implementation state

- Source audit and canonical archive exist.
- This document specifies the intended computations and checks.
- No new PTA implementation, fouling simulator, uncertainty calculation or numerical result was produced as part of this design step.
- Next: lock the final eligible case set, execute the independent literature-gap review, complete REF-X RX-01 to RX-06, then implement the PTA in a testable module.
