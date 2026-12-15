# Azzawiya CDU preheat-train exergy dataset — QA report

**Review date:** 2026-12-16  
**Dataset ID:** `AZZAWIYA-CDU-EXERGY-2026`  
**Status:** REVIEWED; ACCEPTED FOR INDUSTRIAL CASE-STUDY/EXERGY COMPARISON WITH SOURCE-REPORTED DISCREPANCIES DISCLOSED. NOT RAW HISTORIAN.

## 1. Inventory and source classification

- 6 process-to-process heat exchangers (E-1 to E-6).
- 1 crude cold-side stream passing through six temperature intervals.
- 6 Table 4 exchanger-level exergy destruction values per scenario.
- 6 Table 5 integrated scenario metrics per scenario.
- 9 case-basis parameters, including crude throughput, base-case temperatures, crude mCp, fuel LHV, furnace efficiency and T0.
- Exchanger Q and hot-side CP are derived from published rounded inputs; they are not independent measurements.
- No raw Historian time series, fouling resistance, cleaning history, exchanger areas, U-values or pressure-drop data are present.

## 2. Energy/duty checks

The crude mCp used by the paper is 215.49 kW/K; base crude temperature increases from 15°C to 223°C across the HEN.

[
Q_{total,derived}=215.49(223-15)=44,821.92 mathrm{kW}=44.82192 mathrm{MW}
]

The article reports 44.823 MW. The difference is 0.00108 MW, or 0.00241% of the reported total.

Per-exchanger duties derived from crude-side temperature intervals:

| HX | Calculated duty (MW) |
|---|---:|
| E-1 | 16.16175 |
| E-2 | 5.60274 |
| E-3 | 3.01686 |
| E-4 | 7.32666 |
| E-5 | 2.58588 |
| E-6 | 10.12803 |
| **Total** | **44.82192** |

The source's searchable Table 1 text explicitly exposes E-3 = 3.017 MW and E-4 = 7.327 MW; both agree with the recalculation at 0.001 MW printed precision. The other four values remain marked derived in the repository. No missing source duties are filled.

The crude mCp is back-calculated from overall heat recovery and temperature interval in the article. Accordingly, the aggregate heat check is not an independent energy-balance validation.

## 3. Hot-side CP reconstruction

For each match:

[
CP_{hot,i}=Q_i/(T_{hot,in}-T_{hot,out})
]

The stored two-decimal hot-side CPs (163.25, 75.71, 35.49, 90.45, 26.12 and 76.15 kW/K) reproduce from the calculated duties and the six hot-side temperature drops. All six remain explicitly labelled as derived.

## 4. Independent physical-exergy recalculation

The paper's constant-mCp relation was implemented:

[
Delta dot E_x=dot m C_p[(T_2-T_1)-T_0ln(T_2/T_1)]
]

with all temperatures converted to kelvin and (T_0=298.15 K). For each exchanger, exergy destruction is calculated as hot-stream exergy loss less crude exergy gain.

| HX | Calculated (E_D) (MW) | Published Table 4 (MW) | Difference (MW) |
|---|---:|---:|---:|
| E-1 | 2.774095 | 2.774 | +0.000095 |
| E-2 | 0.494303 | 0.496 | −0.001697 |
| E-3 | 0.246282 | 0.246 | +0.000282 |
| E-4 | 0.802792 | 0.802 | +0.000792 |
| E-5 | 0.194873 | 0.195 | −0.000127 |
| E-6 | 0.640623 | 0.641 | −0.000377 |
| **Total calculated** | **5.152968** | **5.154** | **−0.001032** |

Five matches are within 0.001 MW; E-2 differs by 0.001697 MW (0.342%). This is retained as a small unresolved residual. The likely sensitivity to rounded CP/duty inputs is noted, but the source's full-precision input workbook was not available to prove that explanation. Published Table 4 values remain unchanged.

## 5. Table 4 / Table 5 scenario checks

The six Table 4 exchanger values sum exactly to their stated HEN destruction totals:
- Base: 5.154 MW.
- S1: 4.987 MW.
- S2: 5.201 MW.

The Table 5 total-system destruction does not equal its listed HEN plus heater components for Base and S1:

| Scenario | HEN + heater components (MW) | Published total system (MW) | Residual (MW) |
|---|---:|---:|---:|
| Base | 24.954 | 24.980 | +0.026 |
| S1 | 24.787 | 24.820 | +0.033 |
| S2 | 24.147 | 24.147 | 0.000 |

