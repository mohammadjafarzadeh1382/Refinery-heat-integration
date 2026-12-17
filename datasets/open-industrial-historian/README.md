# Open industrial Historian and process time-series sources

**Audit date:** 2026-12-17  
**Repository:** Japharzadeh/Refinery-heat-integration  
**Branch:** main

This register covers newly identified real industrial time-series sources relevant to oil, gas, petrochemical and adjacent process industries. It is separate from refinery stream-table benchmarks, academic HEN benchmarks, synthetic datasets and laboratory mini-plant data.

## Source-by-source dossier

### 1. Motor Oil Greece — refinery compressor DCS (2022)
- **Source:** https://zenodo.org/records/14866092
- **DOI:** https://doi.org/10.5281/zenodo.14866092
- **Publication:** https://ieeexplore.ieee.org/document/11006410/
- **Evidence:** measurements derived from a refinery distributed control system; coverage 2022-01-01 through 2022-12-31; 25 sensors and approximately 35,036 readings per sensor.
- **File:** `Centrifugal compressor _2022.xlsx`, approximately 11.1 MB.
- **Channels:** axial displacement, pressure, temperature and speed indicators. Exact tag/column inventory must be extracted from the workbook.
- **Classification:** real refinery DCS data for rotating equipment. It is not a heat-exchanger fouling dataset and must not enter the HEN stream table.
- **Licence:** exact Zenodo record-level reuse licence was not confirmed in this audit; do not mirror until captured.
- **Local status:** `SOURCE_VERIFIED_BINARY_NOT_YET_MIRRORED`.

### 2. Arab Potash Company — Sulzer centrifuge ABB 800xA Historian (2022–2023)
- **Source:** https://zenodo.org/records/17885723
- **DOI:** https://doi.org/10.5281/zenodo.17885723
- **Publication:** https://www.nature.com/articles/s41597-026-07665-7
- **Evidence:** real industrial centrifuge monitored by ABB 800xA DCS; data exported from its Historian; September 2022–August 2023; one-minute cadence; 525,600 timestamped observations.
- **Files:** `CFG_42_EDS_Data.xlsx` and `CFG_42_EDS_Data.csv`; five columns (timestamp plus four continuous channels).
- **Channels:** torque (% nominal load), vibration velocity (mm/s RMS), and two bearing temperatures (°C).
- **Classification:** real industrial Historian data, but potash processing rather than petroleum refining. Strong candidate for external process/condition-monitoring validation, not refinery-specific HEN validation.
- **Licence:** verify the exact Zenodo record licence before mirroring; open-access article status alone is not a redistribution licence.
- **Local status:** `SOURCE_AND_PUBLIC_FILES_VERIFIED_NOT_YET_MIRRORED`.

### 3. Aker BP Valhall — Open Industrial Data / Cognite
- **Access:** https://hub.cognite.com/
- **White paper:** https://www.cognite.com/hubfs/cognite-resources/2023-white-paper-open-industrial-data.pdf
- **Evidence:** real operational data from the first-stage compressor on the Valhall offshore platform, including time series, maintenance history and P&IDs for compressor and associated suction/discharge equipment; related lubrication, dry-gas-seal and condition-monitoring systems are also in scope.
- **Access model:** Cognite Hub / Cognite Data Fusion registration and platform access; described as a live/continuously available source rather than one static downloadable archive.
- **Classification:** direct oil-and-gas industrial source; highly relevant to compressor and process-equipment analytics.
- **Licence:** access/platform terms govern exports; public workshop code does not grant redistribution rights for plant time series.
- **Local status:** `ACCESS_GATED_LIVE_SOURCE_NO_LOCAL_RAW_EXPORT`.

