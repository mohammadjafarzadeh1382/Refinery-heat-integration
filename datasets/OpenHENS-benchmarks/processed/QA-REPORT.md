# OpenHENS archive — independent profile and QA

- Source revision: 5081babe185e2b9c415970de7d269849ac02300b
- CSV case files: 18
- Process streams: 213 (123 hot / 90 cold)
- Raw files including practice workbook: 19
- Raw bytes: 31,292
- Delimiters: {'semicolon': 16, 'comma': 2}
- QA flags: 3 (0 critical)

## Parsing and preservation

- Raw source CSVs and the XLSX practice workbook are not modified.
- CSV delimiter is read from case-manifest.csv; the first three rows are metadata/header/unit rows.
- Only rows whose Designation is Hot or Cold enter canonical-process-streams.csv.
- Utility rows and appended exchanger/result sections remain in raw files and are counted separately.
- Temperatures remain in K, FCP in kW/K, HTC in kW/(m²·K), and stream cost in the source-labelled USD/(kW·year).
- Q_derived_kW = FCP × |T_out − T_in| is a derived screening value, not a publisher-reported duty.

## Case-level screening

| Case file | Streams | Hot | Cold | Utility rows | Q hot (kW) | Q cold (kW) |
|---|---:|---:|---:|---:|---:|---:|
| Eleven-stream-Castillo-et-al-1998-1.csv | 11 | 6 | 5 | 2 | 4637.9131 | 3314.2455 |
| Fifteen-stream-Bjork-and-Petterson-2003-1.csv | 15 | 8 | 7 | 2 | 40475.0 | 42850.0 |
| Fifteen-stream-Walmsley-et-al-2022-1.csv | 15 | 11 | 4 | 2 | 21163.0 | 24250.000003 |
| Five-stream-Bogataj-and-Kravanja-2012-1.csv | 5 | 3 | 2 | 2 | 361.632 | 382.5 |
| Five-stream-Kim-et-al-2017-1.csv | 5 | 3 | 2 | 2 | 36000.0 | 38250.0 |
| Four-stream-Escobar-and-Trierweiler-2013-1.csv | 4 | 2 | 2 | 2 | 5500.0 | 5700.0 |
| Four-stream-Yee-and-Grossmann-1990-1.csv | 4 | 2 | 2 | 2 | 7200.0 | 5550.0 |
| Nine-stream-Linnhoff-and-Ahmad-1999-1.csv | 9 | 4 | 5 | 2 | 93900.0 | 86180.0 |
| Pinch-Problem.csv | 11 | 5 | 6 | 2 | 14050.0 | 14950.0 |
| Six-stream-Spray-Dryer-2025-1.csv | 6 | 2 | 4 | 2 | 4127.0 | 12595.0 |
| Six-stream-Yee-and-Grossmann-1990-1.csv | 6 | 5 | 1 | 2 | 3200.0 | 6660.0 |
| Ten-stream-Ahmad-1985-1.csv | 10 | 6 | 4 | 2 | 38403.0 | 44008.5 |
| Ten-stream-Chakraborty-and-Ghoshb-1999-1.csv | 10 | 5 | 5 | 2 | 8048.03 | 6126.07 |
| Ten-stream-Escobar-and-Grossmann-2010-1.csv | 10 | 5 | 5 | 2 | 8048.03 | 6126.07 |
| Thirteen-stream-Kim-et-al-2017-1.csv | 13 | 11 | 2 | 2 | 72295.52 | 84028.0 |
| Thirty-nine-stream-Bjork-and-Petterson-2003-1.csv | 39 | 22 | 17 | 2 | 62100.0 | 58800.0 |
| Twenty-stream-Luo-et-al-2009-1.csv | 20 | 10 | 10 | 2 | 29400.0 | 33550.0 |
| Twenty-stream-Sorak-and-Kravanja-2001-1.csv | 20 | 13 | 7 | 2 | 31869.42 | 33700.488 |

## QA flags

- REVIEW: Fifteen-stream-Walmsley-et-al-2022-1.csv row 12 stream 1: duplicate stream number within designation
- REVIEW: Fifteen-stream-Walmsley-et-al-2022-1.csv row 13 stream 2: duplicate stream number within designation
- REVIEW: Fifteen-stream-Walmsley-et-al-2022-1.csv row 14 stream 3: duplicate stream number within designation

## Scientific and licensing boundary

OpenHENS is a mixed-sector algorithmic benchmark archive. Some cases are generic process networks and at least one is a spray-dryer/food-process case; do not describe the 213 records as 213 refinery streams or as 18 independent refineries. The upstream MIT licence is the software repository licence and does not automatically relicense third-party benchmark data reproduced from the cited papers. Cite the original source for each case and review its separate reuse terms before redistribution.

The derived canonical CSV is a convenience view. Original raw files remain the authoritative immutable source.
