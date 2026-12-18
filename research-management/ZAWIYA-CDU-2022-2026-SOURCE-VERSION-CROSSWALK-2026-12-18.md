# Zawiya CDU 2022–2024–2026 source-version crosswalk

**Audit date:** 2026-12-18  
**Purpose:** distinguish actual stream-table changes from inconsistencies between published enthalpy columns and reported PTA utility targets.  
**Decision:** use the 2024/2026 matching nine-stream table as the reproducible PTA input; retain the 2022 publication as a conflicting reported-results/source-table record, not as a second validated input dataset.

## Primary references

1. Rahouma, A. A., Krir, N. A. M., & Abduallah, A. (2022). “Optimizing Design of Heat Exchanger Network Grassroots for Crude Oil Distillation Unit at Zawia Oil Refining Plant.” *International Science and Technology Journal*, Volume 31, November 2022. PDF: https://www.stcrs.com.ly/istj/docs/volumes/Heat%20Exchanger%20Network.pdf. Table 1, printed page 6 (PDF page index 6); utility targets in Abstract and Section 4.2, printed page 10 (PDF page index 10); network grid Figure 5, printed page 11 (PDF page index 11).
2. Rashed, A., Sakal, S., Ali, A., & Abduallah, A. (2024). “Simplified Superstructure Approach for Designing Heat Exchanger Network in Heating Systems of Distillation Crude Oil Unit: Zawiya Refinery Plant Case Study.” *Journal of Applied Science*, Issue 13, September 2024, pp. 109–127. Article landing: https://jas.sabu.edu.ly/index.php/JS/article/view/20. PDF: https://jas.sabu.edu.ly/index.php/JS/article/download/20/14/20. Table 1, printed pp. 112–113 (PDF page indices 10–11).
3. Ali, A. M., Sultan, R. H., Omar, N. M. A., & Abduallah, A.-B. (2026). “Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery: A Comparison of Pinch Analysis and a Simplified Superstructure Approach.” *Alqalam Almoner Journal of Humanities and Applied Sciences*, Vol. 2, Issue 2, September 2026, pp. 154–177. DOI as displayed by journal: https://doi.org/10.5281/bjwzfy38. Landing: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/view/181. PDF: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/download/181/170/311. Table 1, printed pp.157–158; utility targets in Table 2/Section 4.1, printed p.163.

## Stream-row comparison

The 2024 Table 1 and 2026 Table 1 are identical at displayed precision for all nine streams, including service labels, supply/target temperatures, CP and absolute enthalpy-change magnitudes. They are therefore treated as the same published data lineage, not two independent refinery cases.

The 2022 Table 1 repeats the same nine stream IDs and the same displayed supply/target temperatures and CP values. Its hot-side ΔH values differ only slightly from CP×|ΔT| (maximum absolute residual 0.320 kW), consistent with printed rounding. Its cold-side ΔH values, however, do not agree with the same table's CP and temperatures:

| Stream | 2022 CP×|ΔT| (kW) | 2022 Table 1 | Residual (calculated − table) |
|---|---:|---:|---:|
| C-1 | 19,308.096 | 17,296.8 | +2,011.296 |
| C-2 | 51,529.608 | 53,915.2 | −2,385.592 |
| C-3 | 419.843 | 419.8 | +0.043 |

The two large cold-side errors partially offset. The 2022 Table 1 cold ΔH sum is 71,631.8 kW, whereas its own CP×|ΔT| sum is 71,257.547 kW, a difference of 374.253 kW. The 2024/2026 cold ΔH sum is 71,257.533 kW. The 2022 Figure 5 grid-diagram extraction also displays a C-2 value of 53,951.2 kW, 36.0 kW above the Table 1 value 53,915.2 kW; this additional figure/table discrepancy is preserved as a source transcription conflict, not used as a corrected value.

The 2022 hot ΔH sum is 58,683.5 kW; its CP×|ΔT| sum is 58,683.205 kW. The 2024/2026 hot ΔH sum is 58,683.205 kW. The 2022 table's overall ΔH-based net deficit is 12,948.3 kW, while its CP×|ΔT|-based net deficit is 12,574.342 kW.

## Utility-target reconciliation

| Publication | ΔTmin | QHmin (kW) | QCmin (kW) | QHmin−QCmin (kW) |
|---|---:|---:|---:|---:|
| Rahouma et al. (2022) | 20 °C | 23,831.5 | 10,882.8 | 12,948.7 |
| Rashed et al. (2024) | ≈20 °C | 23,457.156 | 10,882.814 | 12,574.342 |
| Ali et al. (2026) | 20 °C | 23,457.156 | 10,882.814 | 12,574.342 |

The 2022 target difference is 374.358 kW relative to 2024/2026. Its reported target net (12,948.7 kW) differs from the 2022 Table 1 ΔH-based net (12,948.3 kW) by 0.4 kW. More importantly, the 2022 Table 1 CP and temperature values imply a net deficit of 12,574.342 kW, exactly the reported 2024/2026 utility-target difference at displayed precision. Therefore the 2022 QHmin result of 23,831.5 kW cannot be independently reconstructed from its published Table 1 CP and endpoint-temperature values using the standard constant-CP PTA basis.

The 2026 article states that its hot-utility target differs by approximately 374 kW from Rahouma et al. (2022), while cold-utility targets agree, and attributes the difference to stream data/net heat balance rather than ΔTmin. The present crosswalk sharpens that statement: the listed CP and endpoint temperatures are repeated unchanged across the three publications, while the 2022 cold ΔH column is internally inconsistent with those inputs. The original 2022 HINT input file or author clarification would be required to determine whether the cause is transcription, a different internal input set, or a calculation/reporting error.

## Scientific disposition

- **Primary PTA input:** 2024/2026 nine-stream table. The 2024 and 2026 tables match exactly at displayed precision; the 2026 publication supplies the most recent process description and more explicit target accounting.
- **2022 source:** retain as a conflicting historical publication record. Do not construct a synthetic alternate input by changing C-1/C-2 duties while keeping the same CP/T endpoints.
- **Do not count 2022, 2024 and 2026 as three independent refinery datasets.** They concern the same Zawiya CDU unit and share stream identifiers, thermal endpoints and CP values.
- **Do not call the 2022 utility target independently reproduced.** It is a reported value that conflicts with the published 2022 table's own CP×|ΔT| basis.
- **Open evidence request:** original 2022 HINT project/input export, or author clarification of C-1/C-2 ΔH and the 2022 QHmin target.
- None of these publications provides raw timestamped historian tags, temporal fouling trajectories, cleaning events or independent sensor measurements.

## Reproducibility calculations

All values above were recalculated directly from the printed Table 1 values using ΔH_calc = CP × |Ts−Tt| and sums of absolute reported ΔH. No missing values were imputed and no published value was overwritten. Calculations are arithmetic reconciliation of published values, not independent plant measurements.
