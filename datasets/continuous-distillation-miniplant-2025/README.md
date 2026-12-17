# Continuous distillation mini-plant time series — Zenodo v1 / Scientific Data article

## Primary sources

**Dataset deposit:** Muraleedharan, A., Ferre, A., Arweiler, J., Jungjohann, I., Jirasek, F., Hasse, H. and Burger, J. (2025), *Time series data from a continuous distillation plant with and without anomalies for developing machine learning anomaly detection methods*, Zenodo v1. DOI: [10.5281/zenodo.17628963](https://doi.org/10.5281/zenodo.17628963). Version publication date: 17 November 2025. Licence: CC BY 4.0.

**Peer-reviewed data descriptor:** Muraleedharan et al. (2026), *Time series data with and without anomalies from a continuous distillation plant*, Scientific Data 13, Article 1369, published 1 October 2026. DOI: [10.1038/s41597-026-08308-7](https://doi.org/10.1038/s41597-026-08308-7).

The 2025 Zenodo record and 2026 journal publication are distinct source versions/references and must both be retained.

## Archive acquisition and integrity

The original `ContinuousDistillationData.zip` is already committed once, byte-for-byte, under:

`datasets/raw-public-binaries/Ancillary-lab-data/TUM-continuous-distillation-2025/ContinuousDistillationData.zip`

It is intentionally not duplicated in this directory.

- Archive size: 3,563,071 bytes.
- Source MD5 expected and actual: `9d57e894374486e130ff9885cd741f7e`.
- SHA-256: `8076e5cec0c1137ab0902c305a2603a4c4ec672308db563ff9749a9b9a7a34ec`.
- ZIP CRC: passed; no corrupt member.
- ZIP members: 98; CSV files: 45; YAML files: 28; YAML parse failures: 0.
- Total CSV records: 69,817; time-series experiment CSVs: 28 files / 69,528 timestamped records.
- The archive was not extracted into duplicate raw CSV files. The original ZIP is the immutable binary source; inventories and normalized metadata profiles are separate QA derivatives.

The latest full archive/row-profile CI is linked from the repository Actions history for workflow `Validate continuous distillation mini-plant source metadata`. The current validator checks the archive MD5/SHA-256, CRC, safe ZIP member paths, CSV/YAML inventory, timestamp precision, exact duplicate rows, label domains, YAML event metadata and event-to-label candidate windows. It does not claim independent process material-balance or sensor-calibration validation.

## Three laboratory scenarios and time coverage

The dataset contains three laboratory mini-plant scenarios:
1. Scenario A — single-component water distillation.
2. Scenario B — heteroazeotropic n-butanol/water separation with two columns and a decanter.
3. Scenario C — reactive distillation for polyoxymethylene ether (OME) synthesis.

The 28 time-series CSVs contain 69,528 timestamped records. At the published 30-second cadence, this row count implies **579.4 hours**. Summed first-to-last timestamps across the files yield approximately 579.156 hours. Both calculations support the 2026 article's description of approximately 580 hours. The Zenodo description states 630 hours; a 2025 preprint table also reports scenario durations totalling 630 hours. The discrepancy is preserved rather than silently resolved. See `SOURCE-VERSION-AND-DISCREPANCY-LOG.md`.

| Scenario | Time-series files | Timestamped rows | Row-implied coverage at 30 s |
|---|---:|---:|---:|
| A — water | 12 | 61,286 | 510.717 h |
| B — n-butanol/water | 9 | 4,916 | 40.967 h |
| C — reactive OME | 7 | 3,326 | 27.717 h |
| **Total** | **28** | **69,528** | **579.400 h** |

The 45 CSV files also include 17 non-time-series feature/concentration files; these account for the difference between 69,817 total CSV records and 69,528 time-series records.

## Timestamp and time-grid audit

- 28 time-series CSVs have parseable timestamps; 0 timestamp parse failures.
- 38,478 timestamp values have second precision; 31,050 values are minute-only.
- Among adjacent records, 38,452 intervals are evaluable at second precision: 38,434 exactly 30 seconds, 15 close to 30 seconds within rounding tolerance, 3 longer non-nominal intervals and 1 exact repeated second-precision timestamp; 0 out-of-order transitions.
- 31,047 adjacent intervals contain at least one minute-precision timestamp and are intentionally classified as unresolved. Repeated minute strings are not treated as proven duplicate measurements because the source time text has insufficient precision.
- 15,525 repeated minute-precision timestamp rows are reported separately.

The second-precision duplicate and all six exact whole-row duplicates are preserved. No rows were removed.

## Anomaly labels and YAML metadata

All 28 YAML files parse successfully. They contain 37 event records across 17 experiment documents and 140 extracted condition/metadata fields.

The archive profiles 224 label columns. One invalid label value is preserved and flagged:
- CSV: Scenario B, operating point 002, `test_anormal_experiment_001.csv`.
- CSV row: 400 (header included); timestamp: 19:46:30.
- Label: `Label (advanced/hard fault)`.
- Source value: `0.5`; schema permits only 0, 1, 2 or 3.

No rounding or replacement is applied.

The YAML event metadata are joined to their paired CSV files using within-file clock windows. All 37 event records obtain a paired CSV and candidate clock-window match. Calendar alignment is still limited:
- 23 event records belong to clock-only series with no calendar date.
- 8 have one candidate calendar day.
- 5 have multiple candidate days and therefore ambiguous calendar alignment.
- 1 has no candidate calendar day in the paired dated series.

Three events include both perturbation start and end times. For those three, the candidate label windows contain the advanced sequence codes 1 (cause), 2 (visible effect) and 3 (recovery). This is an internal metadata/label consistency check, not independent proof of physical causality. The other 34 events do not provide a complete perturbation interval, so the three-phase sequence cannot be fully checked for them.

See `validation/anomaly-label-window-crosswalk.csv`, `anomaly-label-phase-profile.csv` and `anomaly-label-qa-flags.csv`. The crosswalk is explicitly a clock-window candidate match, not calendar-day proof.

## Measurement provenance and scientific scope

This is real **laboratory mini-plant process time-series data**, not a refinery, refinery Historian, refinery HEN stream table or exchanger-fouling dataset. It is suitable only as an auxiliary corpus for time-series ingestion, measurement-provenance handling, multivariate process monitoring and anomaly-label pipeline tests.

Keep these source distinctions:
- Coriolis flow-meter columns identified by the article are direct meter readings.
- Bottoms flow M103/M203 is derived from buffer-vessel mass balances, not a direct flowmeter measurement.
- PDIC101/201 are differential-pressure measurements used as proxies for reboiler level.
- PDIC102/202 are differential-pressure measurements across packing.
- Controller/thermostat setpoints, valve states and actuator commands are not direct process-fluid measurements.
- Scenario B GC/Karl Fischer concentration values are offline sample analyses, not continuous sensor streams.

The 2026 article explicitly excludes slow degradation such as coking, corrosion, fouling, packing damage, foaming, leaks and maldistribution. The archive must not be used to validate refinery HEN targets, heat-exchanger duties/areas/U-values, fouling rates, cleaning cycles or full-scale industrial generalization. No independent material-balance reconstruction or physical sensor calibration has been completed in this audit.

## Repository layout

- `archive-manifest.json`, `source-metadata.csv`, `scenario-scope.csv`: source identifiers and scope.
- `variable-provenance.csv`: direct measurement vs derived / command / offline analytical distinctions.
- `anomaly-label-schema.csv`: source-described label meanings and value domains.
- `raw/README.md`: explains the single immutable ZIP location in the repository.
- `processed/README.md`: explains that no time-series data have been transformed or normalized.
- `validation/`: source-file inventory, hashes, CSV/YAML profiles, timestamp grid and interval audit, duplicate/label flags, extracted event metadata, experiment-condition metadata, event-window crosswalk, scenario coverage summaries and QA reports.
- `validate_miniplant.py` and `.github/workflows/validate-continuous-distillation-miniplant.yml`: reproducible archive and metadata QA.

The repository does not contain a second extracted copy of the ZIP's CSV/YAML files. Preserve the archive as the original source and keep any future extracted/normalized data separate.
