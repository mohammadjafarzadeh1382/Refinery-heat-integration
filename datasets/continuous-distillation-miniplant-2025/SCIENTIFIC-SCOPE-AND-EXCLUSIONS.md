# Scientific scope, recommended use and exclusions

## Recommended use in this research
Use this dataset only as an auxiliary, real laboratory process time-series corpus to test:
- robust CSV/YAML ingestion and file-level provenance;
- multivariate sensor/actuator time-series feature handling;
- normal/anomalous train-test partition awareness;
- binary and staged anomaly-label interpretation;
- sensor calibration metadata, missing-value and signal-quality review;
- process monitoring, drift/spike interpretation and visualization;
- label-aware validation and model evaluation workflows.

## Explicit non-use
Do not use it to:
- validate a refinery HEN or Pinch target;
- infer exchanger duty, area, U-value, heat-transfer coefficient or heat-transfer resistance;
- validate crude preheat fouling or cleaning cycles;
- estimate long-term fouling rates, coking, corrosion or column internals degradation;
- claim refinery-scale or industrial-site generalization;
- mix these measurements with the refinery canonical stream table;
- treat derived bottoms flow or controller setpoints as direct process measurements;
- model startup/shutdown or long transient operation, because these phases were removed.

The 2026 paper explicitly states that fouling of internals and other slow degradation faults are outside the dataset's scope, and that reported anomalies evolve over minutes to hours.

## Important preprocessing cautions
- Use scenario + operating-point + experiment as a compound identifier.
- Clock-time timestamps contain no calendar date; they are local within-file sequence markers, not global datetimes.
- Preserve source ordering and 30-second time-grid conventions.
- Scenario B timestamps were aligned across two acquisition systems; early 20-second readings from one column were averaged into 30-second bins by the authors. Do not reverse this without raw data.
- Separate direct Coriolis meter readings from bottoms flows derived through buffer-vessel mass balances.
- Keep offline GC/Karl Fischer concentration values distinct from continuous signals.
- Keep normal training runs and anomalous test runs distinct; do not randomly split rows across a single experiment and leak time context.
- Preserve all anomaly labels and their common/advanced semantic levels.
- Do not treat routine signal spikes or control-loop variation as labelled faults without consulting per-experiment metadata.
- Report material-balance losses as source observations; do not apply a blanket correction to every row.

## Role in the overall refinery study
This dataset does not add a refinery, exchanger train, plant campaign or real fouling case. Its contribution is a supplementary process-monitoring pipeline test bed only. The industrial evidence base for refinery fouling remains dependent on the refinery-specific Historian and exchanger-cleaning datasets tracked elsewhere in the repository.
