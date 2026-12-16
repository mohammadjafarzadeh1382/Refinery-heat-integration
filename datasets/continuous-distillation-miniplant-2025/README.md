# Continuous distillation mini-plant time series — Zenodo v1 (2025) / Scientific Data article (2026)

## Primary sources

**Dataset deposit:** Aparna Muraleedharan, Alvaro Ferre, Justus Arweiler, Indra Jungjohann, Fabian Jirasek, Hans Hasse and Jakob Burger, *Time series data from a continuous distillation plant with and without anomalies for developing machine learning anomaly detection methods*, Zenodo, version v1.
- Record: https://zenodo.org/records/17628963
- Dataset DOI: https://doi.org/10.5281/zenodo.17628963
- Zenodo version publication date: 17 November 2025.
- Listed archive: ContinuousDistillationData.zip, 3.6 MB, MD5 9d57e894374486e130ff9885cd741f7e.
- Licence: CC BY 4.0.

**Peer-reviewed data descriptor:** Muraleedharan, A., Ferre, A., Arweiler, J. et al., “Time series data with and without anomalies from a continuous distillation plant,” *Scientific Data*, 13, Article 1369 (published 1 October 2026).
- DOI: https://doi.org/10.1038/s41597-026-08308-7
- The article has a distinct title and publication date from the 2025 Zenodo dataset deposit; both references must be retained.

## What the public dataset describes

Zenodo describes 28 experiments spanning 630 hours across three laboratory mini-plant scenarios:
1. Scenario A — single-component water distillation in column C1.
2. Scenario B — heteroazeotropic n-butanol/water separation using columns C1/C2 and a decanter.
3. Scenario C — reactive distillation for polyoxymethylene ether (OME) synthesis.

The article describes up to 38 sensors and 11 actuators depending on scenario. Reported signal groups include temperature, head pressure, flow, differential pressure, control setpoints, thermostat settings, valve/pump/sensor status and actuator commands. Scenario B also has offline concentration samples analysed by gas chromatography and Karl Fischer titration. Each experiment is accompanied by structured operating-condition and anomaly metadata.

The Zenodo record reports 630 hours; indexed text of the 2026 paper says approximately 580 hours. The source-version discrepancy is intentionally unresolved pending acquisition and row-level inventory of the exact deposited ZIP. See SOURCE-VERSION-AND-DISCREPANCY-LOG.md.

## Time-series and signal interpretation

- One row represents one 30-second time step in the published description.
- Timestamps are clock times (HH:MM:SS), with no calendar date; they are consecutive within each experiment file, not globally unique.
- Startup and shutdown phases were removed. The data represent nominally constant operating points, with routine disturbances, control responses and measurement variability still present.
- Scenario B uses two separate acquisition systems aligned by the authors onto a common 30-second grid. Some early 20-second readings were averaged into each 30-second window.
- Direct Coriolis flow-meter columns identified by the paper include F104, F102, F103 and F101. Bottoms-flow values M103 and M203 are derived from buffer-vessel mass balances, not direct flowmeter readings.
- PDIC101/201 are differential-pressure measurements used as proxies for reboiler level; PDIC102/202 are packing differential pressures. Thermostat and controller setpoints are not automatically process-fluid measurements.
- The article describes common binary anomaly labels and advanced 0–3 phase labels. Naturally occurring anomalies use binary labels; manually induced anomaly labels distinguish cause onset, visible effect and recovery.

See SOURCE-REVIEW.md, variable-provenance.csv and anomaly-label-schema.csv before designing features or validation splits.

## Scientific scope and exclusion

This is real measured **laboratory mini-plant process data**, not an operating refinery, refinery Historian, refinery HEN stream table or exchanger-fouling dataset. It is useful only as an auxiliary corpus for time-series ingestion, sensor QA, multivariate process monitoring and anomaly-label pipeline tests.

The 2026 article states that the anomalies develop over minutes to hours and explicitly excludes slow degradation such as coking, corrosion, fouling of column internals, packing damage, foaming, leaks and maldistribution. Startup/shutdown and long transient operation are also outside this dataset. Do not use it as direct evidence for refinery exchanger fouling, long-term heat-transfer deterioration, HEN retrofit or full-scale industrial generalization.

## Acquisition status — not complete

The official record and metadata have been reviewed. The original Zenodo ZIP could not be downloaded from the current execution environment because the runtime could not resolve zenodo.org. No binary archive bytes are present in this repository. Therefore the following are **not yet done**:
- source MD5/ZIP CRC verification and SHA-256 calculation;
- extraction and inventory of CSV, YAML, sensor-description and concentration files;
- exact file/experiment counts and row counts;
- timestamp gap/duplicate, missingness, range and label checks;
- recomputation of material balances from raw records.

The Zenodo file listing displays the ZIP at 3.6 MB, while separate indexed snapshots show record-level data-volume figures of 2.5 GB and 263.7 MB. Their relationship is unresolved and they must not be conflated. The manifest in archive-manifest.json tracks these separate observations.

GitHub currently contains metadata and audit documentation only. The raw ZIP has **not** been committed. The status is METADATA_REVIEWED; BINARY_NOT_ACQUIRED; ROW_LEVEL_QA_BLOCKED. Do not call this dataset complete until the original ZIP and all file-level checks are archived.

## Repository layout

- source-metadata.csv — verified source-level identifiers and metadata.
- scenario-scope.csv — scenario overview and suitability.
- variable-provenance.csv — direct measurement vs derived / command / offline analytical distinctions.
- anomaly-label-schema.csv — source-described label meanings.
- SOURCE-VERSION-AND-DISCREPANCY-LOG.md — duration, size and version discrepancies.
- SOURCE-REVIEW.md and QA-REPORT.md — source audit and current gate.
- DATA-AVAILABILITY.txt and REUSE-AND-LICENCE-REVIEW.md — acquisition and rights status.
- raw/README.md — instructions for depositing the original ZIP unchanged.
- processed/README.md — no derived time-series data created yet.
- validate_miniplant.py and GitHub Actions workflow — metadata checks plus optional archive checksum/ZIP-integrity gate.


## CI status
Metadata-only GitHub Actions validation succeeded: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49679854656. Tested commit: 3d59cd1fa76bc6a1cad7187a1ffe94be257751bf. Log artifact: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49679854656/artifacts/16945281538 (ID 16945281538). The job explicitly reports ARCHIVE_STATUS: NOT_ACQUIRED; METADATA_ONLY_QA. It is not a raw ZIP or row-level data validation.
