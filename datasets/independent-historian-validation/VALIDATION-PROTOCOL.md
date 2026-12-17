# Independent refinery historian validation — execution protocol

This protocol is executed only after receipt of an authorized timestamped raw historian export. It is not evidence that validation has already occurred. See [the acquisition status report](HISTORIAN-INDEPENDENT-VALIDATION-STATUS-2026-12-16.md).

## Intake datasets

### Rijeka (preferred first target)
- Expected: 61,170 observations, 5-minute cadence, six channels.
- Required channels: hot/cold mass flow and hot/cold inlet/outlet temperatures.
- Required metadata: timestamp/timezone, historian tags, units, sensor IDs/ranges, cleaning/overhaul and feed transition events, raw quality flags, preprocessing/imputation masks, and permission.

### REF-X (second target)
- Expected: 1,240 daily averages, five flow and seventeen temperature channels.
- Required metadata: original tag-to-equipment mapping, tube/shell side and inlet/outlet locations, raw/filtered/imputed data and masks, source filtering rules, cleaning and operating events, flow basis and units, thermophysical property basis and permission.
- Pressure drop must not be treated as measured unless original historian pressure tags are supplied; published model/soft-sensor pressure profiles are not raw measurement.

## Validation stages

1. **Immutable intake:** verify permission, file hashes, file format, provenance and source versions. Preserve source files unchanged.
2. **Time integrity:** validate timestamps, cadence, duplicates, gaps, DST/timezone and channel alignment.
3. **Tag/units audit:** crosswalk original tags to canonical variables, confirm engineering units and measurement locations; preserve original values.
4. **Quality screening:** range, flatline, drift, spike, missingness, sensor maintenance and operating-event flags. Never replace raw values in place.
5. **Physical consistency:** hot/cold temperature direction, terminal approach, mass/volumetric flow basis, property consistency and energy residuals with uncertainty.
6. **Regime segmentation:** cleaning/overhaul, crude/feed blend, throughput, startup/shutdown, bypass and abnormal operation.
7. **Frozen model test:** chronological train/validation/test partitions, no random row split, no window leakage, no test-set tuning.
8. **Metrics:** per-channel MAE, RMSE, bias, R², normalized error, residual autocorrelation and prediction-interval coverage; baseline persistence and physical-model comparisons.
9. **Energy reconciliation:** calculate hot-side and cold-side duties only with traceable Cp(T)/enthalpy and composition basis; report residual distributions and uncertainty. Do not call a CP·ΔT-derived duty independent ground truth.
10. **Fouling validation:** compare model indicators with independently recorded cleaning events, inspection or measured fouling resistance. Model-generated labels are not ground truth.
11. **Reproducibility:** publish sanitized scripts, split manifest, source hashes, environment and QA report; run CI on the authorized/sanitized package.

## Acceptance criteria to pre-register

- No unknown timezone, untraceable units or unexplained tag swaps in the final test set.
- No silent interpolation or imputation; every altered/excluded point has a mask and reason.
- Train/validation/test periods are chronological and event-aware.
- Report performance by channel and operating regime, not only pooled averages.
- All tolerance thresholds must be declared before opening final test results and justified by instrument/process uncertainty.
- Failed or unavailable measurements remain explicit; they are not silently dropped to improve scores.

## Deliverables after data receipt

- Immutable source manifest with SHA-256.
- Canonical long-form historian panel and tag dictionary.
- Data-quality and missingness report.
- Energy-balance reconciliation report with uncertainty.
- Chronological split manifest.
- Frozen-model predictions and per-channel metrics.
- Fouling/event validation report.
- Reproducible scripts, environment and CI run links.


## Normalized companion intake schemas — 2026-12-17

The per-tag/per-timestamp observation table remains the authoritative sample table. Do not overload it as the only representation of events, laboratory samples, physical-property calculations or file provenance. Use the companion templates under schemas/:

- TAG-DICTIONARY-SCHEMA.csv: original tag to canonical variable, equipment/stream, location, process side, units, cadence and calibration.
- EVENT-LOG-SCHEMA.csv: event intervals for cleaning, maintenance, shutdown/startup, bypass, trip, feed changes, throughput changes, calibration and sensor replacement.
- LAB-ASSAY-SCHEMA.csv: lab sample time, crude/feed identity, measured property, method, uncertainty and explicit Historian linkage interval/rule.
- PROPERTY-BASIS-SCHEMA.csv: Cp, enthalpy, density, viscosity and other properties with validity interval, pressure/temperature/composition basis and calculation method.
- FILE-MANIFEST-SCHEMA.csv: immutable source file, version, byte count, SHA-256, provider, licence, permission and redistribution status.

Event flags in the sample table may be derived convenience columns only; the separate event log is authoritative. Do not join lab assays to every Historian row without a documented sample/blend/time linkage. Do not use a property value outside its stated validity interval or without its composition and pressure/temperature basis.

The package validator is datasets/independent-historian-validation/validate_validation_package.py. It validates schema structure and source-evidence boundaries; it does not validate any raw process values.
