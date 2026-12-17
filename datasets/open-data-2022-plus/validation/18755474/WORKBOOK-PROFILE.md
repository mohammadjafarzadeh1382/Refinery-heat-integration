# Zenodo 18755474 — raw workbook profile and normalized exports

- Source record: https://zenodo.org/records/18755474
- Data collection dates on record: 1 October 2024 to 29 November 2025.
- Files profiled: 8; workbook sheets: 36; nonempty sheet rows including metadata/sensitivity: 63095.
- Exported 50900 pressure-drop channel records and 86454 temperature-channel records (including missing values); numeric temperature values: 86383.
- Timestamp rows missing: 11; duplicate timestamps: 0; non-monotonic steps: 0.
- Negative pressure readings: 70; extreme temperature candidates: 2; unmapped numeric temperature cells: 2.
- Raw workbooks were not modified; exports preserve source file, sheet and Excel row number. Missing numeric cells are retained as blank values with explicit flags.
- Per-session min/max/mean/median, negative counts and sampling intervals are in session-summary.csv.

## Measurement structure

Pressure-drop workbooks contain 14 session sheets with a median sampling interval of 1 second. Temperature workbooks contain 13 session sheets, with 1-second sampling in the earliest sessions and 10-second sampling in later sessions. Each session remains separate; no cross-session interpolation or joining is performed.

## Quality flags

- 70 negative values occur in the pressure-drop channel labelled Pa [219], all in SS long-term sessions. They are retained and flagged; sensor zero offset / baseline and meaning of the channel need confirmation.
- Two temperature values exceed 300°C: 32,281.5859°C in SS channel 9 (source row 1660) and 510.3583°C in SS channel 8 (source row 4125). Both are retained and flagged as extreme candidates, not automatically deleted.
- 11 temperature rows have no complete timestamp; the associated measurement values remain in the normalized export with a missing_timestamp flag.
- 2 numeric values occur outside named temperature-channel columns; they are isolated in unmapped-temperature-cells.csv and excluded from the named-channel export.
- No duplicate timestamps or non-monotonic timestamp steps were found within individual session sheets.

## Sensitivity workbook

- Sensitivity workbook nonempty cells exported: 554. List1 contains 27 formula cells. Its unit row labels particle radius in mm and m and selected critical-velocity outputs in m/s.
- List2 columns are density, cap force, temperature, z0, Hamaker and speed; units are not stated in that sheet and must be obtained from the paper/model documentation.

## Interpretation boundary

This is not yet a physical validation. SS/TS channel meanings, pressure sensor calibration, test operating conditions, particle loading, gas flow rate, baseline/cleaning events and the model equations must be reconciled before estimating fouling rates or critical velocity. The observed pressure levels rise across some dated sessions, but this alone does not establish a fouling trajectory because operating conditions and cleaning history are not yet controlled.
