# Acquisition update — 15 December 2026

Repository: https://github.com/Japharzadeh/Refinery-heat-integration

## What was newly added in this update

### EPA Component 3
The official EPA 30 March 2012 memo was revisited. The nine facility-level examples already in the repository were checked against the paired rows in Tables IV-1A and IV-1B. Three new machine-readable transcriptions were added from published aggregate tables:

| File | Source table | Records | Meaning |
|---|---:|---:|---|
| `processed/component3-sector-aggregates-table-v1.csv` | V-1 | 16 | Equal-weight facility-average mean, median, minimum and maximum |
| `processed/component3-sector-throughput-weighted-aggregates-table-v2.csv` | V-2 | 16 | Throughput-weighted feed-analyte values and sectorwide throughput estimates |
| `processed/component3-sector-facility-count-ranges-table-v3.csv` | V-3 | 24 | Facility counts in published analyte ranges |

The extraction guide is `COMPONENT-3-PUBLIC-AGGREGATES.md`. A Python validator checks row counts, field widths, unique facility IDs, range arithmetic and Table V-3 group totals.

**Scope warning:** these are feed-chemistry / physical-property and sector-summary data. They are not hot/cold process-stream tables, Cp(T), stream enthalpy, exchanger duties or historian time series. EPA's memo states that data QA was not yet final and that some facilities submitted CBI; no CBI-specific rows have been included.

### Rijeka refinery fouling study
Added:
- `refinery-fouling-2025/processed/time-series-variable-dictionary.csv`: six reported variable codes, units, side/role, sample count and five-minute interval.
- `refinery-fouling-2025/RAW-DATA-REQUEST-SPECIFICATION.md`: requested raw and preprocessed files, required historian/sensor/event metadata, and validation rules.

Existing process-summary, crude-property and exchanger-geometry CSVs remain published summaries/metadata. They do not reconstruct the 61,170-row time series.

### Repository indexing and status
Updated the root README, the EPA Component 3 extraction notes, the Rijeka dataset README, the source binary index, the download status and the eight-item acquisition status.

## Items still not obtained

| Dataset / file | Remaining blocker |
|---|---|
| Full Preem LYR 2013 workbook, all unit worksheets and calculation backgrounds | CIT / Preem administrator permission and source workbook delivery |
| Rijeka 61,170 timestamped observations and original historian/preprocessed files | Corresponding-author response and reuse permission |
| Swedish refinery 212 stream-level records and unit/area crosswalk | Author/refinery data-owner delivery |
| Full stream thermophysical properties (pressure, composition, phase, Cp(T), enthalpy, flow basis) | Source-specific process data; public summaries do not provide these fields comprehensively |
| Daily 1,240-day refinery fouling historian series | Author and refinery-owner access; no row-level public download identified |
| Suez ADU Table S1 detailed stream records | Plant-owner permission; the paper reports confidentiality |
| Full original EPA Component 1–4 ACCDB/XLSX/ZIP files and facility source submissions | Files are publicly indexed by EPA / docket, but the binary transfer to the repository working environment failed; the docket source records and binary index remain the acquisition route |
| Original PDF/XLSX/CSV/ZIP primary-source binaries across all cases | Binary downloads could not be transferred into this session's GitHub working path |

## External-contact status
The request drafts under `requests/` are still drafts. No emails were sent and no third-party data was delivered or granted. No confidential or CBI data were reconstructed, inferred or included.

## Reproducibility / intake rules
When third-party data arrives:
1. Preserve every original binary unchanged and record provider, date, licence, byte size and SHA-256.
2. Keep raw, cleaned, imputed, reconciled, derived and simulated datasets separate.
3. Require original units, timestamps/timezone, historian tags, quality flags and a data dictionary.
4. Validate row counts, time cadence, sensor gaps, units and independent energy balances before normalization.
5. Add records to the canonical stream table only when their original source, unit basis and measured/derived status are clear.

## Bottom line
The repository now contains additional checked public EPA aggregate data and a more precise Rijeka intake specification. The full requested acquisition is **not complete**: the largest missing items are private/permission-gated refinery source datasets and source binaries that could not be transferred in this environment.
