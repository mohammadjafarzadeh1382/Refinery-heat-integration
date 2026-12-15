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
