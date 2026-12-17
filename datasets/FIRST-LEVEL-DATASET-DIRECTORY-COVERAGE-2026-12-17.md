# First-level dataset-directory documentation coverage — reconciled 2026-12-17

## Snapshot and method

This is a refreshed recursive Git-tree inventory of every first-level directory immediately under `datasets/`, taken from `main` at commit `52827bdaef92c8988b9b388a969bcdf01b6bc762`. The Git tree contains **1,219 tracked files** and **223 directory entries**; `datasets/` contains **47 first-level directories**.

For each dataset directory, the inventory records tracked file count and bytes, presence of a root-level `README.md`, review/QA-named artifacts, data-like file count, formats, and a coverage class. Review artifacts are files whose names contain `QA`, `REVIEW`, or `VALIDATION-REPORT` and whose extension is Markdown or JSON. Data-like formats counted are CSV, JSON, XLS/XLSX, PDF, ZIP, ACCDB, DAT, GZ, Parquet, SQLite and DB. This is a directory-presence scan, not a scientific assessment.

## Coverage totals

| Coverage class | Folders | Meaning |
|---|---:|---|
| HAS_REVIEW_OR_QA_ARTIFACT | 27 | At least one matching review/QA-named artifact exists |
| README_ONLY | 16 | Root README exists; no matching review/QA artifact was detected |
| NO_REVIEW_ARTIFACT | 3 | No root README or matching review/QA artifact was detected |
| NAVIGATION_ALIAS | 1 | Navigation-only alias; not a separate dataset |
| **Total** | **47** | All first-level dataset directories on the snapshot commit |

## Reconciliation against the prior inventory

The previous CSV contained 43 rows and omitted four directories that existed in the repository:
- `datasets/INA-MOL-Rijeka-2025` — already contains README, source-evidence CSV, validator and QA report.
- `datasets/Japan-four-refineries-2022` — already contains README, source-evidence CSV, validator and QA report.
- `datasets/Polish-CDU-26-exchanger-fouling-2018` — already contains README, source-evidence CSV, validator and QA report.
- `datasets/open-industrial-historian` — contains README and acquisition register, but no named QA/review artifact.

The prior scan also treated `datasets/EU28-Industrial-Waste-Heat/` as README_ONLY. Its README identifies it as a navigation alias for `datasets/EU28-industrial-waste-heat-2020/`; it is now classified as NAVIGATION_ALIAS and must not be counted as a separate source.

The refreshed scan also detects review artifacts added since the earlier snapshot, including nested QA reports under `industrial-refinery-fouling`, additional audits under `open-data-2022-plus`, and the newer Case 23/24 validation reports. The CSV has been rebuilt from the current Git tree rather than patched with four rows.

## README-only directories requiring scientific-scope review

- `datasets/normalized`
- `datasets/open-industrial-historian`
- `datasets/Preem-LYR-2013`
- `datasets/Preem-LYR-HCU-2015-transcription`
- `datasets/raw-public-binaries`
- `datasets/refinery-fouling-2025`
- `datasets/Refinery-Fouling-Time-Series`
- `datasets/refinery-preheat-train-2020`
- `datasets/refinery-preheat-train-dynamic-model-2022`
- `datasets/Shiraz-refinery-distillation-2016`
- `datasets/Suez-refinery-ADU-2023`
- `datasets/Swedish-refinery-2020`
- `datasets/Swedish-Refinery-212-Streams`
- `datasets/Zawia-refinery-2026`
- `datasets/Zawiya-refinery-CDU-2022-Rahouma`
- `datasets/Zawiya-refinery-CDU-2026`

## Directories without a root README or matching review/QA artifact

- `datasets/independent-historian-validation`
- `datasets/industrial-case-studies`
- `datasets/recovered-public`

These classifications are filename/presence flags only. In particular, `independent-historian-validation` contains a protocol and status/schema documents even though it has no root README or matching QA/review-named file. It requires a substantive protocol audit, not an assumption that no documentation exists.

## Interpretation cautions

1. A review artifact's presence is not a PASS and does not prove that every file under its parent directory was reviewed.
2. Directory count is not dataset count: containers, aliases, collections, normalized stores and supporting archives remain separate.
3. Related publications and reused plant campaigns must continue to be deduplicated by evidence lineage, not folder count.
4. Raw historian, published transcription, derived, simulated, laboratory and synthetic records remain separate evidence classes.
5. The inventory does not imply that missing proprietary data have been acquired or that independent industrial validation is complete.

## Machine-readable detail

See `FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv` for all 47 directories and the current file/byte counts, artifact paths, data-like counts and formats.

**Status:** FIRST-LEVEL DIRECTORY COVERAGE RECONCILED AGAINST THE CURRENT MAIN TREE; SCIENTIFIC SOURCE REVIEWS, RAW-DATA ACQUISITION AND MASTER-REGISTER RECONCILIATION REMAIN OPEN.
