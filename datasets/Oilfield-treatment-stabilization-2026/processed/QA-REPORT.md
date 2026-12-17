# OPSU 2026 — published stream and exchanger table transcription QA

## Source and classification

Kaldybayeva et al. (2026), “Energy-Efficient Retrofit of Heat Exchange Networks for Oil Treatment and Stabilization Units at Oil Fields,” Energies 19(3), 685. DOI: https://doi.org/10.3390/en19030685. The article describes an oil-field preparation and stabilization unit (OPSU), not a petroleum refinery. The article's Data Availability Statement says supporting data are available upon request.

The stream and exchanger tables below are published engineering table transcriptions, not raw historian exports and not independently measured operating time series. The stream table is reproduced in the article text and the exchanger tables were transcribed from the publisher's indexed table content. Original source strings are preserved where notation is ambiguous.

## Archived transcriptions

- streams/published-stream-table.csv — six hot/cold process streams from Table 1.
- processed/published-exchanger-table-2.csv — seven exchanger/utility entries from Table 2.
- processed/published-exchanger-table-3.csv — five entries for the evolved network from Table 3.
- processed/published-energy-comparison-table-4.csv — Table 4 source values preserved verbatim.
- processed/stream-energy-balance-audit.csv — derived CP and duty reconciliation, kept separate from source values.

## Independent stream calculations

The mass-flow heat-capacity-flow conversion is CP [kW/K] = mass flow [t/h] × Cp [kJ/(kg K)] / 3.6. Duty is Q = CP × absolute temperature change.

- Streams 1–4 agree with source CP/duty within rounding, except for small rounding differences in stream 2.
- Streams 5 and 6 report CP to only one decimal place (0.3 and 0.7 kW/K). Their published duties reproduce those rounded CP values, while mass-flow-derived CP gives lower duties. Do not overwrite source values.
- Table 1 prints the stream 4 duty as “15.373”. Interpreting this as 15,373 kW is supported by CP × ΔT (423.5 × 36.3 = 15,373.05 kW) and by the stream's mass-flow/Cp calculation. The printed source string remains preserved and the interpretation is explicitly flagged for author/workbook confirmation.

## Exchanger area calculation

The article gives A = Q / (LMTD × K × F), with F = 0.9. Recalculation of Table 2 and Table 3 areas reproduces the printed areas within rounding (largest discrepancy in Table 2 is about 1.68% for T5; the remaining entries are near or below 0.2%). The Table 3 areas are reproduced to substantially better than 0.01%.

## Material source inconsistencies

1. **Table 4 hot-utility scale:** the printed capacities 177,780 / 40,811 / 136,969 kW are ten times the likely values 17,778 / 4,081.1 / 13,696.9 kW implied by the annual cost rows and the article's stated hot-utility cost of USD 200 per kW-year. Source values are retained unchanged; the possible scale interpretation is not substituted.
2. **Table 4 annual cost arithmetic:** USD 3,555,660 minus USD 816,220 equals USD 2,739,440, not the printed saving USD 2,739,380 (difference USD 60).
3. **Project hot-utility target:** the article reports approximately 4,076–4,076.1 kW in the discussion/conclusion, while the possible scale-normalized Table 4 project value is 4,081.1 kW. This 5 kW difference remains unresolved.
4. **Heat-transfer area wording:** Table 2 reports total area about 8,025 m², including 1,108 m² of utility exchangers; the 6,917 m² value refers to recuperative exchangers. The conclusion's wording can be read as if 6,917 m² were the total.
5. **Economic NPV:** the discussion and conclusion report slightly different NPV figures for the evolved network at both 15% and 21% discount rates. Do not use a single value without checking the publisher PDF/author calculation workbook.
6. Table 5 is image-only in the accessible HTML extraction and has not been transcribed.

## Scientific use

Accept as a published industrial HEN case for method comparison and algorithmic benchmarking, but classify it as oil-field treatment/stabilization rather than refinery. It can support stream-level pinch/HEN calculations from the published six-stream table, with explicit caveats. It is not raw plant historian data, does not support fouling progression or time-series model validation, and is not an independent external validation of any new model.

The publisher states that the supporting data are available upon request. The next acquisition step is to request the original stream-data workbook, full-precision values, Table 5 source and calculation files from the corresponding author. No missing data have been invented.
