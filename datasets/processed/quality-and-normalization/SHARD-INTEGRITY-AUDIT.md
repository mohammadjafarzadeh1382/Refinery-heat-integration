# Normalized shard integrity audit — 2026-12-17

## Scope
This audit verifies the existing 17 gzip CSV shards against `normalized-observations-manifest.json`. It does not claim that the values are physically harmonized or suitable for a single model.

## Checks implemented
- Every manifest shard exists.
- Compressed byte size matches the manifest.
- SHA-256 matches the manifest.
- Shard index ranges are contiguous and non-overlapping.
- Gzip streams decompress successfully.
- CSV headers match the manifest's nine-column schema.
- Every data row has the expected number of columns.
- Per-shard and total row counts match the manifest.

## Important artifact distinction
The repository also contains `normalized-observations-long.csv.gz`, a 42 MB combined artifact that is not listed in the 17-shard manifest. It is therefore treated as a legacy/unmanifested artifact until equivalence with the authoritative shards is established. It must not silently replace the manifest-backed shards.

## Scientific limitation
Integrity verification proves byte-level preservation and structural readability only. It does not validate engineering units, variable meaning, timestamp semantics, source rights, or measured-versus-derived provenance.

## Reproduction
Run:
```bash
python scripts/audit_normalized_observation_shards.py
```
