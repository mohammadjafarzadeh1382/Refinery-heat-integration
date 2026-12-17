# Repository tree and file inventory — 2026-12-17

## Snapshot boundary

This is an immutable inventory of the Git tree at commit 1e02fc5eb1a95487da5a1ea6168130c62412bb06 on branch main, taken on 2026-12-17 before the inventory commit. It describes tracked Git blobs and tree entries only. It does not describe untracked working files, external attachments, repository storage overhead, or compressed clone size.

The recursive Git tree response was complete (truncated = false). No source file was opened, rewritten, renamed, or deleted to create this inventory.

## Verified counts

| Measure | Result |
|---|---:|
| Tracked files (blobs) | 1062 |
| Directory entries (trees; implicit root excluded) | 210 |
| Total tracked file bytes | 511536369 |
| Total tracked size | 487.84 MiB |
| First-level directories under datasets/ | 43 |
| Files under datasets/ | 963 |
| Exact duplicate-content groups by Git blob SHA | 3 |

A matching Git blob SHA means byte-identical file contents. It does not by itself establish that the paths are semantically redundant: copies may represent intentional aliases, upstream-version snapshots, or duplicate exports. No duplicate was removed.

## File content classification

| Classification | Files | Rule |
|---|---:|---|
| Recognized text formats | 885 | .csv, .md, .r, .json, .py, .yml, .gms, .txt, .java, .sha256, .m, .bib, .xml |
| Recognized binary formats | 72 | .gz, .zip, .accdb, .pdf, .xlsx |
| Ambiguous / extension alone insufficient | 105 | .dat files; require byte-level signature inspection |

This is a conservative extension-based classification, not a byte-level MIME inspection. The .dat files remain ambiguous rather than being incorrectly forced into text or binary.

## Files by extension

| Extension | Files | Bytes | MiB |
|---|---:|---:|---:|
| .gz | 18 | 205095260 | 195.59 |
| .zip | 10 | 141527891 | 134.97 |
| .accdb | 1 | 59506688 | 56.75 |
| .csv | 462 | 55744038 | 53.16 |
| .pdf | 18 | 39536548 | 37.70 |
| .xlsx | 25 | 4354267 | 4.15 |
| .md | 243 | 1720936 | 1.64 |
| .r | 13 | 1534754 | 1.46 |
| .json | 36 | 885733 | 0.84 |
| .dat | 105 | 573701 | 0.55 |
| .py | 44 | 566503 | 0.54 |
| .gms | 18 | 352284 | 0.34 |
| .yml | 31 | 67861 | 0.06 |
| .txt | 32 | 55569 | 0.05 |
| .java | 1 | 5012 | 0.00 |
| .sha256 | 1 | 3784 | 0.00 |
| .m | 1 | 2044 | 0.00 |
| .bib | 2 | 1836 | 0.00 |
| .xml | 1 | 1660 | 0.00 |

## Files by top-level path

| Top-level path | Files | Bytes | MiB |
|---|---:|---:|---:|
| datasets | 963 | 510684785 | 487.03 |
| research-management | 19 | 279271 | 0.27 |
| literature | 16 | 224955 | 0.21 |
| scripts | 11 | 137353 | 0.13 |
| [root] | 6 | 95815 | 0.09 |
| .github | 31 | 67861 | 0.06 |
| requests | 13 | 38524 | 0.04 |
| data-processing | 1 | 3504 | 0.00 |
| documentation | 1 | 3307 | 0.00 |
| simulation | 1 | 994 | 0.00 |

## Largest 20 tracked files