### 4. Petrobras 3W Dataset v2 — offshore oil-well events
- **Official repository:** https://github.com/petrobras/3W
- **Dataset structure:** https://github.com/petrobras/3W/blob/main/3W_DATASET_STRUCTURE.md
- **Citation guidance:** https://github.com/petrobras/3W/blob/main/CITATION.md
- **Evidence:** multi-file Parquet dataset with timestamp-indexed observations. Current project documentation reports 27 variables and real plus simulated/drawn instances; the README reports 42 real wells covered.
- **Important separation:** only instances explicitly marked real qualify as measured data. Simulated/drawn instances must remain separately labelled and excluded from measured-data validation.
- **Scale/licence:** current v2 release is approximately 1.74 GB; official project states dataset data files are CC BY 4.0.
- **2026 Data Descriptor cross-check:** the *Scientific Data* paper for 3W Dataset 2.0.0 (DOI: https://doi.org/10.1038/s41597-026-07225-z) confirms the CC BY 4.0 release and describes a `dataset.ini` metadata file plus event-specific Apache Parquet files. Preserve the separation between real instances and simulated/drawn instances; the release is still upstream oil-well data, not refinery exchanger data.
- **Classification:** real offshore well-production time series exist, but this is not refinery HEN or exchanger Historian data.
- **Local status:** `OFFICIAL_UPSTREAM_REPOSITORY_AVAILABLE_NOT_MIRRORED`. The full large archive is deliberately not duplicated into this already large repository; pin an upstream release/commit and maintain a real-only manifest.

### 5. Equinor Volve — offshore field production and subsurface archive
- **Official source:** https://www.equinor.com/energy/volve-data-sharing
- **Equinor data-sharing:** https://www.equinor.com/energy/data-sharing
- **Evidence:** approximately 40,000 files covering the Volve field, which produced from 2008 to 2016; includes production/operating and subsurface information.
- **Access:** Equinor's open-data platform and documented access route.
- **Classification:** real offshore field data. Production/operational time series may be relevant; subsurface models, logs and documents are separate modalities and must not be called Historian time series.
- **Licence:** Equinor grants academic institutions, students and researchers use under the Equinor Open Data Licence. Preserve the licence and attribution; do not assume third-party derivatives have identical terms.
- **Local status:** `OFFICIAL_SOURCE_AVAILABLE_LARGE_MULTI_FILE_ARCHIVE_NOT_MIRRORED`. Do not download all files blindly; select operational time-series components after manifesting the source.

### 6. Zhejiang chemical plant — coal-fired boiler DCS time series (2022)
- **Figshare source:** https://springernature.figshare.com/articles/dataset/A_long-tailed_distribution_time-series_dataset_in_boiler_equipment/28868849
- **Publication:** https://doi.org/10.1038/s41597-025-05096-4
- **Evidence:** real coal-fired boiler operation at a chemical plant in Zhejiang; data archived with timestamps in the DCS real-time database; 2022-03-27 through 2022-04-01; five-second sampling; 86,400 samples and 30 variables.
- **Variables:** pressure, temperature, flow and oxygen-related channels, including boiler outlet steam temperature.
- **Variants:** uncompleted/raw CSV and AutoReg-completed/imputed CSV plus preprocessing code. The uncompleted version is the source-preserving choice; the completed version is a separate processed derivative and must never replace raw.
- **Classification:** real chemical-plant DCS time series, not refinery HEN data.
- **Licence:** a secondary dataset catalogue reports CC0, but authoritative Figshare record metadata must be checked before mirroring.
- **Local status:** `SOURCE_AND_FILE_VARIANTS_IDENTIFIED_NOT_YET_MIRRORED`.

### 7. Gelfilter — chemical-plant filter run-to-failure
- **Source/download page:** https://wouterd.win.tue.nl/gelfilter.html
- **Citation:** Soons et al., *Predicting Remaining Useful Life with Similarity-based Priors*, IDA 2020.
- **Evidence:** downloadable ZIP/CSV differential-pressure time series from a gel filter in a chemical plant; run-to-failure library for RUL research. Operator-informed replacement threshold is 2.4 bar from a base level of 0.2 bar.
- **Classification:** useful real industrial process RUL series. The source description does not establish that it is a DCS/PI Historian export; do not label it confirmed Historian or refinery data.
- **Licence:** page says free for research and benchmarking; no standard open-content redistribution licence was verified.
- **Local status:** `PUBLIC_DOWNLOAD_LINK_LICENSE_REVIEW_PENDING_NOT_MIRRORED`.

## Already archived — do not download again

The TUM continuous-distillation mini-plant dataset is already stored once at:

`datasets/raw-public-binaries/Ancillary-lab-data/TUM-continuous-distillation-2025/ContinuousDistillationData.zip`

Its size, MD5, SHA-256, ZIP integrity and detailed CSV/YAML QA are recorded in `datasets/continuous-distillation-miniplant-2025/QA-REPORT.md`. It is laboratory mini-plant data, not refinery Historian data. This update did not download or duplicate it.

Existing refinery evidence families (Rijeka 61,170 reported observations, REF-X 1,240-day measurement family and refinery-fouling-2025 61,170 reported observations) remain in their current dossiers. The reported counts do not mean the row-level raw files are in the repository.

## Acquisition and integrity policy

1. A source URL is not a local archive. A public file is not necessarily licensed for redistribution.
2. Before downloading, check the exact destination path and current manifest; if present, skip acquisition and verify the existing checksum instead.
3. Preserve original bytes and record source version, filename, byte count, source checksum, locally computed SHA-256, licence, acquisition date and commit.
4. Keep raw/incomplete, cleaned, imputed, reconciled, derived and synthetic data in separate paths.
5. For 3W, keep real and simulated/drawn instances separate. For the boiler dataset, keep uncompleted/raw and AutoReg-completed variants separate.
6. Do not mirror the full 3W or Volve archives into this repository without a size and licence review.
7. This commit adds source documentation and acquisition status only; none of the seven new source binaries is represented as downloaded or archived.
