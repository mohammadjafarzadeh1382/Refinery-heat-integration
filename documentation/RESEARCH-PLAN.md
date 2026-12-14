# Research plan

## Working research direction

**Provisional title:** Multi-Objective and Robust Optimization of Heat Integration Networks in Refinery Units Considering Operating Uncertainties and Heat Exchanger Performance Degradation.

This is a working direction, not a finalized novelty claim. A literature review is required to establish what is genuinely new relative to existing pinch/HEN, fouling-aware, and robust optimization studies.

## Proposed benchmark design

- Primary benchmark: PINCHCO Case 24, Crude Fractionation Unit.
- Independent benchmark: PINCHCO Case 23, Bandar Imam Aromatics Plant.
- Optional algorithm sanity check: 10SP1.
- Site-wide extension: Swedish refinery 212-stream study.
- Waste-heat/heat-pump extension: EU28 industrial process and waste-heat dataset, subject to schema audit.
- Fouling model calibration: only measured time-series data with verified access; otherwise use clearly labelled parametric scenarios.

## Work packages

### WP1 – Source acquisition and curation
Download permitted source material, calculate SHA-256 checksums, preserve original files, extract tables, and create dataset-specific dictionaries.

### WP2 – Data validation
Check temperature direction, stream classification, (Q)-versus-(dot m C_p Delta T), units, duplicate IDs, missing values, and consistency with published totals. Produce a validation report before modeling.

### WP3 – Pinch targeting
Implement temperature shifting, interval heat cascade, pinch identification, minimum hot/cold utility targets, hot/cold composite curves, and grand composite curve. Document the (Delta T_{min}) convention and whether temperatures are shifted by (Delta T_{min}/2).

### WP4 – HEN synthesis and optimization
Develop a reproducible superstructure model. Candidate objectives include annualized total cost, utility consumption, exchanger count, area, and/or emissions. State all annualization, cost, and feasibility assumptions. Use suitable MILP/MINLP formulations and report solver/version/tolerances.

### WP5 – Fouling and degradation
If measured data are unavailable, vary (U) or thermal resistance in controlled scenarios and label them synthetic. Distinguish fouling resistance from a direct arbitrary percentage reduction in (U). Examine effects on duty, area, utility demand, and network retrofit decisions.

### WP6 – Uncertainty and robustness
Define uncertainty distributions/ranges from literature or measured data. Do not call arbitrary perturbations empirical uncertainty. Compare deterministic, sensitivity, and robust/stochastic formulations with transparent assumptions.

### WP7 – Independent benchmark comparison
Compare predicted utility targets, network topology, exchanger duties/areas, and annualized costs against published reference solutions. Explain deviations due to assumptions, rounding, or model scope.

## Key scientific cautions

- A benchmark case is not equivalent to raw operational data.
- A paper reporting industrial data does not guarantee open access to the underlying row-level file.
- A geometric/thermal agreement with a benchmark is not field validation.
- DWSIM rigorous simulation requires more than stream temperatures and heat duties.
- No claim of a novel method should be made until a targeted review establishes the gap.
