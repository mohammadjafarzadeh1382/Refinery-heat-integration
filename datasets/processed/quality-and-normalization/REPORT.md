# Data profiling, normalization staging and QA report

Generated from the raw files present in this repository.

## Scope and limitations

- The long-form staging table stores one nonempty source-cell value per row with file, sheet, row and column provenance; its row count is not a count of process observations.
- XLSX extraction is bounded: at most 5,000 nonempty cells per sheet for listed workbook sources and 200 cells per sheet for XLSX members inside CoBra ZIP archives; CSV sources are exported in full. Selection is deterministic row-major sampling, not random sampling.
- The source-sheet inventory and sampling-coverage audit report which workbook sheets are incomplete; sampled staging rows must not be used as a complete source transcription.
- Units are recorded only when explicitly stated in column headers; no unit conversion is guessed.
- DLR ZIP tabular members are profiled; non-tabular members remain preserved in the original ZIP and are logged.
- Non-refinery heat-pump, CO2 and DLR data remain separate from refinery operating data.
- The EU28 workbook is industrial waste-heat context, not refinery stream data.
- This is a reproducible staging normalization, not yet a physically harmonized engineering dataset.

## Source profile

| Dataset class | Sheets/tables | Nonempty rows | Columns |
|---|---:|---:|---:|
| fouling_experimental | 36 | 63109 | 353 |
| heat_exchanger_experimental | 1 | 303 | 22 |
| heat_pump_experimental | 2 | 183 | 64 |
| process_dynamic_experimental | 3 | 61994 | 800 |
| refinery_context | 45 | 59704 | 686 |
| refinery_real | 1 | 223 | 25 |

## Existing refinery stream energy-balance audit

- Rows audited: 223
- Pass (≤1%): 207
- Review (1–5%): 10
- Fail (>5%): 2
- Not testable: 4

The source-reported duty is never overwritten. Discrepancies are recorded alongside independently recomputed Cp·ΔT values.

## Outputs

- source-sheet-inventory.csv: workbook/sheet/table dimensions, total nonempty cells and retained-cell coverage metadata.
- sampling-coverage-audit.csv and STAGING-SAMPLING-COVERAGE-REPORT.md: explicit sheet-level sampling coverage and omitted-cell lower bounds.
- column-dictionary.csv: original column names, conservative variable classes and header-based unit hints.
- normalized-observations-long-part-*.csv.gz: gzip-compressed, one-million-row shards of source row/column/value records with provenance; concatenate after decompression if needed.
- source-qa-log.csv: parsing errors, missing sources and file notes.
- refinery-stream-energy-balance-audit.csv: independent Cp·ΔT checks.
- dataset-summary.csv: source-class coverage.

## Remaining engineering work

Before model fitting, manually verify unit systems, timestamps, sensor corrections, outliers, fluid identity and boundary conditions. Do not combine data across different physical systems without explicit conversion and domain labels.

### Energy-balance method applicability and exceptions

The constant-Cp screen is not physically applicable to Nynas streams 5B, 8, 10B and 11B because their source provenance identifies phase-change / enthalpy-based behavior; these four records are retained but marked not_testable with no pass/fail percentage. Nynas simulation-derived condensing segments 10C, 11A and 11C remain review flags even where the arithmetic difference exceeds 5%; they are not classified as measured-data failures. The two remaining major source discrepancies are PINCHCO Case 23 C10 and Zawiya 2022 C-1. Zawiya C-2 remains a cross-version review case. See ENERGY-BALANCE-EXCEPTIONS-REVIEW.md for the source-specific disposition.


## Documentation and interpretation controls — 2026-12-17

The detailed extraction algorithm, field semantics, source-domain boundaries and model-eligibility rules are now documented in:
- [Pipeline methods and limitations](PIPELINE-METHODS-AND-LIMITATIONS.md)
- [Staging data dictionary](STAGING-DATA-DICTIONARY.md)
- [Directory README](README.md)

### Current inventory interpretation
The inventory covers 88 sheets/tables across six configured source classes, with 185,516 nonempty source-table rows and 1,950 summed columns. These are source-table inventory counts; they are not a count of unique process observations. The 16,705,742 manifest rows are source-cell values, not process observations.

The source classes must remain separate:
- `fouling_experimental` includes the Mokrá cement-plant particulate-fouling mobile test rig (Zenodo 18755474), not refinery historian data.
- `heat_exchanger_experimental` and `heat_pump_experimental` are experimental non-refinery domains.
- `process_dynamic_experimental` is a distinct dynamic-process data family.
- `refinery_context` is annual/aggregate/context evidence, not exchanger time series.
- `refinery_real` is a 223-row stream transcription with mixed reported/derived provenance, not a time series.

### Engineering and legal gates
- The source-cell staging layer remains **not model-ready**.
- Unit hints are based only on explicit header tokens; no physical unit conversion has been performed by this staging step.
- Header-based variable classes are heuristic discovery labels, not canonical variable identifiers.
- Source-file presence in GitHub does not grant redistribution rights.
- The 223-row Cp·ΔT screen is an arithmetic check only; its exceptions are controlled in `ENERGY-BALANCE-EXCEPTIONS-REVIEW.md`.
- The 17 manifest-listed gzip shards are authoritative for this staging snapshot. The legacy combined gzip file is unmanifested and remains non-authoritative.
