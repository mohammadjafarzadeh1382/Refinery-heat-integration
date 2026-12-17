# Kuwait CDU preheat-train — source transcription and QA report

- Status: **PASS_WITH_TWO_DERIVED_CP_CORRECTIONS**
- Generated UTC: 2026-12-17T02:58:46+00:00
- Source: Alhajri et al. (2021), Case Studies in Thermal Engineering 26, 101030.
- DOI: https://doi.org/10.1016/j.csite.2021.101030; article licence CC BY 4.0.

## 1. Coverage
- Table A3: 12 rows — 8 hot process streams and 4 sequential crude-feed heating stages.
- Table A2: 19 existing exchanger records; 10 Train 1 and 9 Train 2 records.
- Table 1: 4 utility-target points.
- Appendix Table A1: 16 liquid-volume / true-boiling-point pairs (Fahrenheit preserved; Celsius derived).
- The four cold rows represent stages of one crude-feed path, not four independent simultaneous cold streams.

## 2. Derived CP audit
The source does not publish a direct CP column in Table A3. This repository calculates interval-average CP as |DeltaH|/|DeltaT|. Two previous derived values did not match that documented calculation:

| Stream | Previous CP (MW/K) | Corrected CP (MW/K) | Relative difference (%) |
|---|---:|---:|---:|
| H8 | 0.12810 | 0.12795 | 0.115819 |
| C1-HEN1 | 0.57921 | 0.58020 | 0.170290 |

- H8 corrected from 0.12810 to 0.12795 MW/K.
- C1-HEN1 corrected from 0.57921 to 0.58020 MW/K.
- Source Table A3 temperatures and enthalpy values were not changed. All old derived values and residuals remain in derived-cp-reconciliation.csv.

## 3. Aggregate heat reconciliation and cross-table discrepancy
- Eight hot process streams (Table A3): 236.23 MW.
- Crude feed heating in HEN1-HEN3 (Table A3, furnace excluded): 160.61 MW.
- Current total cooling duty (Section 3.1): 75.50 MW.
- Aggregate hot-side residual, hot streams minus HEN1-HEN3 minus coolers: 0.12 MW (0.0508% of hot-stream sum).
This is a near-closure arithmetic reconciliation of the published aggregate boundaries, subject to source rounding; it is not independent measurement or uncertainty validation.
- Sum of the 19 Table A2 exchanger loads: 158.61 MW.
- Difference between HEN1-HEN3 crude duty and the Table A2 exchanger-load sum: 2.00 MW. This remains an unresolved cross-table discrepancy; no value has been changed to force closure.
- Furnace-stage enthalpy increase (Table A3): 93.06 MW; treated separately as external utility.
- Crude feed stage sum including the furnace: 253.67 MW; it is not directly comparable with the hot process stream sum as if both represented the same HEN boundary.

## 4. Pinch-crossing bottlenecks (Table 2)
| Equipment | Type | Heat load (MW) | Heat transferred across pinch |
|---|---|---:|---|
| E1 | Heat exchanger | 5.45 | All |
| E2 | Heat exchanger | 6.34 | Almost all |
| E3 | Heat exchanger | 1.81 | Part |
| C1 | Air cooler | 3.24 | Part |
| C2 | Air cooler | 21.27 | Part |
| E0 | Heat exchanger | 19.27 | Part |
C1 and C2 are the individually quantified air coolers in Table 2. C3-C6 are preserved only as an unallocated combined residual; no individual cooler duties are inferred. Table 2 names E0 only as a bottleneck, not E0c.

## 5. Existing exchangers (Table A2)
- 19 records; total listed exchanger area 8446 m²; total listed load 158.61 MW (inventory sums only).
- Train 1: 10 records, 79.33 MW listed load, 4331 m².
- Train 2: 9 records, 79.28 MW listed load, 4115 m².
- All listed IDs, areas, terminal temperatures, loads and train assignments passed exact transcription checks.

## 6. Utility targets and retrofit results
| DeltaTmin (°C) | Hot utility (MW) | Cold utility (MW) | Potential hot-utility savings (%) |
|---:|---:|---:|---:|
| 12.5 | 68.07 | 50.66 | 26.8 |
| 20 | 75.41 | 58.00 | 19.0 |
| 25 | 78.98 | 61.57 | 15.1 |
| 30 | 81.87 | 64.45 | 12.0 |

- Current fired furnace: 93 MW.
- Limited retrofit: 89 MW furnace (4 MW reduction), $783,360/y savings, $443,763 capital, 0.57-year payback. It relocates E1 and adds a new exchanger; reported C2 cooling reduction is 6.15 MW; E3 outlet crude is raised from 102°C to the cold pinch at 123.3°C (Train 1 focus).
- Extensive retrofit: 82.62 MW furnace (10.38 MW reduction), $2,032,819/y savings, $1,774,598 capital, 0.87-year payback. The paper describes four new exchangers, E1 relocation and Train 2 crude splitting.

## 7. Crude assay
Appendix Table A1 is now transcribed into processed/crude-assay-tbp.csv. The 16 original Fahrenheit points are preserved and Celsius values are explicitly derived using (F−32)×5/9. This curve is not a full crude composition or property package.

## 8. Source discrepancies and limitations
- Section 3.0 says >400,000 bbl/day; Section 3.1 describes about 170,000 bbl/day for the studied CDU. Preserve the statements separately because the scope is not reconciled in the article.
- One Section 3.1 sentence gives 356°C after the furnace; Table A3 and repeated Section 3.1 text report 365°C. Canonical Table A3 value remains 365°C; the single prose variant is flagged.
- The Table A2 exchanger-load sum is 2.00 MW lower than the Table A3 HEN1-HEN3 crude duty; unresolved.
- Only C1 and C2 individual cooler loads are shown in Table 2; remaining C3-C6 duty stays unallocated.
- All CP values are derived interval averages, not independent measurements.
- Exchanger duty entries are published paper values, not archived historian measurements.
- No raw historian tags/timestamps, uncertainty bounds or longitudinal fouling/cleaning series.
- The publisher links a supplementary DOCX, but its external endpoint could not be retrieved in this acquisition pass; no content from that file is claimed.
- Article is CC BY 4.0; retain attribution and DOI.

## 9. Reproducibility
Run: python datasets/Kuwait-refinery-CDU-preheat-train-2021/validate_kuwait_cdu.py
Machine summary: validation/validation-summary.json
Derived-field audit: validation/derived-cp-reconciliation.csv
Aggregate heat audit: validation/aggregate-energy-reconciliation.csv
Source discrepancies: validation/SOURCE-DISCREPANCY-REGISTER.md
Pinch bottlenecks: processed/pinch-crossing-bottlenecks.csv

**Disposition:** ACCEPTED AS A HIGH-VALUE PUBLISHED KUWAIT CDU HEN / RETROFIT CASE WITH DERIVED CP VALUES; NOT RAW HISTORIAN; NOT INDEPENDENT MEASURED-DUTY VALIDATION.
