# Data staging pipeline: methods, provenance and reproducibility

**Snapshot date:** 2026-12-17  
**Repository:** `Japharzadeh/Refinery-heat-integration`  
**Pipeline:** `scripts/profile_normalize_and_validate_datasets.py`  
**Output directory:** `datasets/processed/quality-and-normalization/`

## 1. Purpose and non-purpose

This pipeline inventories selected source workbooks, CSV files and ZIP-contained tabular files; preserves source coordinates; creates a deterministic, compressed source-cell staging layer; and performs a narrow arithmetic screen of the 223-row canonical refinery-stream transcription.

It is an ingestion/profiling and QA pipeline. It does **not** create a physically harmonized refinery process historian, a universal fouling dataset, a validated machine-learning cohort, or a full lossless transcription of every workbook.

A staging record represents one nonempty source cell, not one process observation. The 16,705,742 staging rows must never be cited as 16,705,742 operating observations.

## 2. Source classes and present inventory

The generated `dataset-summary.csv` reports the following inventory. Counts are sheet/table-level inventory counts; rows are source-table nonempty data rows, not necessarily unique physical observations.

| Dataset class | Sheets/tables | Nonempty source-table rows | Summed columns |
|---|---:|---:|---:|
| fouling_experimental | 36 | 63,109 | 353 |
| heat_exchanger_experimental | 1 | 303 | 22 |
| heat_pump_experimental | 2 | 183 | 64 |
| process_dynamic_experimental | 3 | 61,994 | 800 |
| refinery_context | 45 | 59,704 | 686 |
| refinery_real | 1 | 223 | 25 |
| **Total** | **88** | **185,516** | **1,950** |

The source classes are intentionally not interchangeable:

- `fouling_experimental`: the Zenodo 18755474 particulate-fouling mobile test-rig work at a cement plant (Mokrá), not a refinery historian. Its pressure-drop and temperature files require the dataset-specific candidate-cohort controls and physical metadata.
- `heat_exchanger_experimental`: a tri-partite gas-cooler experiment; not refinery field data.
- `heat_pump_experimental`: heat-pump laboratory/experimental records; not refinery field data.
- `process_dynamic_experimental`: CoBra dynamic-process datasets; keep separate from refinery historian records unless a task-specific physical mapping is justified.
- `refinery_context`: includes annual/contextual refinery energy, emissions and industrial waste-heat information. This class contains heterogeneous sources and is not one coherent process dataset.
- `refinery_real`: the 223-row `core-streams-canonical-v1.csv` stream transcription. It is an engineering source table with mixed reported/derived provenance, not a time series.

## 3. Extraction algorithm

### Excel workbooks

1. Open workbooks in read-only mode with cached formula values (`data_only=True`).
2. Inspect the first eight rows and select the first row containing a nonempty value as the header row.
3. Preserve the detected source row number, sheet name, source column name and source file path.
4. Traverse source rows and columns in deterministic row-major order.
5. For regular XLSX sources, retain at most the first 5,000 nonempty cells per sheet.
6. For XLSX/XLSM members inside configured ZIP sources, retain at most the first 200 nonempty cells per sheet.
7. Record the full observed nonempty-cell count and retained count in the inventory so incomplete extraction is visible.

The cap is applied per sheet and counts nonempty cells, not rows. It is deterministic truncation, not random sampling and not a statistically representative sample. Header detection is heuristic and can misidentify unusual worksheets; every sheet remains subject to source-specific review.

### CSV files

CSV sources are read in full in the current pipeline. Delimiter detection uses a bounded text sample and falls back to the most frequent of comma, semicolon, tab or pipe. This can fail for unusual quoting/embedded delimiters; the original file remains the authority.

### ZIP archives

Configured ZIP files are traversed member by member. XLSX/XLSM and CSV members are profiled using the rules above. Other member types are logged and remain preserved in the original ZIP; they are not silently discarded or represented as parsed observations.

## 4. Source-cell record schema

Each row in the 17 gzip shards has nine fields:

| Field | Meaning | Important limitation |
|---|---|---|
| `dataset_class` | Broad ingestion class | Not a physical compatibility declaration |
| `source_file` | Repository path or ZIP path plus member | Provenance locator, not a licence grant |
| `sheet` | Worksheet name or `CSV` | Not a process-unit identifier |
| `source_row` | One-based source row locator | For ZIP members, the member is embedded in `source_file` |
| `source_column` | Detected source header | Duplicate headers receive suffixes; not a canonical variable ID |
| `variable_class` | Conservative keyword-based category | Heuristic label; not a validated physical semantic |
| `unit_from_header` | Unit token detected in header, else `not_stated_in_header` | No conversion or dimensional validation |
| `raw_value` | Text serialization of the source cell value | Original binary source remains authoritative; text conversion/whitespace handling can occur |
| `normalization_status` | Provenance/status marker | Does not mean engineering normalization is complete |

The classifier uses header-keyword rules for temperature, pressure, flow, heat duty/power, energy, time, speed/frequency, control variables and thermophysical properties. The unit hint scans for a short list of explicit header tokens. Neither function infers units from value magnitude, dataset name or domain expectations.

The current staging pipeline does not add canonical timestamps, equipment tags, Rf, sensor calibration, fluid identity, process boundaries or a universal measured/derived label to every cell. These must be resolved by source-specific adapters.

