# Canonical stream table and QA protocol

## Files

The canonical v1 file contains **190 normalized stream/segment records from 16 selected source files** (updated 15 December 2026). The separate audit detail additionally checks a Case 8 variant stored in the PINCHCO benchmark folder; it is not part of the 190-row canonical file.
- `core-streams-canonical-v1.csv`: a harmonized view of selected refinery/benchmark stream data.
- `core-streams-validation-summary.csv`: legacy first-pass file explicitly marked superseded; use v2 instead.
- `stream-energy-balance-audit-detail.csv`: row-level CP·ΔT checks with source provenance and status.
- `stream-energy-balance-audit-summary-v2.csv`: per-dataset counts of direct checks, derived/non-independent values, phase-change exclusions and failures.
- `unit-normalization-and-validation.md`: full data dictionary and rules.
- `validate_normalized_streams.py`: reproducible validator for the canonical CSV.

## Canonical units
| Quantity | Canonical unit | Conversion |
|---|---|---|
| Temperature | °C | K → °C: subtract 273.15 |
| Heat duty / enthalpy rate | kW | MW → kW: multiply by 1,000; MJ/h → kW: divide by 3.6 |
| Heat-capacity flow | kW/K | MW/K → kW/K: multiply by 1,000 |
| Overall U or U·F (`U_or_UF_kW_m2_K`) | kW/(m²·K) | W/(m²·K) → kW/(m²·K): divide by 1,000; retain whether the source value is U or U·F in the source note |
| Mass flow | kg/s | t/h → kg/s: multiply by 1,000/3,600 |
| Area | m² | unchanged |

## Critical provenance rule
A numerical equality is not an independent validation if one side was calculated from the other. The audit marks CP as reported or derived and checks only rows with independently source-reported duty, CP and temperature interval. Kuwait CPs, Azzawiya per-match heat duties and hot-side CPs, and crude-feed total duty in the 6H1C example are calculated fields, not independent measurements. The audit does not count them as independently validated rows.

## Current high-priority findings
- Case 23: all 16 rows are mathematically checkable from source-reported Q, CP and temperatures. C4 is off by 0.1174%, C8 by 0.3800%, and C10 by 13.0444%. The source values are retained; do not silently correct them. C10 is a major source-table inconsistency requiring clarification.
- Case 24: 13/13 checkable; maximum difference 0.00135%.
- Zawia 2026: 7/7 checkable; maximum difference 0.00753%.
- PINCHCO Case 10: 20/20 checkable; zero computed difference using the source's printed figures.
- PINCHCO Case 20 Problem 3: 10/10 checkable; maximum difference 0.05714%.
- Castillo nitric-acid enhanced table: 12/12 checkable; maximum difference 0.01445%. Utility-related rows are separately classified and should not be mixed into a process-only HEN without an explicit boundary definition.
- 6H1C: six hot-side exchanger duties can be checked against reported CP. The crude-feed row represents the complete 20→390°C feed heating load (192.4 MW); the 111.98 MW exchanger total is only process-to-process heat recovery and 80.418 MW is supplied by the fired heater. These values reconcile to within 0.00104% when rounded source totals are used.
- Azzawiya CDU: six source-reported crude-side intervals and CP give 44.82192 MW calculated recovery, versus 44.823 MW reported (0.00241% difference). Per-exchanger Q and hot-side CP in the normalized file are derived and are not independent hot-side checks.
- Kuwait CDU: the stream enthalpy changes are source-reported, but CP values in the source transcription are derived from those same values. They are not independent CP·ΔT checks.

## Scope
This is a research harmonization layer, not a replacement for the source CSVs. Always cite the source-specific README and retain the original table's units and classifications. Keep benchmarks, measured industrial data, calculated fields and synthetic data distinct.


## Property completeness
See [THERMOPHYSICAL-PROPERTY-COVERAGE-MATRIX.csv](THERMOPHYSICAL-PROPERTY-COVERAGE-MATRIX.csv) for the field-by-field completeness and provenance status of each industrial source. The matrix intentionally distinguishes properties present in source papers from properties actually archived in this repository.


## Nynas refinery 2011 transcription added

The canonical table now includes 22 rows from the Nynas distillation-section Table 5. The source transcription and QA screen are in `../Nynas-refinery-2011/`.

- `cp_kW_per_K` is calculated as the published mass flow multiplied by the published specific heat; it is **not** a directly reported CP field.
- Rows 5B, 10B and 11B are the condensing parts of the streams and are excluded from sensible-heat CP·ΔT checks.
- Stream 8 is multi-component condensing; the source says its specific heating value was solved from a process energy balance, so it is excluded from independent CP·ΔT validation.
- Streams 5A/5C and 10A/10C and 11A/11C are model/simulation-based pre-/post-condensation segments.
- Stream 9 is normalized provisionally as hot based on Figure 14, its falling temperature and negative duty, while Table 5 labels it Cold. The original Table 5 label remains unchanged in the source transcription.
- The thesis uses average data from May–August 2010 (operating mode 160/220) and states that some stream data were assumed or simulation-derived; row-level measurement/estimate flags are not available. The associated mCpΔT screen must therefore not be described as independent historian-data validation.
