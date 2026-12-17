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


## Staging documentation and validation snapshot — 2026-12-17

The source-cell staging directory now has a user-facing README, detailed extraction/methodology and limitation report, and a nine-field staging data dictionary. The main repository README and master dataset register link and identify this output as `REPO-WIDE-SOURCE-CELL-STAGING-2026-12-17`.

The inventory reports 88 sheets/tables across six configured classes (185,516 source-table data rows; 1,950 summed columns). These are inventory counts, not unique process observations. The long-form staging layer has 16,705,742 source-cell records in 17 manifest-listed gzip shards. Workbook extraction is bounded: 84 sheets profiled, 21 incomplete and at least 201,579 nonempty cells omitted. The 42 MB legacy combined gzip artifact is not manifest-backed and remains non-authoritative.

The separate 223-row stream arithmetic screen remains 207 pass, 10 review, 2 fail and 4 not-testable. A pass is not independent plant validation.

IndustryForge record 23158813 archive audit run 50074973482 completed successfully: 30 checksum checks, 23 Parquet files, 4,488 facility-master rows and 117 refinery-sector/route rows across 24 countries. The embedded documentation build mismatch and Concawe rights limitation are recorded in the dataset QA report. No plant identity/coordinates are exported in the country-level refinery aggregate summary.

**Integration decision unchanged:** metadata/provenance integration only. No universal row-level merge or direct model-training approval is granted to the mixed staging table.


The canonical workflow passed in run 50075442783 (completed/success). All steps passed: metadata contract and matrix validation, 17-shard SHA/gzip/CSV audit, 84-sheet/21-incomplete/201,579-omission sampling audit, and the 223-row energy-balance exception validator. The IndustryForge archive workflow passed in run 50075562206 (completed/success). QA reports now link to these runs and explicitly limit the interpretation to structural and arithmetic reproducibility.

Final documentation-triggered verification: canonical workflow run 50075816496 completed with conclusion=success after the QA notes and reports were committed. The underlying data/validation inputs were unchanged after the earlier successful full run 50075442783; the latest run confirms the final documentation snapshot still passes all checks.
