# Scientific suitability review — OPSU oil treatment and stabilization HEN case (2026)

**Review date:** 17 December 2026  
**Primary source:** Kaldybayeva, B.; Khussanov, A.; Ulyev, L.; Kenzhebekov, D.; Janabayev, D.; Chernyshov, M. (2026). “Energy-Efficient Retrofit of Heat Exchange Networks for Oil Treatment and Stabilization Units at Oil Fields.” *Energies*, 19(3), 685.  
**DOI:** https://doi.org/10.3390/en19030685  
**Publisher article:** https://www.mdpi.com/1996-1073/19/3/685  
**Publication date:** 28 January 2026  
**License:** Creative Commons Attribution (CC BY), as stated on the publisher article page. Preserve attribution and license notices when redistributing adapted transcriptions.  
**Disposition:** ACCEPTED AS A PUBLISHED OIL-FIELD OPSU HEN LITERATURE CASE; NOT A PETROLEUM REFINERY CASE; NOT RAW HISTORIAN OR FOULING-TIME-SERIES DATA.

## 1. Case identity and classification

The article models a separator-type oil preparation and stabilization unit at an oil field with nominal crude-oil capacity around 4 million tonnes per year. The process includes separators, electric dehydration, produced water, associated petroleum gas, line heaters, combustion air, flue gas and heat-exchange equipment.

This is an upstream oil-field treatment / stabilization facility. It must not be counted as a petroleum refinery or refinery-unit case in the research inventory. It is valuable as an adjacent industrial HEN case for method transfer and algorithmic benchmarking.

## 2. Public source and data availability

The article is openly accessible and its publisher page states CC BY licensing. Its Data Availability Statement says supporting data are available upon request. Therefore the public article tables can be transcribed with attribution, but they are not a replacement for the underlying full-precision author workbook or raw measurements.

The publisher's article HTML text extraction exposes Tables 1–5. Table 5 is now transcribed from the HTML text extraction; the transcription should still be checked against the PDF/table image or author calculation workbook before NPV values are treated as high-precision ground truth.

## 3. Archived table inventory

| Source table | Archived content | Record count |
|---|---|---:|
| Table 1 | Process stream data | 6 |
| Table 2 | Exchanger / utility design data | 7 |
| Table 3 | Evolved HEN exchanger data | 5 |
| Table 4 | Energy comparison | 2 indicators |
| Table 5 | Economic comparison | 2 interest-rate scenarios |

The stream inventory includes three hot and three cold process streams. Table 2 includes five recuperative exchangers and two cooling-water utility exchangers; Table 3 contains the evolved configuration after T4 and T5 are removed.

## 4. Stream-data arithmetic

The independent conversion is:

`CP [kW/K] = mass flow [t/h] × Cp [kJ/(kg K)] / 3.6`

and:

`Q [kW] = CP × |Tout − Tin|`

- Streams 1–4 agree with source CP/duty within rounding; stream 2 has a small CP rounding difference.
- Streams 5 and 6 have source CP rounded to one decimal place (0.3 and 0.7 kW/K). The source duty is reproduced by the rounded CP, while mass-flow-derived CP gives lower duties. Preserve the published values and flag the precision limitation.
- Table 1 stream 4 prints duty as “15.373”. The published CP of 423.5 kW/K and temperature rise of 36.3°C imply 15,373.05 kW. The repository preserves the source string and the interpreted value 15,373 kW, but author workbook confirmation remains desirable.

## 5. Exchanger-area reproduction

The article gives:

`A = Q / (LMTD × K × F)`, with `F = 0.9`.

- Table 2: all seven recalculated areas are within 2% of published areas. The largest difference is about 1.6766% for T5. Sum of printed rounded areas is 8,024.5 m², consistent with approximately 8,025 m² in the article.
- Table 3: all five recalculated areas are within 0.01%. Sum of printed rounded areas is 7,980.8 m², consistent with approximately 7,981 m².
- The article distinguishes 6,917 m² of recuperative area from 1,108 m² of utility exchanger area; these should not be conflated with the total Table 2 surface area of approximately 8,025 m².

## 6. Table 4 energy / cost inconsistencies

