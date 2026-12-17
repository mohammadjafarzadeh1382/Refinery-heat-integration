# First-level dataset-directory documentation coverage — reconciled 2026-12-17

## Snapshot and method

This is a refreshed recursive Git-tree inventory of every first-level directory immediately under datasets/, taken from main at commit `3653e2a60c1f3bc7cde15f83af1916fae3bc6aa1`. The Git tree contains **1,228 tracked files** and **224 directory entries**; datasets/ contains **47 first-level directories**.

For each dataset directory, the inventory records tracked file count and bytes, presence of a root-level README.md, review/QA-named artifacts, data-like file count, formats, and a coverage class. Review artifacts are files whose names contain QA, REVIEW, or VALIDATION-REPORT and whose extension is Markdown or JSON. Data-like formats counted are CSV, JSON, XLS/XLSX, PDF, ZIP, ACCDB, DAT, GZ, Parquet, SQLite and DB. This is a directory-presence scan, not a scientific assessment.

## Coverage totals

| Coverage class | Folders | Meaning |
|---|---:|---|
| HAS_REVIEW_OR_QA_ARTIFACT | 28 | At least one matching review/QA-named artifact exists |
| README_ONLY | 16 | Root README exists; no matching review/QA artifact was detected |
| NO_REVIEW_ARTIFACT | 2 | No root README or matching review/QA artifact was detected |
| NAVIGATION_ALIAS | 1 | Navigation-only alias; not a separate dataset |
| **Total** | **47** | All first-level dataset directories on the snapshot commit |

## Reconciliation against the prior inventory

The earlier 43-row CSV omitted four directories that already existed in the repository: INA-MOL-Rijeka-2025, Japan-four-refineries-2022, Polish-CDU-26-exchanger-fouling-2018 and open-industrial-historian. The first three already had QA packages; the historian source register already had a README and acquisition register.

The uppercase EU28-Industrial-Waste-Heat folder is a navigation alias for the canonical EU28-industrial-waste-heat-2020 folder. It is not a second dataset.

The current scan includes the QA package under independent-historian-validation. That package audits protocol and intake schemas only; raw historian data remain unavailable.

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

- `datasets/industrial-case-studies`
- `datasets/recovered-public`

These are filename/presence flags only. A directory can contain other useful documents even if no QA/review-named artifact is detected.

## Interpretation cautions

1. A review artifact's presence is not a PASS and does not prove that every file under its parent directory was reviewed.
2. Directory count is not dataset count: containers, aliases, collections, normalized stores and supporting archives remain separate.
3. Related publications and reused plant campaigns must continue to be deduplicated by evidence lineage, not folder count.
4. Raw historian, published transcription, derived, simulated, laboratory and synthetic records remain separate evidence classes.
5. The inventory does not imply that missing proprietary data have been acquired or that independent industrial validation is complete.

## Machine-readable detail

See FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv for all 47 directories and the current file/byte counts, artifact paths, data-like counts and formats.

**Status:** FIRST-LEVEL DIRECTORY COVERAGE RECONCILED AGAINST THE CURRENT MAIN TREE; SCIENTIFIC SOURCE REVIEWS, RAW-DATA ACQUISITION AND MASTER-REGISTER RECONCILIATION REMAIN OPEN.


## Automated verification
- Repository inventory and first-level dataset coverage CI: run 50087894072 — SUCCESS.
- Master dataset register integrity CI: run 50087894041 — SUCCESS.
