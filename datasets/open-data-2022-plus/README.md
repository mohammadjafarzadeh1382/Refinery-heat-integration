# Open thermal and process datasets (2022+)

This collection supplements the refinery-specific public material already in this repository. Priority is given to datasets published from 2022 onward, with raw measurements and downloadable files rather than papers that only describe unavailable data.

## Acquisition status

Run **Acquire open thermal datasets (2022+)** from GitHub Actions, or push a change to the downloader/workflow. The workflow downloads selected Zenodo files, computes SHA-256, records the Zenodo checksum and metadata, and commits files smaller than 80 MiB to this private repository.

Raw files are stored under `raw/<Zenodo-record-id>/`. The authoritative acquisition record is `ACQUISITION-MANIFEST.csv`; skipped or failed files are listed in `ACQUISITION-ISSUES.csv`.

## Selected sources

| Year | Dataset | What the raw data contain | Relevance to this project | Limitation |
|---|---|---|---|---|
| 2026 | [Heat Exchanger Design Framework for Particle-Contaminated Waste Heat](https://zenodo.org/records/18755474), DOI [10.5281/zenodo.18755474](https://doi.org/10.5281/zenodo.18755474) | Short- and long-term pressure-drop and temperature measurements, including shell-side/tube-side tests and sensitivity data | **High** — direct fouling / pressure-drop / heat-transfer evidence for fouling-model development | Experimental waste-heat test rig, not refinery historian data; paper status and exact operating conditions must be checked before combining |
| 2024 | [Variable-capacity heat-pump refrigerant-charge experiments](https://zenodo.org/records/14258572), DOI [10.5281/zenodo.14258572](https://doi.org/10.5281/zenodo.14258572) | 175 workbook test rows (96 B0W35, 79 B0W45) matching the article's 175 test conditions; Zenodo description says 75; temperatures, gauge pressures, volumetric flow rates, compressor power and atmospheric pressure | **Medium-high** — thermodynamic consistency, flow/temperature response and model testing | Heat-pump system, not refinery service; source metadata identifies CC BY-NC 4.0, so retain attribution and non-commercial restrictions |
| 2022 | [Supercritical CO2 tri-partite gas-cooler experiments](https://zenodo.org/records/6405324), DOI [10.5281/zenodo.6405324](https://doi.org/10.5281/zenodo.6405324) | Experimental data for three brazed-plate heat exchangers across DHW, space-heating and combined modes; inlet pressure, temperature and mass-flow effects | **High for exchanger calculations** — thermal duty, pressure/temperature and flow-response checks | CO2/water heat-pump application, not refinery fluids; license must be read from record metadata and cited |
| 2024 / 2026 | [Global oil-refinery plant-level decarbonization pathways](https://zenodo.org/records/18142145), current v11 DOI [10.5281/zenodo.18142145](https://doi.org/10.5281/zenodo.18142145); historical v3 [10.5281/zenodo.14059681](https://doi.org/10.5281/zenodo.14059681); shared concept DOI [10.5281/zenodo.11200961](https://doi.org/10.5281/zenodo.11200961) | Seven XLSX workbooks and two uncertainty CSVs; 1,062 refinery process-unit emissions records; associated model archive [18142127](https://zenodo.org/records/18142127) | **Medium for refinery context** — plant/process-unit emissions, decarbonization pathways, mitigation-cost and uncertainty analysis | Not stream-level HEN data; preserve v3 and v11 separately. CC BY 4.0 is recorded in the acquisition manifest; retain attribution and verify record-level terms before redistribution |
| 2026 (base year 2023) | [IndustryForge plant-level energy demand, production and CO₂ emissions for European industry](https://zenodo.org/records/23158813), DOI [10.5281/zenodo.23158813](https://doi.org/10.5281/zenodo.23158813) | Plant/facility master and energy-carrier Parquet data, sector roll-ups, source inventory, data dictionary and QA metadata | **Medium for refinery context** — plant-level energy/emissions and production context; refinery subset requires sector and accounting-basis audit | Not exchanger-stream or historian data; README and data dictionary refer to different version directories/plant counts and require version-consistency review |
| 2025 | [DLR CoBra high-temperature heat-pump demonstrator](https://zenodo.org/records/15862451), DOI [10.82481/cobra.2025](https://doi.org/10.82481/cobra.2025) | 1-Hz sensor/actuator readings across 23 test days: temperatures, pressures, speeds, mass flows, valve positions and operating protocols | **Medium** — dynamic thermal-system and time-series validation methods | Not a refinery and not an exchanger-only dataset; only three representative test days are archived locally. No primary-source BFB003 correction has been verified; preserve original values. The embedded 20250218 experiment-description PDF conflicts with its CSV date and the Zenodo table of contents; see the QA report. |

## Research use and data separation

Do **not** merge these datasets into one artificial refinery dataset. Keep separate source-level tables and labels:

1. `refinery_real`: actual refinery evidence (EPA and other plant sources already in this repository).
2. `fouling_experimental`: experimental fouling and pressure-drop measurements.
3. `heat_exchanger_experimental`: non-refinery exchanger / heat-pump experiments.
4. `process_dynamic_experimental`: high-frequency demonstrator measurements.
5. `refinery_context`: refinery-level emissions and decarbonization context.
6. `simulation_generated`: any synthetic or process-simulator-generated cases, clearly marked as simulated.

Use non-refinery experimental datasets to test equations, numerical solvers, feature pipelines and dynamic methods—not as proof of refinery-wide field performance. Report validation separately by source and domain.

## Licensing

Open access is not automatically equivalent to an unrestricted redistribution license. The downloader records the license identifier returned by Zenodo. Preserve source attribution, DOI, checksums and any non-commercial/share-alike conditions. Before making this repository public or redistributing any file, confirm the specific record's license and terms. Files with missing license metadata must be treated conservatively.

## Reproducibility

- Downloader: `scripts/acquire_open_thermal_datasets.py` (verifies the Zenodo-provided checksum before recording a file as verified).
- Manifest validator: `scripts/validate_open_data_manifest.py` (rechecks every archived file's existence, size, SHA-256 and source checksum).
- Workflow: `.github/workflows/acquire-open-thermal-data.yml`
- Manifest: `ACQUISITION-MANIFEST.csv`
- Issues: `ACQUISITION-ISSUES.csv`

## Collection integrity audit — 17 December 2026

Collection-level audit is now complete. The manifest contains 26 files across six Zenodo records, matching the 26 files in the raw directory tree. GitHub Actions run 50011691100 succeeded: 26/26 files exist, total 47,515,365 bytes, all file sizes match, SHA-256 and Zenodo-provided source checksums match, and there are zero acquisition issues. The revised manifest status is `downloaded_source_checksum_and_sha256_verified`.

Five records carry CC BY 4.0; record 14258572 carries CC BY-NC 4.0 and must remain non-commercial. Record 23158813 (IndustryForge) is included in the manifest and source summary; its README and data dictionary refer to different build directory names and facility counts, so its version-specific contents require review before extracting refinery-sector figures.

See [COLLECTION-QA-REPORT.md](COLLECTION-QA-REPORT.md). Source reviews and structural/time QA are complete for 18755474, 14258572, 6405324, refinery decarbonization v3/v11 and DLR CoBra 15862451. CoBra's 20250218 document mismatch, BFB003 circuit mapping and energy-balance validation remain open; IndustryForge 23158813 is next.


## Individual source review

- [Zenodo 18755474 source and scientific-scope review](validation/18755474/SOURCE-REVIEW.md).
- Structural workbook profiling is generated by `scripts/audit_fouling_18755474.py` into `validation/18755474/`. It is an intermediate step; quantitative fouling validation is not yet approved.


### Zenodo 18755474 — first-pass profiling outputs

- [Source and scientific scope review](validation/18755474/SOURCE-REVIEW.md)
- [Data-quality report](validation/18755474/DATA-QUALITY-REPORT.md)
- [Workbook profile](validation/18755474/WORKBOOK-PROFILE.md)
- [Machine validation summary](validation/18755474/validation-summary.json)
- [Normalized pressure-drop observations](validation/18755474/pressure-drop-observations.csv)
- [Normalized temperature observations](validation/18755474/temperature-observations.csv)
- [Per-session statistics](validation/18755474/session-summary.csv)
- [Sensitivity workbook cell/formula audit](validation/18755474/sensitivity-cell-audit.csv)
- [Unmapped temperature cells](validation/18755474/unmapped-temperature-cells.csv)

The raw workbooks remain unchanged. The normalized exports preserve source file, sheet, Excel row, timestamp, channel, value and QA flag. Physical interpretation and refinery transfer validation remain open.


### Zenodo 14258572 — variable-capacity heat-pump benchmark

- [Source and scientific-scope review](validation/14258572/SOURCE-REVIEW.md)
- [Data-quality report](validation/14258572/DATA-QUALITY-REPORT.md)
- [Workbook profile](validation/14258572/WORKBOOK-PROFILE.md)
- [Machine validation summary](validation/14258572/validation-summary.json)
- [Normalized 175-row test matrix](validation/14258572/normalized-test-matrix.csv)
- [B0W35 source-sheet export](validation/14258572/B0W35.csv)
- [B0W45 source-sheet export](validation/14258572/B0W45.csv)

The workbook and article both contain 175 test conditions (96 B0W35 and 79 B0W45), while the Zenodo description says 75 experiments. This metadata discrepancy remains flagged. License is CC BY-NC 4.0; non-commercial use only. This is a heat-pump benchmark, not refinery or fouling data.


### Zenodo 6405324 — supercritical CO2 tripartite gas cooler

- [Source and scientific-scope review](validation/6405324/SOURCE-REVIEW.md)
- [Workbook profile](validation/6405324/WORKBOOK-PROFILE.md)
- [Machine validation summary](validation/6405324/validation-summary.json)
- [Derived inlet/outlet deltas](validation/6405324/derived-deltas.csv)

This is a supercritical-CO2 brazed-plate heat-exchanger benchmark (DHW, SH and combined modes), not refinery or fouling data.


### Zenodo 6405324 — sCO2 tripartite gas cooler

- [Source and scientific-scope review](validation/6405324/SOURCE-REVIEW.md)
- [Data-quality report](validation/6405324/DATA-QUALITY-REPORT.md)
- [Workbook profile](validation/6405324/WORKBOOK-PROFILE.md)
- [Machine validation summary](validation/6405324/validation-summary.json)
- [302-row source-sheet export](validation/6405324/Sheet1.csv)
- [Derived pressure/temperature deltas](validation/6405324/derived-deltas.csv)

The 302 steady-state points are grouped by HX1/HX2/HX3 and DHW/SH/DHW+SH mode. This is a supercritical-CO2 thermal-hydraulic benchmark, not refinery or fouling data.


### Zenodo 18142145 / 14059681 / 18142127 — refinery decarbonization v3/v11 and model archive

- [Source and scientific-scope review](validation/18142145/SOURCE-REVIEW.md)
- [Data-quality and scientific-suitability report](validation/18142145/DATA-QA-REPORT.md)
- [Workbook profile and v3/v11 cell-level comparison](validation/18142145/WORKBOOK-PROFILE.md)
- [Machine-readable workbook profile](validation/18142145/workbook-profile.json)
- [v3/v11 file comparison](validation/18142145/RELATED-DEPOSIT-COMPARISON.csv)
- [1,062-row refinery ID crosswalk](validation/18142145/REFINERY-ID-CROSSWALK.csv)
- [Configuration-label crosswalk](validation/18142145/CONFIGURATION-CROSSWALK.csv)
- [Model-code static review](validation/18142127/MODEL-CODE-REVIEW.md)
- [Model archive inventory](validation/18142127/archive-inventory.csv)
- [Static code audit](validation/18142127/STATIC-CODE-AUDIT.md)

The 1,062 refinery IDs crosswalk exactly between the process-unit emissions workbook and Figure 4a. Configuration labels use different levels of detail and are crosswalked by refinery ID; the source typo “Mediumn” is retained and flagged. This source is not an exchanger-stream dataset. The model code has not been executed; Windows absolute paths, unresolved file references, unpinned dependencies and missing RNG seeds must be addressed before numerical reproduction.


### Zenodo 15862451 — DLR CoBra selected test days

- [Source and scientific-scope review](validation/15862451/SOURCE-REVIEW.md)
- [Data-quality report](validation/15862451/DATA-QA-REPORT.md)
- [Timestamp QA](validation/15862451/COBRA-TIMESERIES-QA.csv)
- [Sensor inventory](validation/15862451/COBRA-SENSOR-INVENTORY.csv)
- [BFB003 signal QA](validation/15862451/COBRA-BFB003-QA.csv)
- [Embedded-document text extracts](validation/15862451/COBRA-DOCUMENT-EXTRACTS.md)
- [Document issues register](validation/15862451/COBRA-DOCUMENT-ISSUES.csv)


### Zenodo 18755474 — provisional synchronized candidate cohort

A session-safe pressure/temperature candidate panel is now generated separately from the generic long-form staging layer:
- [Candidate cohort README](validation/18755474/candidate-cohort/README.md)
- [Machine-readable candidate panel manifest](validation/18755474/candidate-cohort/candidate-panel-manifest.json)
- [Session join summary](validation/18755474/candidate-cohort/session-join-summary.csv)
- [Unmatched session inventory](validation/18755474/candidate-cohort/unmatched-session-inventory.csv)

The builder produced 275,458 nearest-time pressure/channel pairs across 11 same-configuration matched sessions, stored in six gzip CSV shards with SHA-256 hashes. Three pressure-only sessions, two temperature-only sessions and 20,571 unmatched pressure/channel pairs are explicitly recorded. No interpolation or cross-session joins were used. This is Mokrá cement-plant mobile test-rig evidence, not refinery historian data. Every row remains ineligible for scientific model training until sensor calibration, SS/TS semantics, equipment geometry, gas flow, particle loading and event history are resolved.

Candidate-panel CI run 50073344529 succeeded.


## Important scientific-use restriction — refinery heat-demand field

A follow-on audit found that all 24 country-level refinery heat-demand/production ratios are exactly 0.600 MWh/t. IndustryForge's own method documentation explains that refinery process heat is a bottom-up production × route-intensity estimate, not an independently measured heat-demand series. The 328.88 TWh/y total must therefore be treated as model-derived scenario context, not empirical plant heat consumption or exchanger duty. See [the detailed QA report](validation/23158813/QA-REPORT.md) and [the new heat-intensity audit](validation/23158813/REFINERY-HEAT-INTENSITY-AUDIT.csv).

The source documentation also explicitly distinguishes the plant-master pre-anchoring recipe from the anchored carrier layer; never combine their totals. Method source: https://git.persee.minesparis.psl.eu/energy-alternatives/industryforge/-/tree/main
