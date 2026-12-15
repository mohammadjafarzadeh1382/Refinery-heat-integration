# Raw public research source binaries

This directory contains original public source files that have been downloaded and signature-checked by the repository's GitHub Actions workflow.

- The original bytes are preserved; no PDF, ZIP, ACCDB or source spreadsheet is edited.
- `ACQUISITION-MANIFEST.csv` records the exact source URL, observed byte count, SHA-256 digest, HTTP status, reuse statement and download outcome for each attempt.
- `failed` or `skipped` entries are not represented as acquired.
- Files with individual size above 99 MB are not committed because of GitHub's single-file limit.
- No confidential business information (CBI), private refinery historian exports, or author-only source datasets are fetched.
- CC BY-NC-ND materials are kept unchanged and are for non-commercial research preservation only; do not make derivatives or redistribute them outside the licence terms.
- The TUM continuous-distillation mini-plant archive is laboratory data for ancillary pipeline testing, not refinery plant data.

The workflow runs once after its initial setup commit. It writes verified original binaries and the manifest back to the main branch. Review each dataset's own README and licence before reuse.

## Verified archive inventory — 15 December 2026

**22 original binary files** are committed in the repository, totalling **163,089,033 bytes**. The acquisition manifest has 24 source attempts: 22 succeeded and two failed. Every successful file has HTTP status 200, observed byte size and SHA-256 recorded in `ACQUISITION-MANIFEST.csv`.

- EPA: 15 files — Component 1 ACCDB; three Component 2 ZIP packages; and eleven docket memorandum PDFs for Components 1–4.
- Refinery publications: six PDFs — Preem LYR 2013 report, Preem HCU 2015 thesis, Swedish refinery 2020 article, refinery fouling 2020 article, Rijeka 2025 article and Suez ADU 2023 article.
- Ancillary laboratory: one TUM continuous-distillation ZIP, explicitly not a refinery dataset.

The two unsuccessful primary-source downloads are the Imperial College 2020 REF-X PhD thesis PDF (repository/CDN rate-limit or server error) and the 2022 Taylor & Francis dynamic-fouling article PDF (HTTP 403). Both remain linked in the source index and were not falsely marked as archived. The publisher's Table 3 CSV control was recorded but a stable direct download URL was not retrieved; Table 4 is shown as an HTML table. The 1,240-day data series is not included in the thesis PDF or article as a downloadable raw file.

The full 569.78 MB Component 2 all-pollutants ACCDB and 220.07 MB HAP-only ACCDB exceed the GitHub single-file limit used for this archive; their official URLs remain in the source index.
