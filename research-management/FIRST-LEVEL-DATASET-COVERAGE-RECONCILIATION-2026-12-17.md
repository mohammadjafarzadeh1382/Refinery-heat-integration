# First-level dataset-directory coverage reconciliation

**Date:** 2026-12-17  
**Repository:** `Japharzadeh/Refinery-heat-integration`  
**Branch:** `main`  
**Snapshot commit:** `52827bdaef92c8988b9b388a969bcdf01b6bc762`

## Finding

The earlier first-level coverage CSV contained 43 rows. A direct comparison against the recursive Git tree found 47 first-level directories under `datasets/`. Four existing directories were omitted from the CSV:

| Omitted directory | Existing contents verified | Coverage result |
|---|---|---|
| `INA-MOL-Rijeka-2025` | README, source-evidence.csv, validator, QA-REPORT.md | HAS_REVIEW_OR_QA_ARTIFACT |
| `Japan-four-refineries-2022` | README, source-evidence.csv, validator, QA-REPORT.md | HAS_REVIEW_OR_QA_ARTIFACT |
| `Polish-CDU-26-exchanger-fouling-2018` | README, source-evidence.csv, validator, QA-REPORT.md | HAS_REVIEW_OR_QA_ARTIFACT |
| `open-industrial-historian` | README and ACQUISITION-REGISTER.csv | README_ONLY |

The first three directories were not newly created by this reconciliation; their QA packages already existed. Their omission was an inventory coverage defect.

## Alias correction

`datasets/EU28-Industrial-Waste-Heat/` contains only a README and points to the canonical `datasets/EU28-industrial-waste-heat-2020/` folder. The canonical folder holds the original workbook, processed exports and QA. The alias is therefore classified as `NAVIGATION_ALIAS`, not a second dataset and not an independent evidence family.

## Refreshed tree totals

- Recursive Git tree files: 1228
- Recursive Git tree directory entries: 224
- First-level `datasets/` directories: 47
- Coverage classes: HAS_REVIEW_OR_QA_ARTIFACT=28; NAVIGATION_ALIAS=1; NO_REVIEW_ARTIFACT=2; README_ONLY=16

The CSV was regenerated for every first-level directory from this snapshot. It also updates file counts, byte totals, data-like formats and matching review-artifact paths for existing folders. The review-artifact scan now includes nested QA/review artifacts that were added after the earlier inventory, including the expanded `industrial-refinery-fouling` and `open-data-2022-plus` dossiers.

## Controls added

- `scripts/validate_dataset_directory_coverage.py` checks that the coverage CSV represents every first-level directory exactly once, verifies root README flags and review-artifact paths, and enforces the EU28 alias/canonical-folder rule.
- `.github/workflows/validate-repository-inventory.yml` now runs this coverage check alongside the historical repository-inventory integrity check.

## Follow-up audit: independent Historian validation package

- Added a root QA report, deterministic validator and five companion header-only schemas for tag dictionary, event log, lab assay, property basis and file manifest.
- Clarified that REF-X's 22-channel count is five flow plus seventeen temperature indicators, while Figure 15 shows only ten plotted inlet series.
- The 1,240-day REF-X panel and 61,170-row Rijeka panel remain unavailable; no raw data or author permission was received.
- Dedicated CI validates package structure only, not industrial model performance.

## Scientific boundary

This reconciliation validates directory coverage and metadata consistency only. It does not mark the 47 folders as 47 independent datasets, does not certify scientific validity, and does not convert published evidence into raw Historian data. Raw historian acquisition and independent industrial validation remain open.


## Automated verification
- Repository inventory and first-level dataset coverage CI: run 50087894072 — SUCCESS.
- Master dataset register integrity CI: run 50087894041 — SUCCESS.
