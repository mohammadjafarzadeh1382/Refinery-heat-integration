# Quality and normalization staging

This directory contains a **provenance-preserving source-cell staging layer**, its inventory, extraction coverage, shard manifest, and selected arithmetic QA. It is not a single physically harmonized engineering dataset.

## Read this first

1. [Pipeline methods, source classes and limitations](PIPELINE-METHODS-AND-LIMITATIONS.md)
2. [Staging data dictionary](STAGING-DATA-DICTIONARY.md)
3. [Generated QA report](REPORT.md)
4. [Workbook sampling coverage](STAGING-SAMPLING-COVERAGE-REPORT.md)
5. [Shard integrity audit](SHARD-INTEGRITY-AUDIT.md)
6. [Energy-balance exceptions and applicability](ENERGY-BALANCE-EXCEPTIONS-REVIEW.md)
7. [Canonical metadata contract](../../../research-management/CANONICAL-DATASET-SCHEMA-AND-INTEGRATION-v1.md)

## Snapshot at 2026-12-17

- 16,705,742 source-cell records in 17 manifest-listed gzip CSV shards.
- Each staging row represents one nonempty source cell, not a process observation.
- Inventory: 88 sheets/tables across six source classes; 185,516 nonempty source-table rows as reported by the inventory roll-up.
- 84 workbook sheets; 21 are incomplete due to deterministic per-sheet extraction caps.
- At least 201,579 nonempty workbook cells are omitted from the bounded staging layer.
- 223 refinery-stream rows have a separate Cp·ΔT arithmetic screen: 207 pass, 10 review, 2 fail, 4 not testable.
- The legacy combined gzip file is not included in the authoritative manifest and must not silently replace the 17 shards.

## Reproduction

```bash
python scripts/profile_normalize_and_validate_datasets.py
python scripts/audit_normalized_observation_shards.py
python scripts/validate_staging_sampling_coverage.py
python scripts/validate_refinery_stream_energy_balance_audit.py
python scripts/validate_canonical_integration_contract.py
```

The canonical integration workflow runs the four validation scripts. A structural/integrity pass does not imply engineering validity, model eligibility or redistribution permission.
