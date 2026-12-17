# Canonical integration status — 2026-12-17

## Completed in this stage
- Repository tree inspected: 1,121 tracked files at inspected tree snapshot.
- Existing schema, profiling script, staging report, dataset summary and manifest reviewed.
- Existing long-form staging table retained unchanged: 16,705,742 records in 17 compressed shards, with SHA-256 hashes in its manifest.
- New v1 canonical metadata contract added.
- New fouling-source integration matrix added for INA/Rijeka, Brazil, Japan, Esfahan, Normandy/Grandpuits and REF-X.
- Deterministic validator and path-filtered GitHub Actions workflow added.

## Critical distinction
The current long-form staging output preserves source coordinates and raw cell values. It does not by itself harmonize physical variables, establish all units, identify common exchanger/time keys, or certify that all records are plant measurements. No universal row-level fouling dataset has been created in this stage.

## Gate result before new CI
All six fouling source families in the matrix remain ineligible for one common fouling time-series cohort until the individual blockers are resolved. This is intentional, not a failed acquisition: several sources have only published summaries or article-reported record counts in the repository.

## Next technical steps
1. Run the new CI validator and inspect its completed result.
2. Audit the existing 16.7M-cell staging shards against the source manifest and per-source inventory without rewriting them.
3. Add per-source adapters only for datasets with accessible row-level files and compatible physical definitions.
4. Design separate cohorts for measured refinery time series, laboratory experiments, published steady-state case studies and synthetic process data.
5. Perform chronological and held-out-exchanger/site validation only after cohort eligibility is established.
