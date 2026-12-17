# First-level dataset-directory documentation coverage — 2026-12-17

## Snapshot and interpretation

This scan evaluates the 43 first-level directories immediately under datasets/ at commit 67cfd02ab8a79393823fc417233266526c2d178b. It records whether a README and one or more review/QA-named artifacts exist anywhere below each directory. It does not evaluate the correctness, completeness or scientific suitability of those documents or data. A presence flag is not a pass, and a README is not a completed QA review.

## Coverage totals

| Coverage class | Folders | Meaning |
|---|---:|---|
| HAS_REVIEW_OR_QA_ARTIFACT | 21 | At least one file name matched the review/QA filename rules |
| README_ONLY | 18 | README present, no matching review/QA filename detected |
| NO_REVIEW_ARTIFACT | 4 | No README and no matching review/QA filename detected |
| **Total** | **43** | All first-level dataset directories |

## Interpretation cautions

1. Some directories are containers or cross-cutting stores (for example normalized, processed, raw-public-binaries, open-data collections) rather than one canonical dataset. They must not be forced into the same unit of review.
2. A review file may sit in a nested subfolder; this scan recursively detects matching filenames but does not judge whether its scope covers every file in the parent directory.
3. Some folders contain multiple independent source datasets while others are aliases, versioned records or supporting material. Directory count is not dataset count.
4. The classifier is intentionally conservative and filename-based. A source may be reviewed under a differently named document and still appear as no artifact; that is a follow-up check, not proof of no work.
5. No file was moved, renamed, deleted or modified by this scan.

## Highest-priority follow-up groups

README-only directories:
- datasets/EU28-Industrial-Waste-Heat (1 files; 0 data-like files)
- datasets/industrial-refinery-fouling (23 files; 10 data-like files)
- datasets/normalized (16 files; 10 data-like files)
- datasets/PINCHCO-Case-24-Crude-Fractionation (4 files; 3 data-like files)
- datasets/Preem-LYR-2013 (2 files; 1 data-like files)
- datasets/Preem-LYR-HCU-2015-transcription (4 files; 2 data-like files)
- datasets/raw-public-binaries (24 files; 23 data-like files)
- datasets/refinery-fouling-2025 (8 files; 5 data-like files)
- datasets/Refinery-Fouling-Time-Series (1 files; 0 data-like files)
- datasets/refinery-preheat-train-2020 (4 files; 2 data-like files)
- datasets/refinery-preheat-train-dynamic-model-2022 (5 files; 0 data-like files)
- datasets/Shiraz-refinery-distillation-2016 (4 files; 3 data-like files)
- datasets/Suez-refinery-ADU-2023 (5 files; 3 data-like files)
- datasets/Swedish-refinery-2020 (7 files; 5 data-like files)
- datasets/Swedish-Refinery-212-Streams (1 files; 0 data-like files)
- datasets/Zawia-refinery-2026 (5 files; 3 data-like files)
- datasets/Zawiya-refinery-CDU-2022-Rahouma (4 files; 3 data-like files)
- datasets/Zawiya-refinery-CDU-2026 (3 files; 2 data-like files)

Directories without a README or matching review/QA artifact:
- datasets/independent-historian-validation (8 files; 3 data-like files)
- datasets/industrial-case-studies (2 files; 0 data-like files)
- datasets/processed (25 files; 24 data-like files)
- datasets/recovered-public (3 files; 3 data-like files)

## Machine-readable detail

See FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv for all 43 rows, including tracked file counts, tracked bytes, data-like file counts, formats and matching review-artifact paths.

**Status:** DIRECTORY DOCUMENTATION COVERAGE INVENTORY COMPLETE; SCIENTIFIC SOURCE REVIEWS AND MASTER REGISTER RECONCILIATION REMAIN OPEN.