The Base and S1 differences are unresolved source-internal arithmetic mismatches; they are not silently attributed to ordinary rounding. All source Table 5 values are preserved. S2 component sum matches exactly.

## 6. Scenario interpretation

From the source Table 5 values:
- S1 lowers HEN destruction by 0.167 MW (5.154→4.987 MW), while heater duty remains 23.10 MW.
- S2 increases HEN destruction by 0.047 MW (5.154→5.201 MW), yet reduces heater duty by 1.01 MW (23.10→22.09 MW).
- S2 reduces heater exergy destruction by 0.854 MW (19.800→18.946 MW).
- Reported total system exergy destruction falls by 0.833 MW (24.980→24.147 MW); note the Base/S1 component-sum discrepancies above.
- Reported overall system exergy efficiency rises by 0.84 percentage points (44.98→45.82%).

The base HEN destruction is concentrated in E-1 (53.86%); E-1, E-4 and E-6 together account for about 81.82%. This is an exergy-screening result, not a measured fouling or hydraulic ranking.

## 7. CI and reproducibility

Dedicated workflow: `.github/workflows/validate-azzawiya-exergy.yml`  
Validator: `validate_azzawiya_exergy.py`

The CI validator checks:
1. Six exchanger records, identities and hot/cold temperature directions.
2. Crude-side Q and hot-side CP derivation.
3. Explicit E-3 and E-4 duty comparisons.
4. Physical-exergy equation and comparison with all six Table 4 values.
5. Exact Table 4 row sums and alignment with Table 5 HEN destruction.
6. Base/S1 Table 5 total-system component-sum discrepancies, preserving rather than repairing them.
7. Case-basis provenance and aggregate heat residual.
8. Scenario deltas and top-three exergy-destruction share.

CI success means the stored transcriptions, calculations and expected source discrepancies pass the documented controls. It does not constitute raw plant historian validation or independent replication of the authors' entire model.

## 8. Source limitations and acceptance

| Criterion | Status |
|---|---|
| DOI, publisher source, authors, site context and CC BY 4.0 attribution recorded | PASS |
| Six process-to-process exchangers and temperature intervals recorded | PASS |
| Crude-side heat-duty calculations reproduced | PASS WITH 0.00108 MW aggregate rounding residual |
| Individual hot-side CP values | DERIVED, NOT MEASURED |
| Table 4 exergy destruction recalculated | PASS WITH E-2 SMALL REVIEW RESIDUAL |
| Table 4 row totals | PASS |
| Table 5 Base/S1 total-system component sum | SOURCE DISCREPANCY; NOT RESOLVED |
| Table 5 S2 component sum | PASS |
| Raw historian/time series available | NO |
| Fouling, cleaning, area, U and pressure-drop data | NOT PROVIDED |
| PDF binary mirrored and page-image re-transcribed | NO; searchable full-text was inspected, direct PDF endpoint was inaccessible in this review |

**Final disposition:** ACCEPTED FOR INDUSTRIAL CDU HEN/EXERGY CASE-STUDY COMPARISON AND METHOD-LEVEL REPRODUCTION WITH LIMITATIONS. Do not label it raw historian or fouling validation data.

## 9. Continuous integration evidence

Dedicated workflow: `.github/workflows/validate-azzawiya-exergy.yml`  
Validator: `validate_azzawiya_exergy.py`

Latest hardened GitHub Actions run (validates source tables and archived audit outputs):
- Run ID: `49675694865`
- Commit tested: `564c839257f184d5a18abab0745d402583e0251b`
- Result: **success**
- Run URL: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49675694865
- Archived log artifact ID: `16944295645`

The run passed the six exchanger and hot/cold temperature checks, derived duty and hot-side CP calculations, E-3/E-4 source-value comparison, the constant-mCp exergy calculation within the declared 0.002 MW review band, all six Table 4 exchanger values in all scenarios, all Table 5 source metrics in all scenarios, comparison of the archived exergy recalculation CSV to the deterministic calculations, Table 4 row sums, case-basis validation and all seven archived scenario-comparison rows. The log separately reports:
- E-2 exergy residual −0.001697 MW as REVIEW.
- Table 5 Base and S1 component-sum discrepancies +0.026 and +0.033 MW as REVIEW.
- The 0.00108 MW aggregate heat residual and the fact that crude mCp is back-calculated from the same overall balance as LIMITATIONS.

CI success confirms reproducibility of the documented checks and expected source discrepancies; it is not raw plant data validation.
