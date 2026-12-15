# Canonical stream table and QA protocol

## Files

The canonical v1 file contains **223 normalized stream/segment records from 20 selected source files** (updated 15 December 2026). The separate audit detail additionally checks a Case 8 variant stored in the PINCHCO benchmark folder; the canonical table itself contains 223 records.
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


## Zawiya CDU 2026 — second published stream-data version

The nine Table 1 streams from the September 2026 Zawiya atmospheric-distillation paper are included in the canonical table as `ZAWIYA_CDU_2026_SUPERSTRUCTURE`. The source table remains separately preserved under `../Zawiya-refinery-CDU-2026/`.

- Six source-hot rows are assigned negative signed duty and three source-cold rows positive signed duty solely to follow the canonical sign convention; original absolute enthalpy changes and source types remain intact in the source CSV.
- CP and enthalpy changes are both reported in Table 1. All nine `CP·|ΔT|` arithmetic checks pass at printed precision; C-1 and C-2 differ by 0.006 and 0.008 kW, respectively, and the authors attribute these to rounding.
- The article identifies this as the same Zawiya CDU studied by Rahouma et al. (2022); it reports a 374.4 kW difference in hot-utility target versus the earlier data version. Treat this as a second published version of the same unit, not an independent refinery/site. Do not merge the two source datasets until their stream definitions and balances are crosswalked.
- The source data are published case-study values, not a historian export or an independent raw instrument campaign.


## Zawiya CDU 2026 — second published stream-data version

The nine Table 1 streams from the September 2026 Zawiya atmospheric-distillation paper are included in the canonical table as `ZAWIYA_CDU_2026_SUPERSTRUCTURE`. The source table remains separately preserved under `../Zawiya-refinery-CDU-2026/`.

- Six source-hot rows are assigned negative signed duty and three source-cold rows positive signed duty solely to follow the canonical sign convention; original enthalpy-change magnitudes and source types remain intact in the source CSV.
- CP and enthalpy changes are both reported in Table 1. All nine `CP·|ΔT|` arithmetic checks pass at printed precision; C-1 and C-2 differ by 0.006 and 0.008 kW, respectively, and the authors attribute these to displayed CP rounding.
- The article identifies this as the same Zawiya CDU studied by Rahouma et al. (2022); it reports a 374.4 kW difference in hot-utility target versus the earlier data version. Treat this as a second published version of the same unit, not an independent refinery/site. Do not merge the two versions until their stream definitions and balances are crosswalked.
- The source data are published case-study values, not a historian export or an independent raw instrument campaign.


## Shiraz refinery distillation preheat section (2016)

Seven stream rows from Khorshidi et al. (2016) have been added to the canonical table as `SHIRAZ_REFINERY_2016`. The source's Table I provides reported FCP and endpoint temperatures, but the authors explicitly say stream heat duty was calculated from operating temperatures/flow data. Therefore the seven Q values are marked `derived_by_authors_from_operating_data` and are **not counted as independent duty measurements** in the audit summary. The six-exchanger existing network from Table III is preserved separately in `../Shiraz-refinery-distillation-2016/processed/existing-network-exchangers.csv`.

The Table I `h` column's printed unit is ambiguous and is preserved literally in the source transcription; it is not mislabelled as overall U. Table III's overall U values are retained in a separate exchanger schedule.


## Zawiya CDU 2022 original published version

Nine stream records from Rahouma et al. (2022) have been added as `ZAWIYA_CDU_2022_RAHOUMA`, separately from the 2024/2026 version. The 2022 source states Q is calculated from CP and endpoint temperatures, so all nine Q fields are classified as derived/non-independent in the audit summary.

- C-1: 17,296.8 kW published vs 19,308.096 kW from CP·ΔT (11.629%).
- C-2: 53,915.2 kW published vs 51,529.608 kW from CP·ΔT (4.426%).
- The 2024 table and the repository's 2026 version use CP·ΔT-consistent values for these streams. Other seven 2022 rows differ only slightly due to rounding.
- All three publications concern the same Zawiya CDU; they are source versions, not independent refinery sites. Do not merge or average without an author-confirmed correction or original process heat-balance workbook.


## Kaduna Refinery VDU (2021) added

Eight Table 1 streams (four hot, four cold) from Kaduna Refinery and Petrochemical Company are now included under `KADUNA_VDU_2021`.

- The source units are million kJ/h and million kJ/(h K). Original values are preserved; normalized values are converted to kW and kW/K by multiplying by 1000000/3600.
- Shifted temperatures at the paper's initial DeltaTmin of 10 degrees C are retained in the source CSV.
- The article defines enthalpy change from CP and endpoint temperatures. The eight Q values are formula-dependent and are marked derived/non-independent in the audit summary.
- The maximum arithmetic residual is below 0.34 percent. It is a consistency check, not independent duty validation.
- The article does not provide row-level historian records, timestamps or measured-versus-estimated flags.


## Kaduna audit correction (16 December 2026)

A column-mapping error was found in the earlier reconciliation: shifted temperatures used for the paper's DeltaTmin=10°C targeting exercise had been read as CP/enthalpy values. The source stream table and canonical normalized values preserve the original source CP and enthalpy. The two Kaduna QA files have now been corrected using original, unshifted endpoints and original source CP. The corrected arithmetic residuals are all below 0.34% (maximum approximately 0.3341%). Since the paper defines Q from CP·|DeltaT|, all eight remain NOT_INDEPENDENT_DERIVED_Q. This is not independent measured-duty validation. Shifted temperatures remain reserved for pinch targeting.


## Full audit rerun

- [180-row energy-balance audit rerun](ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md): all 180 archived rows recalculated; 137 direct CP/Q checks, 42 derived/non-independent and 1 missing/other prerequisite.
- Case 15 CP is cross-referenced to PINCHCO Case 4 Table 4.1; Case 22 CP is cross-referenced to Case 20 Table 20.1 Problem 1. See the two `PRIMARY-SOURCE-REVIEW.md` files in their source folders.

- [Recalculated 180-row audit CSV](stream-energy-balance-audit-rerun-2026-12-16.csv) and [dataset-level rerun summary](stream-energy-balance-audit-rerun-summary-2026-12-16.csv) are the machine-readable outputs of the rerun.
