# QA report — crude preheat train 6H1C literature case

**Review date:** 2026-12-16  
**Disposition:** ACCEPTED FOR LITERATURE CASE REPRODUCTION AND HRAT/PATH-COMBINATION REGRESSION; NOT A NEW INDEPENDENT REFINERY DATASET; NOT RAW HISTORIAN.

## Inventory
| Data object | Rows | Source / method |
|---|---:|---|
| Base network stream/services | 7 | 2022 Figure 1 and Table 1 |
| Cold crude sequential heating segments | 7 | Figure 1 heat loads with CP=520 kW/K; calculated endpoints |
| Utility devices | 6 | 2022 Table 2 |
| Utility paths | 11 | 2022 Table 3 |
| Combined path options | 5 | 2022 Table 4 |
| Process exchanger appendix | 80 | Tables A1–A5 |
| Utility appendix | 80 | Tables A6–A10 |
| Process appendix total checks | 80 | Component sums vs printed totals |
| Utility appendix total checks | 80 | Component sums vs printed totals |
| Panjeshahi source operating basis | 7 | 2008 Table 2 |
| Cross-publication lineage | 7 | 2022 vs 2008 stream/exchanger mapping |

## Base-network arithmetic
- Process exchanger duties: 6,000 + 15,000 + 7,500 + 22,000 + 23,000 + 38,480 = 111,980 kW.
- Cooler duties: 2,970 + 11,312 + 3,316 + 26,048 + 9,890 = 53,536 kW.
- Heater: 80,418 kW.
- Reported total utilities (heater + coolers): 133,954 kW.
- Process exchanger areas: 280 + 800 + 280 + 1,360 + 1,480 + 2,760 = 6,960 m².
- Crude feed heat: 520 × (390 − 20) = 192,400 kW.
- Process recovery + heater: 111,980 + 80,418 = 192,398 kW; −2 kW residual (−0.00104%) due displayed precision.

## CP × ΔT checks
| Stream | Q source (kW) | CP × ΔT (kW) | Residual (kW) | Status |
|---|---:|---:|---:|---|
| Kerosene | 6,000 | 6,003.920 | +3.920 | REVIEW — rounded endpoints/duty |
| LGO | 15,000 | 15,000.128 | +0.128 | REVIEW — rounded endpoints/duty |
| HGO | 7,500 | 7,499.882 | −0.118 | PASS — rounding |
| ATB | 22,000 | 22,000.160 | +0.160 | PASS — rounding |
| Naphtha | 23,000 | 22,996.688 | −3.312 | REVIEW — rounded endpoints/duty |
| BPA | 38,480 | 38,480.000 | 0.000 | PASS |

Sum CP×ΔT = 111,980.778 kW vs reported process-exchanger total 111,980 kW (+0.778 kW, 0.000695%).

## HRAT appendix audit (80 process + 80 utility points)
- All five tables A1–A5 and A6–A10 are archived as rows by option and HRAT.
- Process table known total residuals: Option 4 at HRAT 10/12/14 °C = +4 kW each; Option 5 at HRAT 12 °C = −100 kW. These are retained as REVIEW source inconsistencies.
- Utility table known total residual: Option 1 HRAT 2 °C = −2 kW.
- Negative utility values: Options 2 and 4 have one negative Q_C1 value each at HRAT 2,4,6,8 °C (eight negative rows total). The paper explicitly treats options 2 and 4 below HRAT 10 °C as physically/logically unfeasible.
- Table A5 HRAT 28 value for Q_E3 is printed as 17501 without separator and is stored as integer 17,501.

## Path option and economic results
- Option 1 = D+E; Option 2 = A+B+C; Option 3 = A+B+J+K; Option 4 = A+B+C+D+E; Option 5 = A+F+B+C+D+E.
- Optimum HRAT: 8/14/10/14/10 °C for Options 1–5.
- Option 3 is selected by the authors as preferred among options 3 and 5 (same/near same annual savings; lower reported investment USD 341,000 vs 522,000; payback 0.87 y).
- Option 1's high savings are not treated by the authors as a preferred energy-saving option because HRAT=8 °C is a weak temperature driving force.
- Economic plots are approximate source readings. Table2 utility prices are printed as $/kW, while the article uses annual cost ($/year); the time-basis ambiguity is documented.

## Source lineage checks
- 2022 stream-to-exchanger mappings match 2008 stream names and area/duty/CP basis.
- CP calculated independently from 2008 flow × Cp equals 2022 reported Figure 1 CP for all seven streams.
- h coefficient comparison: HGO −0.9 W/(m² K); ATB −0.3; BPA +59.6 (material discrepancy); crude tube-side h matches 343 W/(m² K).
- The Ibrahim (2013) thesis cited by 2022 has not been obtained; source lineage beyond the 2008 publication remains partly unresolved.

## Scientific-use boundary
This is a literature-based HEN case, not new plant historian data and not a separate independent refinery. There is no time-series operation, fouling/cleaning data, pressure-drop trend, measurement tag history or site/operator-specific data validation. Use it for literature reproduction and regression testing only.


## Verified continuous integration
- GitHub Actions run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49879451515
- Result: SUCCESS — 6H1C base network, lineage and HRAT appendix QA.
- Tested commit: 38e6a8a8d8d1ca73f9e45cad3622ec64328291bd
- Archived validation log: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49879451515/artifacts/17037643252 (artifact ID 17037643252).
- CI validated the seven base stream/service rows, separate cooler outlets, energy balances, 2008 flow/property crosswalk, 11 utility paths, five combined path options, all 80 process appendix rows, all 80 utility appendix rows, negative-utility feasibility flags, and optimum HRAT records.
- Reported residuals and source discrepancies remain REVIEW; a passing CI means internal reproducibility of the transcription and checks, not independent refinery validation or raw Historian confirmation.
