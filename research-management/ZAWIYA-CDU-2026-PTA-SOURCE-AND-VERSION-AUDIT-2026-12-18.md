# Zawiya CDU source-version selection and PTA reproduction — 18 December 2026

## Executive decision
The September 2026 publication is selected as the canonical stream-table version for the Zawiya CDU PTA case because it supplies a complete nine-stream Table 1, reports the corresponding utility targets, and explicitly describes the conflict with the 2022 publication. The earlier 2022 values remain a separate source-version scenario. The 2024 and 2026 publications report matching targets and appear to share the same stream-data version; they are not independent refinery replications.

This case is eligible for steady-state PTA reproduction only. It is not eligible for raw historian analysis, fouling prediction, or temporal/independent sensor validation.

## Primary-source citation and traceability
Ali, A. M., Sultan, R. H., Omar, N. M. A., & Abduallah, A.-B. (2026). “Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery: A Comparison of Pinch Analysis and a Simplified Superstructure Approach.” *Alqalam Almoner Journal of Humanities and Applied Sciences*, Vol. 2, Issue 2, September 2026, printed pp. 154–177. DOI as displayed by the journal: https://doi.org/10.5281/bjwzfy38.

- Landing page: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/view/181
- PDF: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/download/181/170/311
- Table 1: printed pp. 157–158, PDF page indices 3–4.
- Table 2 and Section 4.1: printed p. 163, PDF page index 9.
- CC BY-NC 4.0, as stated on the journal landing page.

The paper identifies the process boundary as atmospheric distillation Unit 10 at Zawiya Refinery, including the crude preheat train, desalter, fired heater and atmospheric column V-1. It identifies the bottom pump-around stream H-3 as 261→192 °C. The published stream table has six hot streams and three cold streams.

## Archived input and integrity
Canonical input file:
`datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv`

- 9 rows; 6 hot / 3 cold.
- Git blob SHA-1: `43756ac2f8000cfc8e6afa002b7a5a6ef28bee08`.
- SHA-256: `18b20104863cbec94cbbaf3e7cf94c5e009d9762fb49d500b4a885ce04660337`.
- The file is already present in the repository; it was not duplicated or overwritten.
- The PTA runner now includes this file with a source-hash guard and ΔTmin=20 °C.

## Numerical reproduction
A separate implementation of the same constant-CP heat-cascade calculation, using the archived nine-stream table, produced:

| Metric | Recalculated value | 2026 article |
|---|---:|---:|
| QHmin | 23,457.156 kW | 23,457.156 kW |
| QCmin | 10,882.814 kW | 10,882.814 kW |
| Process heat recovery | 47,800.391 kW | 47,800.391 kW |
| Hot pinch temperature | 126 °C | 126 °C |
| Cold pinch temperature | 106 °C | 106 °C |

The algorithmic targets match the source values to the reported precision. This is reproduction from published input data, not independent measurement validation.

## Duty reconciliation
The six hot-stream CP×|ΔT| calculations match the source enthalpy changes to printed precision. For cold streams:
- C-1 calculated 19,308.096 kW versus source 19,308.090 kW (+0.006 kW).
- C-2 calculated 51,529.608 kW versus source 51,529.600 kW (+0.008 kW).
- C-3 matches at 419.843 kW.
- Total cold CP×|ΔT| is 71,257.547 kW versus source total 71,257.533 kW (+0.014 kW).

The article explicitly attributes this small difference to rounding of displayed cold-stream CP values. The CP×ΔT check is an arithmetic consistency check, not an independent heat-meter check.

## Version conflict
The 2026 article compares its hot-utility target with Rahouma et al. (2022):
- 2022: QHmin 23,831.5 kW; QCmin 10,882.8 kW.
- 2026: QHmin 23,457.156 kW; QCmin 10,882.814 kW.
- Hot-utility difference: approximately 374.3–374.4 kW.
- Net deficits implied by the reported targets differ by approximately 374.4 kW.

The 2026 paper attributes this to differences in stream data/net heat balance, not ΔTmin or targeting method. The existing 2022 source archive separately flags material C-1/C-2 duty inconsistencies; these values are not corrected in place. The 2024 Journal of Applied Science publication reports the same targets as the 2026 paper. Treat the 2024 and 2026 data as one version lineage until an author-level crosswalk establishes otherwise.

## What this case supports
Allowed:
- reproducible constant-CP PTA targeting from the 2026 published stream table;
- comparison of 2022 and 2024/2026 source versions as a data-lineage sensitivity;
- arithmetic and provenance audit.

Not allowed:
- claiming a new independent refinery validation cohort;
- raw historian or sensor-level energy-balance validation;
- temporal fouling prediction or cleaning-event validation;
- reconstructing the TAC optimum without the missing cost-model assumptions;
- ranking network designs economically without comparable area, cost and operability inputs.

## Next actions
1. Obtain independent second-person transcription review.
2. Complete row-by-row stream crosswalk among the 2022, 2024 and 2026 publications.
3. Re-run the repository case runner locally/CI after the runner update and archive its regenerated summary and manifest.
4. Keep the Actions failure cause unresolved until GitHub provides job steps/logs.