Source Table 4 values are preserved verbatim:
- Hot utility capacity: 177,780 kW current; 40,811 kW project; 136,969 kW saving.
- Annual energy cost: USD 3,555,660 current; USD 816,220 project; USD 2,739,380 reported saving.

The article states a hot-utility price of USD 200 per kW-year. Dividing annual costs by that price implies 17,778.3 kW current and 4,081.1 kW project. This strongly suggests a factor-of-ten scale issue in the Table 4 hot-utility capacity row, but divide-by-ten values remain an interpretation, not a correction to source data.

The cost arithmetic is also inconsistent: 3,555,660 − 816,220 = 2,739,440 USD, which is USD 60 above the reported saving of USD 2,739,380.

The target hot utility appears in different article sections as:
- 4,074 kW in the problem statement (prior target study);
- 4,076 kW in the results section;
- 4,076.1 kW in the conclusion;
- 4,081.1 kW implied by the project annual cost divided by USD 200/kW-year.

The article also reports current hot utility as “17.778 kW” in the prose. In context with annual cost, the likely intended scale is 17,778 kW, but the original text is retained.

## 7. Table 5 economic results and NPV discrepancies

Publisher HTML Table 5 transcription:

| Interest rate | NPV (USD) | IRR | DPP |
|---:|---:|---:|---:|
| 15% | 9,458,333 | 63% | 3.0 years |
| 21% | 6,814,714 | 63% | 3.5 years |

The Results narrative separately gives NPV USD 9,453,314 at 15% and USD 6,810,660 at 21%. Differences (Table 5 minus Results narrative) are USD 5,019 and USD 4,054. The Conclusion repeats USD 9,458,333 at 15%, but does not resolve the 21% discrepancy.

Both source locations are stored separately. Do not select one as canonical NPV without the author's underlying calculation workbook or confirmation.

## 8. Scientific suitability

**Suitable for:**
- published industrial HEN literature case comparisons;
- six-stream pinch / composite-curve / grid-diagram test cases, subject to source flags;
- exchanger-area calculation and HEN retrofit algorithm regression;
- comparison of base and evolved HEN configurations;
- economic-sensitivity and source-consistency testing.

**Not suitable for:**
- raw historian ingestion or timestamp-level ML;
- longitudinal operating-trend analysis;
- fouling progression, cleaning-event or heat-transfer-degradation modelling;
- claims of independent validation against measured plant operation;
- inclusion in petroleum-refinery-only stream inventories.

The article provides no chronological historian export, raw sensor series, uncertainty bounds, full operating history, fouling/cleaning labels or complete source calculation workbook in the public tables.

## 9. Reproducibility and files

- Stream source: `streams/published-stream-table.csv`
- Table 2: `processed/published-exchanger-table-2.csv`
- Table 3: `processed/published-exchanger-table-3.csv`
- Table 4: `processed/published-energy-comparison-table-4.csv`
- Table 5: `processed/published-economic-comparison-table-5.csv`
- Validator: `validate_opsu_2026.py`
- Machine output: `processed/computed-audit.json`
- Human QA: `processed/AUTOMATED-QA.md` and `processed/QA-REPORT.md`
- CI workflow: `.github/workflows/validate-opsu-2026.yml`

CI run 50010848189 completed successfully. It executed the Python stream and exchanger checks, generated and uploaded the computed audit, and committed reproducible QA outputs. The run is a code/arithmetic validation, not a reproduction of Pinch 2.02, the evolutionary algorithm or the authors' economics.

## 10. Next acquisition step

Request from the corresponding author:
1. original full-precision stream and HEN calculation workbook;
2. source files used to produce Table 1 and the grid diagrams;
3. Table 5 NPV/IRR/DPP calculation workbook for both discount rates;
4. confirmation of Table 4 hot-utility capacity scale and the USD 60 annual-cost discrepancy;
5. confirmation of stream 4 duty notation “15.373”.

No missing or disputed value has been silently fabricated or substituted.

**Final gate:** CLOSED FOR PUBLISHED-TABLE TRANSCRIPTION AND REPRODUCIBLE ARITHMETIC QA; OPEN FOR AUTHOR-SOURCE RECONCILIATION OF TABLE 4/5 AND STREAM 4; NOT RAW HISTORIAN; NOT A REFINERY CASE; NOT FOULING-TIME-SERIES VALIDATION.
