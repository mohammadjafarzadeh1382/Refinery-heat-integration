# Continuous distillation mini-plant time series (2025 Zenodo dataset; paper published 2026)

## Source
Aparna Muraleedharan, Alvaro Ferre, Justus Arweiler, Indra Jungjohann, Fabian Jirasek, Hans Hasse and Jakob Burger, “Time series data with and without anomalies from a continuous distillation plant,” *Scientific Data*, 13, Article 1369 (published 1 October 2026).
- DOI: https://doi.org/10.1038/s41597-026-08308-7
- Zenodo record: https://zenodo.org/records/17628963
- Dataset DOI: https://doi.org/10.5281/zenodo.17628963
- Archive listed: `ContinuousDistillationData.zip`, 3.6 MB, MD5 `9d57e894374486e130ff9885cd741f7e`.
- Licence: CC BY 4.0.

## What the public dataset contains
The record describes 28 experiments spanning approximately 630 hours across three laboratory mini-plant scenarios: water distillation, heteroazeotropic n-butanol/water separation, and reactive OME distillation. The time series include temperature, pressure, flow, pressure differential, valve/actuator and other sensor signals, with metadata describing operating conditions and anomalies. The paper states that readings are stored at 30-second intervals and includes both normal and anomalous runs.

## Scientific scope limits
- This is real measured laboratory mini-plant data, not an operating refinery.
- It is highly useful for testing time-series parsing, sensor QA, anomaly labelling, control-signal integration and multivariate process monitoring.
- It is **not a crude-oil HEN/fouling dataset** and does not provide a long, gradual refinery fouling trajectory. Do not use it as direct evidence of refinery exchanger fouling.
- The published paper reports material-balance losses of approximately 7.9% in water runs and 6.4% in n-butanol/water runs, related to sampling, uncondensed vapour and hold-up; this should be considered when building balance tests.

## Acquisition status
The Zenodo record and file metadata were verified. The ZIP binary download was attempted but failed from this execution environment due an external DNS-resolution error. The file has **not** been committed to this GitHub repository. Download it from the official Zenodo record and preserve the original ZIP unchanged; extract derivative CSVs separately and cite the source.

## Use in this research
Use only as a supplementary time-series pipeline test. The priority for refinery fouling remains obtaining the real 61,170-row CDU preheat-train dataset from the 2025 Sensors paper authors and the 1,240-day refinery series from the 2022 dynamic-model authors.
