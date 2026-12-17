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
| 2024 | [Global oil-refinery plant-level decarbonization pathways](https://zenodo.org/records/14059681), DOI [10.5281/zenodo.14059681](https://doi.org/10.5281/zenodo.14059681) | Supporting spreadsheets, including process-unit-based carbon emissions and plant-level mitigation pathways | **Medium for refinery context** — benchmarking and energy/emissions context | Not stream-by-stream exchanger data; record page currently does not display a clear license, so do not redistribute beyond permitted research use |
| 2026 (base year 2023) | [IndustryForge plant-level energy demand, production and CO₂ emissions for European industry](https://zenodo.org/records/23158813), DOI [10.5281/zenodo.23158813](https://doi.org/10.5281/zenodo.23158813) | Plant/facility master and energy-carrier Parquet data, sector roll-ups, source inventory, data dictionary and QA metadata | **Medium for refinery context** — plant-level energy/emissions and production context; refinery subset requires sector and accounting-basis audit | Not exchanger-stream or historian data; README and data dictionary refer to different version directories/plant counts and require version-consistency review |
| 2025 | [DLR CoBra high-temperature heat-pump demonstrator](https://zenodo.org/records/15862451), DOI [10.82481/cobra.2025](https://doi.org/10.82481/cobra.2025) | 1-Hz sensor/actuator readings across 23 test days: temperatures, pressures, speeds, mass flows, valve positions and operating protocols | **Medium** — dynamic thermal-system and time-series validation methods | Not a refinery and not an exchanger-only dataset; selected representative test days only; apply the author's 2026 correction for sink mass-flow sensor BFB003 |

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

See [COLLECTION-QA-REPORT.md](COLLECTION-QA-REPORT.md). Individual scientific audits remain open.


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
