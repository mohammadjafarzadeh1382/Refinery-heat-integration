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

**22 original binary files** are committed in the repository, totalling **163,089,034 bytes**. The latest acquisition manifest has 25 source attempts: 22 succeeded and three failed (HTTP 403, HTTP 522 and HTTP 401). Every successful file has HTTP status 200, observed byte size and SHA-256 recorded in `ACQUISITION-MANIFEST.csv`.

- EPA: 15 files — Component 1 ACCDB; three Component 2 ZIP packages; and eleven docket memorandum PDFs for Components 1–4.
- Refinery publications: six PDFs — Preem LYR 2013 report, Preem HCU 2015 thesis, Swedish refinery 2020 article, refinery fouling 2020 article, Rijeka 2025 article and Suez ADU 2023 article.
- Ancillary laboratory: one TUM continuous-distillation ZIP, explicitly not a refinery dataset.

The three unsuccessful source downloads in the latest run are the Imperial College 2020 REF-X PhD thesis PDF (HTTP 522), the 2022 Taylor & Francis dynamic-fouling article PDF (HTTP 403), and the Mendeley EU28 industrial process/waste-heat XLSX (HTTP 401 from the API download endpoint; OAuth authorization required). Both remain linked in the source index and were not falsely marked as archived. The publisher's Table 3 CSV control was recorded but a stable direct download URL was not retrieved; Table 4 is shown as an HTML table. The 1,240-day data series is not included in the thesis PDF or article as a downloadable raw file.

The full 569.78 MB Component 2 all-pollutants ACCDB and 220.07 MB HAP-only ACCDB exceed the GitHub single-file limit used for this archive; their official URLs remain in the source index.


Latest workflow verification: run [49498241712](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49498241712) completed successfully and pushed commit `950439c`. The current Git tree was checked after the push: 22 original binaries, 163,089,034 bytes. The EU28 XLSX is not included; its public metadata page confirms CC BY 4.0, but its API transfer returned HTTP 401. See `datasets/FINAL-ACQUISITION-RESULT-2026-12-15.md` for the overall completion boundary.


## Additional source dossiers — 17 December 2026

Seven additional industrial time-series sources are catalogued under `datasets/open-industrial-historian/`. No new binaries were downloaded in that update. Upstream availability, redistribution permission and local acquisition are separate states. The TUM continuous-distillation ZIP remains stored once in `Ancillary-lab-data/TUM-continuous-distillation-2025/` and was not downloaded again. The verified binary inventory above is unchanged.
