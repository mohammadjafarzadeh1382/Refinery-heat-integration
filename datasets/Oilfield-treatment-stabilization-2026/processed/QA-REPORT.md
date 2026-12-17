# OPSU 2026 — published stream, exchanger and economic table transcription QA

## Source and classification

Kaldybayeva et al. (2026), “Energy-Efficient Retrofit of Heat Exchange Networks for Oil Treatment and Stabilization Units at Oil Fields,” *Energies* 19(3), 685. DOI: https://doi.org/10.3390/en19030685. Publisher article: https://www.mdpi.com/1996-1073/19/3/685. The article's Data Availability Statement says supporting data are available upon request.

This is an oil-field preparation and stabilization unit (OPSU), not a petroleum refinery. The archived tables are published engineering values, not raw historian exports or independently measured operating time series.

## Archived transcriptions

- `streams/published-stream-table.csv`: six process streams from Table 1.
- `processed/published-exchanger-table-2.csv`: seven exchanger/utility entries from Table 2.
- `processed/published-exchanger-table-3.csv`: five entries for the evolved network from Table 3.
- `processed/published-energy-comparison-table-4.csv`: Table 4 source values preserved verbatim.
- `processed/published-economic-comparison-table-5.csv`: two economic scenarios transcribed from the publisher's HTML text extraction.
- `processed/stream-energy-balance-audit.csv`: derived CP and duty reconciliation, separate from source values.

## Stream energy-balance reconciliation

The conversion is (CP\,[kW/K] = m\,[t/h] \times Cp\,[kJ/(kg\,K)] / 3.6\). Duty is (Q = CP \times |T_t-T_s|).

- Streams 1–4 agree with source CP/duty within rounding, except small rounding differences in stream 2.
- Streams 5 and 6 report CP to only one decimal place (0.3 and 0.7 kW/K). Their published duties reproduce those rounded CP values, while mass-flow-derived CP gives lower duties. Preserve source values.
- Table 1 prints stream 4 duty as “15.373”. Interpreting this as 15,373 kW is supported by (423.5 \times |46.3-10| = 15,373.05\,kW), and by mass-flow/Cp calculation. Keep source string and interpretation flag; author workbook confirmation remains necessary.

## Exchanger area recalculation

The article gives (A = Q/(LMTD \times K \times F)), with (F=0.9).

- Table 2 recalculated areas are within 2% of published values; largest difference is about 1.68% for T5. Sum of printed rounded areas is 8,024.5 m², consistent with the paper's approximate 8,025 m².
- Table 3 recalculated areas are within 0.01% of published values. Sum of printed rounded areas is 7,980.8 m², consistent with the paper's approximate 7,981 m².
- The 6,917 m² recuperative area is not the same as total Table 2 area; the article separately reports 1,108 m² of utility exchangers.

## Table 4 energy and annual-cost inconsistencies

The Table 4 source values are preserved verbatim:
- Hot utility capacity: 177,780 kW current, 40,811 kW project, 136,969 kW saving.
- Annual energy cost: USD 3,555,660 current, USD 816,220 project, USD 2,739,380 reported saving.

The article states a hot-utility cost of USD 200 per kW-year. Dividing the annual costs by this rate implies approximately 17,778.3 kW current and 4,081.1 kW project. This is consistent with a possible factor-of-ten scale issue in Table 4 capacities, but it is only a hypothesis; source numbers are not overwritten.

The cost subtraction is independently inconsistent: 3,555,660 − 816,220 = 2,739,440 USD, which is USD 60 above the printed saving of 2,739,380 USD.

The hot-utility target is not internally consistent: the problem statement gives 4,074 kW; the results section gives 4,076 kW; the conclusion gives 4,076.1 kW; the possible Table 4 divide-by-ten interpretation gives 4,081.1 kW. Preserve all source statements separately.

## Table 5 economic results and NPV conflicts

The publisher's article HTML text extraction gives:

| Interest rate | Table 5 NPV (USD) | IRR | DPP |
|---:|---:|---:|---:|
| 15% | 9,458,333 | 63% | 3.0 years |
| 21% | 6,814,714 | 63% | 3.5 years |

The Results narrative separately gives USD 9,453,314 at 15% and USD 6,810,660 at 21%. Differences (Table 5 minus narrative) are USD 5,019 and USD 4,054, respectively. The Conclusion repeats USD 9,458,333 at 15%, but the 21% conclusion value is not identical to the Results narrative. Table 5 is transcribed from the publisher's HTML text extraction; verify the values against the source PDF/table image or author calculation workbook before selecting a canonical NPV.

## Source-data and scientific boundaries

- The article's supporting data are available upon request; the public tables are not a substitute for the underlying workbook or raw measurements.
- No timestamps or chronological operating series are archived.
- No longitudinal fouling/cleaning history or exchanger performance degradation series is supplied.
- This case is suitable as a published HEN literature case for stream-level pinch calculations, exchanger area checks, retrofit-method comparison and economic-method sensitivity, with explicit source caveats.
- It is not a refinery case, raw historian dataset or independent external validation of a new model.

## Reproducibility

Run: `python datasets/Oilfield-treatment-stabilization-2026/validate_opsu_2026.py`

The validator writes:
- `processed/computed-audit.json`
- `processed/AUTOMATED-QA.md`

CI: `.github/workflows/validate-opsu-2026.yml`.

**Disposition:** ACCEPTED AS A PUBLISHED OIL-FIELD OPSU HEN LITERATURE CASE WITH STREAM, AREA AND ECONOMIC TRANSCRIPTIONS; TABLE 4/5 SOURCE CONFLICTS OPEN; NOT RAW HISTORIAN OR FOULING-TIME-SERIES VALIDATION.
