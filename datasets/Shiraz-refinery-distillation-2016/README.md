# Shiraz Oil Refinery distillation-unit preheat section (2016)

## Primary source

J. Khorshidi, E. Zare and A.R. Khademi (2016), “Analysis of Heat Exchanger Network of Distillation Unit of Shiraz Oil Refinery,” *International Journal of Energy and Power Engineering*, Vol. 10, No. 9, pp. 1269–1276 (PDF-printed pagination; publisher metadata elsewhere lists 1277–1284).
- Officially indexed PDF: https://zenodo.org/records/1128147/files/10006068.pdf
- Source stream table: Table I, printed p. 1270.
- Existing exchanger schedule: Table III, printed p. 1271.
- The study identifies the case as the preheat section of Shiraz Oil Refinery's distillation unit in Iran.

## Archived files

- `processed/published-stream-table.csv`: seven stream rows (five hot, two cold), with original source fields including FCP, published heat duty and the printed `h` field.
- `processed/existing-network-exchangers.csv`: six existing exchanger records from Table III, including terminal temperatures, source U, duty, area and capital cost.
- `validation/stream-duty-provenance-check.csv`: arithmetic comparison of FCP·|ΔT| with source Q and explicit marking that Q was calculated by the authors from operating data.

## Source-data provenance

The authors state that they used real operating plant data to obtain stream temperatures and flow information, and calculated the stream heat duties. The data were extracted after reviewing the refinery PFDs and files. Thus the reported temperatures and FCP are source-reported operating/design inputs, but the Q values are not independent measured duties. The archive retains them as published and labels the duty provenance accordingly.

## Source-data quality observations

1. All seven source duties agree closely with FCP·|ΔT|, with a maximum arithmetic difference of approximately 0.01683%. The differences are small and consistent with printed precision.
2. Table I prints the column `h` with unit label `kW/m²°C`; values range from 76.09 to 1141.98. This unit is unusually large for a convective coefficient and is preserved literally without converting it or treating it as overall U.
3. Table III separately reports overall exchanger U in W/m²°C, areas and capital costs. These fields are kept in a separate exchanger schedule; they are not merged with Table I's `h` field.
4. The stream table lists five hot and two cold streams; the source describes the case as a threshold problem with no utilities in the existing network and a reported optimum `ΔTmin = 22.3 °C`.
5. The reported network schedule contains six exchangers. H4 is represented through two sequential temperature intervals in the exchanger schedule; do not treat each exchanger-side interval as a new independent physical stream.
6. No full historian file, timestamped plant export, row-level uncertainty or measured/estimated flags are supplied.

## Research use

This is a refinery-specific published operating-data case suitable for reproducing the seven-stream targeting problem and checking an existing six-exchanger network. It is not a raw historian export. The source paper does not state an explicit open-data licence; cite the article and verify rights before redistribution or commercial use.

## Source citation

Khorshidi, J., Zare, E., and Khademi, A.R. (2016). “Analysis of Heat Exchanger Network of Distillation Unit of Shiraz Oil Refinery.” *International Journal of Energy and Power Engineering*, 10(9), 1269–1274.


## Detailed QA update — 17 December 2026

A reproducible engineering audit is now available in `QA-REPORT.md` and `validate_shiraz_hen.py`. It confirms:
- Seven stream rows (five hot, two cold); FCP × endpoint temperature span reproduces source Q within 0.01683%.
- Hot/cold stream duty totals are 25,813.2/25,813.4 kW; the 0.2 kW residual is consistent with printed precision. Six exchanger schedule duties sum to 25,813.2 kW.
- LMTD-based area reproduction agrees with all six reported areas within 0.038 m².
- The Table II capital-cost formula reproduces E101–E105. E129's reported cost matches three 230 m² units (E129 A/B/C) rather than one 690 m² unit; this grouped interpretation is supported by Figure 2 and cost arithmetic, while the article's "six heat exchangers" wording is retained as a schedule-entry count.
- An unresolved segment-level issue remains: applying global stream FCP to each Table III exchanger-side temperature interval produces discrepancies as large as 1,156.9 kW, even though stream/network total duties reconcile closely. These are documented in `validation/exchanger-side-duty-consistency.csv`; no source values are corrected.

The case remains a published steady-state benchmark, not raw Historian or independent measured-duty validation.
