# Kaduna Refinery and Petrochemical Company — Vacuum Distillation Unit (2021)

## Primary source

Mohammed Nasiru Bello and Sadiq Ali Zangeri (2021), “Pinch Analysis of Vacuum Distillation Unit of Kaduna Refinery and Petrochemical Company,” IOSR Journal of Engineering, Vol. 11, Issue 8, Series II, pp. 20–26 (August 2021).

- Publisher PDF: https://www.iosrjen.org/Papers/vol11_issue8/Series-2/D1108022026.pdf
- Source table: Table 1, printed page 21.
- Process boundary: vacuum distillation unit of Kaduna Refinery and Petrochemical Company (KRPC), Nigeria.
- Table 1 reports four hot and four cold streams.
- The article says thermodynamic data were obtained from the unit PFD; it also discusses operating data, laboratory data, Aspen HYSYS and Aspen Energy Analyzer.

## Archived files

- `streams/published-stream-table.csv`: all eight Table 1 rows, preserving source and shifted temperatures, original CP units and enthalpy-change magnitudes; normalized kW and kW/K fields are separate.
- `validation/stream-duty-reconciliation.csv`: non-destructive arithmetic check using the source formula.

## Unit conversion

The source expresses heat-capacity flow and enthalpy change in million kJ/(h K) and million kJ/h. The normalized fields multiply these values by 1000000/3600 to convert to kW/K and kW. Original source values remain in separate columns. The shifted temperature columns correspond to the paper's initial DeltaTmin of 10 degrees C (five-degree shift on each side).

## Data quality and provenance

1. After correction of the audit column mapping, all eight published enthalpy changes match CP times the absolute interval within 0.3341% (maximum). The check uses original, unshifted endpoints and original source CP. Shifted temperatures are reserved for DeltaTmin targeting.
2. The article explicitly defines enthalpy change as CP times the temperature difference and describes the heat duties as estimated from the PFD-derived stream data. These values are formula-dependent, not independent duty measurements. These are source-formula values, not independent calorimetric measurements.
3. All eight records are marked as derived/non-independent in the canonical audit summary. The small residuals are arithmetic consistency checks only.
4. Row-level historian tags, timestamps, uncertainty bounds, compositions and measured-versus-estimated flags are not published.
5. No explicit open-data licence was identified in the paper. Cite the work and verify reuse permission before redistribution beyond the research archive.

## Published targets (context only)

At initial DeltaTmin of 10 degrees C, the paper reports minimum hot and cold utilities of 4.126e7 and 1.808e7 kJ/h. At its reported optimum DeltaTmin of 25 degrees C, the targets are 4.962e7 and 2.644e7 kJ/h, with reported TAC around 1.663e6 USD/year. These values are source-reported context, not independently reproduced results.

## Research suitability

Suitable as an additional named-refinery published VDU stream case for pinch-targeting, composite-curve, unit-conversion and source-reconciliation tests. It is not a raw historian export or a direct duty-measurement validation set.

## Citation

Bello, M.N., and Zangeri, S.A. (2021). “Pinch Analysis of Vacuum Distillation Unit of Kaduna Refinery and Petrochemical Company.” IOSR Journal of Engineering, 11(8), Series II, 20–26.
