# Zawiya CDU publication-version reconciliation — 2026-12-20

**Status:** source-table comparison completed for the three published versions; author-level explanation of the 2022 discrepancy remains unresolved.  
**Scope:** Rahouma et al. (2022), Rashed et al. (2024), and Ali et al. (2026), all concerning the atmospheric crude-distillation unit at Zawia/Zawiya Refinery. This is a source-document audit, not a new plant-data acquisition or independent field validation.

## 1. Exact primary-source locators

| Publication | Source locator | Verified scope |
|---|---|---|
| Rahouma, Krir & Abduallah (2022), ISTJ Vol. 31 | Table 1, printed p. 6; Table 2, printed p. 13 | Nine streams (six hot, three cold); reported pinch targets and total utility |
| Rashed, Sakal, Ali & Abduallah (2024), Journal of Applied Science Issue 13 | Table 1, printed p. 112 (article pagination 109–127; PDF page 10) | Nine-stream thermal table |
| Ali et al. (2026), Alqalamalmoner Vol. 2 Issue 2 | Table 1, printed pp. 157–158; Table 2, printed p. 163 | Nine-stream thermal table and pinch/superstructure targets |

The 2026 paper explicitly identifies Rahouma et al. (2022) as an earlier study of the same crude-distillation unit. The 2024 and 2026 publications share authors and reproduce the same nine-stream table at displayed precision.

## 2. Cross-version comparison

All nine stream IDs, stream types, supply temperatures, target temperatures and CP values match across the 2022, 2024 and 2026 tables at displayed precision.

The 2024 and 2026 enthalpy-change columns also match at displayed precision. Their two large cold-stream duties agree with the CP-temperature products to the precision shown:

| Stream | CP (kW/K) | Ts → Tt (°C) | CP·|ΔT| (kW) | 2022 printed ΔH magnitude (kW) | 2024/2026 printed ΔH magnitude (kW) |
|---|---:|---:|---:|---:|---:|
| C-1 | 201.126 | 20 → 116 | 19,308.096 | 17,296.8 | 19,308.09 |
| C-2 | 238.563 | 116 → 332 | 51,529.608 | 53,915.2 | 51,529.60 |
| C-3 | 22.097 | 80 → 99 | 419.843 | 419.8 | 419.843 |

The 2022 C-1 value is 2,011.296 kW below CP·|ΔT| (11.628% of the CP·|ΔT| value); C-2 is 2,385.592 kW above CP·|ΔT| (4.425%). The other rows are within small displayed-precision differences.

**Interpretation boundary:** the cross-version difference is isolated to the published enthalpy entries and resulting energy balance. Since Ts/Tt/CP are unchanged across versions, this is consistent with a corrected/revised enthalpy column. It is not evidence that the underlying process temperatures, CP values or operating conditions changed, and it does not prove a new measurement campaign. No formal author correction notice was located.

## 3. Utility-target and total-utility reconciliation

| Quantity | Rahouma 2022 reported | Rashed 2024 / Ali 2026 reported | Difference |
|---|---:|---:|---:|
| ΔTmin (°C) | 20 | 20 | — |
| QHmin (kW) | 23,831.5 | 23,457.156 | 374.344 |
| QCmin (kW) | 10,882.8 | 10,882.814 | 0.014 |
| QHmin + QCmin (kW; calculated from reported targets) | 34,714.3 | 34,339.970 | 374.330 |
| Table 2 total-utility row (kW; source-reported) | 34,340 | No separate total-utility row in the 2024/2026 tables inspected | — |

The 2022 Table 2 total-utility value of 34,340 kW does not equal the sum of its own reported utility targets (34,714.3 kW). The 2024/2026 targets sum arithmetically to 34,339.970 kW, but those papers do not report a separate total-utility row in the tables inspected. The 2022 QHmin is 374.344 kW above the PTA result from the common printed CP/T inputs (23,457.156 kW), whereas QCmin differs by only 0.014 kW.

The 2022 source-reported utility targets remain preserved as reported targets only. They are not represented as reproducible from the CP/T values in that same table. The principal PTA input remains the 2024/2026 published enthalpy version, with the original 2022 table retained as a distinct source version.

## 4. Dataset and manuscript actions

- The raw 2022 source CSV remains unchanged in its numerical fields; only its incorrect printed-page locator was corrected from p. 7 to p. 6.
- The row-level cross-source reconciliation CSV remains the audit source for all nine rows.
- The 2024/2026 table identity and 2022 enthalpy conflicts are recorded in the citation map, claim-to-evidence matrix, current status and assembled manuscript.
- No values were averaged, silently overwritten or imputed.
- No new PTA run or CI was required: this update corrects source interpretation and documentation; the canonical PTA input and calculation code were not changed.
- No raw Historian export, timestamped measurement series, exchanger-level instrument records or author-confirmed corrected workbook was acquired.

## 5. Remaining actions

1. Request the original 2022 process material/heat-balance workbook or an author-confirmed correction for C-1/C-2 and the Table 2 total-utility row.
2. Keep the 2022, 2024 and 2026 publications as one refinery/site lineage with separate publication versions.
3. Do not describe the 2022→2024/2026 enthalpy differences as evidence of a plant operating-condition change.
4. Complete the independent second-person review and the remaining Supplementary Material claim-to-source audit.

## 6. Primary sources

- Rahouma et al. (2022): https://www.stcrs.com.ly/istj/docs/volumes/Heat%20Exchanger%20Network.pdf
- Rashed et al. (2024): https://jas.sabu.edu.ly/index.php/JS/article/download/20/14/20
- Ali et al. (2026): https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/download/181/170/311
