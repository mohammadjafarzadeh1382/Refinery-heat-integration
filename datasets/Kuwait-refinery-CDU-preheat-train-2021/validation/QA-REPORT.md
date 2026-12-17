# Kuwait CDU preheat-train — source transcription and QA report

- Status: **PASS_WITH_TWO_DERIVED_CP_CORRECTIONS**
- CI execution: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49961913581
- Source: Alhajri et al. (2021), *Case Studies in Thermal Engineering* 26, 101030.
- DOI: https://doi.org/10.1016/j.csite.2021.101030; article licence CC BY 4.0.

## 1. Coverage

- Table A3: 12 rows — 8 hot process streams and 4 sequential crude-feed heating stages.
- Table A2: 19 existing exchanger records; 10 Train 1 and 9 Train 2 records.
- Table 1: 4 utility-target points.
- Appendix Table A1: 16 liquid-volume / true-boiling-point pairs (Fahrenheit preserved; Celsius derived).
- The four cold rows represent stages of one crude-feed path, not four independent simultaneous cold streams.

## 2. Derived CP audit

The source does not publish a direct CP column in Table A3. This repository calculates interval-average CP as |ΔH|/|ΔT|. Two previous derived values did not match that documented calculation:

| Stream | Previous CP (MW/K) | Corrected CP (MW/K) | Relative difference (%) |
|---|---:|---:|---:|
| H8 | 0.12810 | 0.12795 | 0.115819 |
| C1-HEN1 | 0.57921 | 0.58020 | 0.170290 |

Source Table A3 temperatures and enthalpy values were not changed. All old derived values and residuals remain in derived-cp-reconciliation.csv.

## 3. Stream-side totals — unlike boundaries

- Eight hot streams: 236.23 MW.
- Four crude-feed stages: 253.67 MW.
- Arithmetic difference: 17.44 MW.

These totals cover unlike boundaries (multiple process hot streams versus sequential crude-feed stages spanning desalter/flash separation and furnace duty); they are not a closed network balance and the difference is not labelled a source error.

## 4. Existing exchangers (Table A2)

- 19 records; total listed exchanger area 8,446 m²; total listed load 158.61 MW (inventory sums only).
- Train 1: 10 records, 79.33 MW listed load, 4,331 m².
- Train 2: 9 records, 79.28 MW listed load, 4,115 m².
- All listed IDs, areas, terminal temperatures, loads and train assignments passed exact transcription checks.

## 5. Utility targets and retrofit results

| ΔTmin (°C) | Hot utility (MW) | Cold utility (MW) | Potential hot-utility savings (%) |
|---:|---:|---:|---:|
| 12.5 | 68.07 | 50.66 | 26.8 |
| 20 | 75.41 | 58.00 | 19.0 |
| 25 | 78.98 | 61.57 | 15.1 |
| 30 | 81.87 | 64.45 | 12.0 |

- Current fired furnace: 93 MW.
- Limited retrofit: 89 MW furnace (4 MW reduction), USD 783,360/year savings, USD 443,763 capital, 0.57-year payback. It relocates E1 and adds a new exchanger; reported C2 cooling reduction is 6.15 MW; E3 outlet crude is raised from 102°C to the cold pinch at 123.3°C (Train 1 focus).
- Extensive retrofit: 82.62 MW furnace (10.38 MW reduction), USD 2,032,819/year savings, USD 1,774,598 capital, 0.87-year payback. The paper describes four new exchangers, E1 relocation and Train 2 crude splitting.

## 6. Crude assay

Appendix Table A1 is transcribed into processed/crude-assay-tbp.csv. The 16 original Fahrenheit points are preserved and Celsius values are explicitly derived using (°F−32)×5/9. This curve is not a full crude composition or property package.

## 7. Limitations

- All CP values are derived interval averages, not independent measurements.
- Exchanger duty entries are published paper values, not archived historian measurements.
- No raw historian tags/timestamps, uncertainty bounds or longitudinal fouling/cleaning series.
- The publisher links a supplementary DOCX, but its external endpoint could not be retrieved in this acquisition pass; no content from that file is claimed.
- Article is CC BY 4.0; retain attribution and DOI.

**Disposition:** ACCEPTED AS A HIGH-VALUE PUBLISHED KUWAIT CDU HEN / RETROFIT CASE WITH DERIVED CP VALUES; NOT RAW HISTORIAN; NOT INDEPENDENT MEASURED-DUTY VALIDATION.
