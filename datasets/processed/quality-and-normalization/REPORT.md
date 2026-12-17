# Data profiling, normalization staging and QA report

Generated from the raw files present in this repository.

## Scope and limitations

- Source Excel/CSV values are preserved in a long-form staging table with file, sheet, row and column provenance.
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
- Review: 10 (includes simulation-derived condensing segments retained as review flags)
- Fail: 2 (source-level major discrepancies)
- Not testable: 4 (phase-change / enthalpy-derived segments excluded from constant-Cp screening)

The source-reported duty is never overwritten. Discrepancies are recorded alongside independently recomputed Cp·ΔT values. Phase-change and enthalpy-derived rows are excluded from the constant-Cp screen; simulation-derived condensing segments with large differences remain review flags rather than being mislabelled as measured-data failures.

## Outputs

- source-sheet-inventory.csv: workbook/sheet/table dimensions and nonempty row counts.
- column-dictionary.csv: original column names, conservative variable classes and header-based unit hints.
- normalized-observations-long-part-*.csv.gz: gzip-compressed, one-million-row shards of source row/column/value records with provenance; concatenate after decompression if needed.
- source-qa-log.csv: parsing errors, missing sources and file notes.
- refinery-stream-energy-balance-audit.csv: independent Cp·ΔT checks.
- dataset-summary.csv: source-class coverage.

## Remaining engineering work

Before model fitting, manually verify unit systems, timestamps, sensor corrections, outliers, fluid identity and boundary conditions. Do not combine data across different physical systems without explicit conversion and domain labels.