| Path | Bytes | MiB |
|---|---:|---:|
| datasets/raw-public-binaries/EPA/Component-1/non-cbi-component1.accdb | 59506688 | 56.75 |
| datasets/processed/quality-and-normalization/normalized-observations-long.csv.gz | 42243489 | 40.29 |
| datasets/open-data-2022-plus/raw/18142127/refinery cost.zip | 33619878 | 32.06 |
| datasets/raw-public-binaries/EPA/Component-2/non-cbi-all-pollutants.zip | 33427290 | 31.88 |
| datasets/raw-public-binaries/EPA/Component-2/hem-input-files.zip | 22115284 | 21.09 |
| datasets/open-data-2022-plus/raw/15862451/CoBra20250217.zip | 17151845 | 16.36 |
| datasets/open-data-2022-plus/validation/18755474/temperature-observations.csv | 14639277 | 13.96 |
| datasets/continuous-distillation-miniplant-2025/validation/time-interval-audit.csv | 13427037 | 12.81 |
| datasets/open-data-2022-plus/raw/15862451/CoBra20241125.zip | 11886930 | 11.34 |
| datasets/open-data-2022-plus/raw/15862451/CoBra20250218.zip | 11778782 | 11.23 |
| datasets/processed/quality-and-normalization/normalized-observations-long-part-008.csv.gz | 9984742 | 9.52 |
| datasets/processed/quality-and-normalization/normalized-observations-long-part-011.csv.gz | 9977319 | 9.52 |
| datasets/processed/quality-and-normalization/normalized-observations-long-part-010.csv.gz | 9975145 | 9.51 |
| datasets/processed/quality-and-normalization/normalized-observations-long-part-009.csv.gz | 9962663 | 9.50 |
| datasets/processed/quality-and-normalization/normalized-observations-long-part-002.csv.gz | 9952790 | 9.49 |
| datasets/processed/quality-and-normalization/normalized-observations-long-part-003.csv.gz | 9941117 | 9.48 |
| datasets/processed/quality-and-normalization/normalized-observations-long-part-005.csv.gz | 9925651 | 9.47 |
| datasets/processed/quality-and-normalization/normalized-observations-long-part-016.csv.gz | 9921147 | 9.46 |
| datasets/processed/quality-and-normalization/normalized-observations-long-part-004.csv.gz | 9920995 | 9.46 |
| datasets/processed/quality-and-normalization/normalized-observations-long-part-015.csv.gz | 9895711 | 9.44 |

## Exact duplicate-content groups

### DUP-001

- Blob SHA: 0d67dbf6805203ba2d3939ecbbbe9134bced19e9
- datasets/open-data-2022-plus/raw/14059681/Real-world examples.xlsx
- datasets/open-data-2022-plus/raw/18142145/Real-world examples.xlsx
- Disposition: preserve pending contextual review; no destructive deduplication performed.

### DUP-002

- Blob SHA: f04e1a6fe6add34ef976d93b1039539d1a9fec15
- datasets/open-data-2022-plus/validation/18142145/Figure_3_Figure_3q.csv
- datasets/open-data-2022-plus/validation/18142145/Figure_3_Figure_3s.csv
- Disposition: preserve pending contextual review; no destructive deduplication performed.

### DUP-003

- Blob SHA: cec9466110904e8b29c7be0271f3527d39a0b55e
- datasets/recovered-public/manifest.csv
- datasets/recovered-public/RECOVERY-MANIFEST.csv
- Disposition: preserve pending contextual review; no destructive deduplication performed.

## Files produced with this snapshot

- REPOSITORY-FILE-INVENTORY-2026-12-17.csv — one row per tracked file: bytes, Git blob SHA, extension, top-level path, conservative content-kind classification, duplicate-group ID.
- REPOSITORY-DIRECTORY-INVENTORY-2026-12-17.csv — one row per tracked directory, with recursive descendant counts and bytes, and immediate child counts.
- REPOSITORY-INVENTORY-SUMMARY-2026-12-17.json — machine-readable totals and summaries.
- scripts/validate_repository_inventory.py — validates the internal consistency of this snapshot.
- .github/workflows/validate-repository-inventory.yml — read-only CI validation for these inventory artifacts.

## Interpretation and limitations

1. The inventory is a reproducible snapshot of the exact source commit named above; it does not automatically include files committed afterward.
2. Directory totals are recursive and include nested children under each ancestor. They must not be summed across directories.
3. Bytes are tracked file-content sizes reported by Git tree objects, not total GitHub storage usage.
4. The .dat extension is ambiguous. A future content-level format inspection must be non-destructive and record detected signatures separately.
5. Duplicate groups require source-lineage and path-purpose review before rename or consolidation.
6. This is a structural audit, not a scientific suitability audit of every file or dataset. Scientific eligibility remains governed by source-specific QA and the master dataset register.
