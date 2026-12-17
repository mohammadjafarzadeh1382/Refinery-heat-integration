# QA report — multi-source profiling and normalization staging

**Audit date:** 2026-12-17  
**Scope:** source-cell staging pipeline, workbook sampling, shard integrity and selected refinery-stream energy-balance screen.

## Structural and provenance boundary
- The long-form staging rows represent nonempty source cells with file/sheet/row/column provenance; they are not process-observation counts.
- Workbook extraction is bounded: at most 5,000 nonempty cells per sheet and 200 cells per sheet for XLSX members in CoBra ZIPs; CSV sources are exported in full.
- Sampling is deterministic row-major, not random. Incomplete sheets must not be treated as full transcriptions.
- Units are inferred only from explicit headers; no unit conversion is guessed.
- Non-refinery heat-pump, CO2, laboratory and refinery-context sources remain separate.

## Reported source profile
The existing REPORT.md records 36 fouling-experiment sheets, one heat-exchanger experiment, two heat-pump experiment sheets, three process-dynamic experiment tables, 45 refinery-context sheets and one 223-row refinery-stream source table.

## Refinery-stream balance screen
- Rows: 223.
- Pass ≤1%: 207.
- Review 1–5%: 10.
- Fail >5%: 2.
- Not testable: 4.
- Source duties are not overwritten; discrepancies and calculated comparisons are kept separately.

## Integrity
The shard audit documents 17 manifest-listed gzip shards with size/hash/schema/row-count checks and identifies an additional combined gzip file not listed in the manifest. That legacy combined artifact must not replace the authoritative shards until equivalence is proven. Previous CI success applies only to the recorded run and commit, not automatically to later changes.

## Disposition
**ACCEPTED** as reproducible profiling/staging and integrity package.  
**NOT ACCEPTED** as a fully physically harmonized engineering dataset or a single-model training matrix without source-specific unit, time, sensor and boundary validation.
