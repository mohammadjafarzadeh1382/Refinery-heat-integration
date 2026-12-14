# Data processing workflow

1. Obtain the source file from its official publisher/landing page.
2. Record access date, license, source URL, and SHA-256 checksum.
3. Preserve the source file unchanged in `raw/` only if redistribution is allowed.
4. Extract tables with page and table references; retain original labels and units.
5. Save verbatim transcription to `interim/`.
6. Normalize units and field names in a separate processing step.
7. Run energy-balance, range, missing-value, duplicate-ID, and dimensional checks.
8. Save processed data and a machine-readable validation report.
9. Never silently correct a source value; document any correction and retain the original.

Suggested future scripts:
- `extract_case24.py`
- `extract_case23.py`
- `validate_stream_table.py`
- `normalize_units.py`
- `generate_validation_report.py`

These scripts are planned, not yet implemented.