## 5. Sampling coverage and known omission

Current audited coverage:

- 84 workbook sheets profiled.
- 21 workbook sheets have incomplete bounded extraction.
- At least 201,579 nonempty workbook cells were omitted from the staging layer across those sheets.
- Regular workbook cap: 5,000 nonempty cells per sheet.
- XLSX members within CoBra ZIP archives: 200 nonempty cells per sheet.
- CSV sources: full extraction according to the current pipeline.

The omitted-cell count is a lower bound for the identified incomplete sheets; it does not estimate all unparsed content in non-tabular files or any sources not included in the configured input list.

Use `source-sheet-inventory.csv`, `sampling-coverage-audit.csv` and `STAGING-SAMPLING-COVERAGE-REPORT.md` for sheet-level detail. Never use the bounded staging table as a complete workbook transcription.

## 6. Output artifacts and authority

| Artifact | Role | Authority |
|---|---|---|
| `normalized-observations-manifest.json` | Schema, row count, shard ranges, byte sizes and SHA-256 | Authoritative index for the 17-shard staging dataset |
| `normalized-observations-long-part-001..017.csv.gz` | Compressed source-cell records | Authoritative only as the manifest-listed staging snapshot |
| `source-sheet-inventory.csv` | Per-sheet/table inventory and extraction coverage | Authoritative for this pipeline run |
| `sampling-coverage-audit.csv` | Machine-readable retained/omitted coverage | Authoritative for configured workbook/CSV inputs |
| `column-dictionary.csv` | Original headers, heuristic class and header unit hints | Discovery aid; not a validated engineering dictionary |
| `source-qa-log.csv` | Parser/profile statuses and notes | Operational QA log |
| `dataset-summary.csv` | Source-class inventory roll-up | Inventory summary only |
| `refinery-stream-energy-balance-audit.csv` | 223-row Cp·ΔT arithmetic screen | Arithmetic screen only; see exception review |
| `normalized-observations-long.csv.gz` | Legacy combined artifact, not in manifest | Non-authoritative until byte/row equivalence is demonstrated |

Do not replace the 17 manifest-listed shards with the legacy combined artifact. Its presence does not establish equivalence.

## 7. Energy-balance arithmetic screen

For applicable sensible-heat rows, the script computes:

\[
Q_{calc}=C_p\,|T_{target}-T_{supply}|
\]

and relative difference:

\[
e=100\frac{|Q_{calc}-Q_{source}|}{\max(|Q_{source}|,10^{-12})}
\]

The check uses source-provided Cp and source temperatures/duty. It is not a mass/energy reconciliation, not independent sensor validation, and not proof that the source measurements are correct.

Current results for 223 stream rows:

| Status | Count | Interpretation |
|---|---:|---|
| pass | 207 | Arithmetic difference within 1% |
| review | 10 | Source basis, precision, simulated segment or version lineage needs review |
| fail | 2 | Material source-level discrepancy; do not silently overwrite |
| not_testable | 4 | Constant-Cp sensible-heat equation is not applicable or required inputs are absent |

The two major discrepancies are PINCHCO Case 23 stream C10 and Zawiya 2022 stream C-1. Zawiya C-2 remains a cross-version review case. Nynas phase-change/condensing streams are excluded where the simple equation is not physically appropriate. See `ENERGY-BALANCE-EXCEPTIONS-REVIEW.md`.

A `pass` means arithmetic consistency only. It must not be reported as independent validation of a refinery, exchanger or model.

## 8. Reproducibility and CI

From the repository root:

```bash
python scripts/profile_normalize_and_validate_datasets.py
python scripts/audit_normalized_observation_shards.py
python scripts/validate_staging_sampling_coverage.py
python scripts/validate_refinery_stream_energy_balance_audit.py
python scripts/validate_canonical_integration_contract.py
```

The GitHub Actions workflow `.github/workflows/validate-canonical-integration-contract.yml` runs the deterministic contract, shard, sampling-coverage and energy-screen validators. The profiling workflow rebuilds staging outputs and commits generated QA artifacts. Always inspect the run's final status and commit before declaring a run successful.

## 9. Modelling eligibility

The staging table is **not approved for direct model training**. Before creating a model-ready cohort, a source-specific adapter must establish at least:

- stable dataset/site/unit/equipment identifiers;
- physical variable definition and verified units;
- timestamp/timezone/cadence or documented experiment index;
- measured, laboratory-measured, derived, simulated, digitized or reported origin;
- sensor calibration, operating conditions, fluid/material identity and boundary conditions as applicable;
- fouling target equation, unit, area basis and clean reference, if Rf is used;
- cleaning/shutdown/event boundaries and missingness rules;
- rights/licence and redistribution status;
- deterministic source-to-output lineage and validation tests.

Split time series chronologically before fitting scalers or imputers. For cross-exchanger/site claims, hold out entire exchangers/sites. Never allow windows to cross cleaning, shutdown or operating-regime boundaries. Keep laboratory, cement-rig, process-simulation, refinery-context and refinery-stream cohorts separate unless a scientifically justified transfer-learning design is explicitly documented.

## 10. Interpretation rule

The pipeline provides reproducible source inventory, structural staging and selected arithmetic checks. It does not convert heterogeneous public datasets into one physically comparable population. Any paper or report must describe the exact subset, source origin, extraction coverage, unit verification, target construction and validation split actually used.
