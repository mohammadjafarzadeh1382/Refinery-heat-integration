# Data processing workflow

## Implemented validation entry point

The canonical stream-table QA script is implemented at `datasets/normalized/validate_normalized_streams.py`. It reads `datasets/normalized/core-streams-canonical-v1.csv` and writes a separate generated audit; it does not overwrite source or canonical data.

Run from the repository root:

```bash
python datasets/normalized/validate_normalized_streams.py
```

Optional explicit paths and triage tolerance:

```bash
python datasets/normalized/validate_normalized_streams.py --input datasets/normalized/core-streams-canonical-v1.csv --output datasets/normalized/validation-generated.csv --rounding-tolerance-percent 0.1
```

The script distinguishes independently source-reported CP and duty from derived values, excludes phase-change services from sensible-heat checks, and reports missing required fields. The 0.1% threshold is a triage threshold, not a universal measurement-uncertainty criterion. Review `datasets/normalized/unit-normalization-and-validation.md` before interpreting the output.

## Required workflow for new source data

1. Obtain the source file from its official publisher/landing page or authorized data owner.
2. Record access date, licence, source URL, provider, original filename, byte size and SHA-256 checksum.
3. Preserve the source file unchanged in `raw/` only if redistribution is allowed. If redistribution is not allowed, store provenance and a permitted access reference instead.
4. Extract tables with page and table references; retain original labels and units.
5. Save verbatim transcription to `interim/`.
6. Normalize units and field names in a separate processing step. Never overwrite source values.
7. Run energy-balance, range, missing-value, duplicate-ID, dimensional and unit checks.
8. Save processed data and a machine-readable validation report in a separate output directory.
9. Keep measured, reported, estimated, calculated, reconciled, imputed and simulated values distinguishable through explicit provenance fields.
10. Require a second-person review for manual transcription of high-impact values and record reviewer, date and source location.

## Important limits

- A mathematical identity is not independent validation when one operand was calculated from the others.
- Do not infer missing mCp, utility loads, pressure drops, compositions or time-series rows.
- Do not force a stream balance by silently changing a source value.
- A failed balance is a review flag, not proof that the duty is wrong.
- Do not merge laboratory, synthetic, literature-benchmark and refinery-historian records into a single validation population.

## Planned extensions

The following broader workflow components are not yet represented as a complete automated pipeline and must not be described as implemented until their code and tests are committed:
- source-specific extraction and parsing for all benchmark families;
- unit-aware normalization with explicit original-unit retention;
- duplicate and cross-source lineage resolution;
- independent second-review workflow for transcribed tables;
- time-series cadence, sensor-gap, timestamp and event validation;
- uncertainty propagation and source-precision-aware acceptance criteria;
- HEN/fouling model validation against independent plant data.

Earlier proposed script names such as `extract_case24.py`, `extract_case23.py`, `normalize_units.py` and `generate_validation_report.py` remain planned unless a committed implementation is added.
