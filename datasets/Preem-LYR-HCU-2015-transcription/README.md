# Preem Lysekil HCU – published appendix data transcription (2015)

## Source and scope
Cristina Murcia Mayo (2015), *Process Stream Data Analysis: Data Reconciliation and Gross Error Detection for Process Integration Studies*, Master's thesis, Chalmers University of Technology. © Cristina Murcia Mayo 2015.
- Public source PDF: https://upcommons.upc.edu/server/api/core/bitstreams/836b6916-707b-453f-8fed-86b033e67bb4/content
- Data source is identified by the thesis as the Hydrocracker Unit (HCU) of Preem's Lysekil refinery.
- Table 9.1 is in Appendix 9.1 (printed p.59); Table 9.2 follows (printed pp.59–60).

This folder is a **source-table transcription**, not a copy of the complete Preem refinery workbook and not a plant historian time series. The thesis says the HCU network was reduced for the thesis analysis; it also states that not all streams and units in the wider system were included in that analysis. Do not equate this subset with the 2013 full-refinery workbook described in `datasets/Preem-LYR-2013/`.

## Files
- `streams-table-9-1-source-transcription.csv`: 19 stream rows from Table 9.1, including source temperatures, duty, the source `ΔT` column and reported `FCP`.
- `temperature-measurements-table-9-2-source-transcription.csv`: 32 temperature measurement rows from Table 9.2, including the measured-value literal, lower/upper bounds and source FCP.

## Fidelity and unresolved source issues
1. Numeric source entries are transcribed as printed. Multiple readings separated by slash (T5, T7, T14 and T26) remain in one literal text field; no averaging, selection or reconciliation has been applied.
2. Two stream-name strings (`810-5B` and `810-16`) appear truncated in the available text extraction. They are retained literally rather than expanded by guesswork. Check against the source PDF before using those names in a publication.
3. Table 9.1's `ΔT [°C]` column values (10 or 15) are retained verbatim. They do not equal `|Ttarget − Tstart|` for the rows. The derived endpoint temperature span is stored separately.
4. Table 9.1 and Table 9.2 print the FCP unit as `[MJ/Kg]`. The thesis' notation section describes FCp as heat-flow capacity with unit `[MJ/s °C]`. These labels conflict. The source value is preserved unchanged; this repository does not silently correct the printed unit.
5. The reported FCP numbers numerically correspond to `Q [MW] / |Ttarget − Tstart| [K]` for Table 9.1 rows. A separate `mCp_MW_per_K_derived` column documents that numerical calculation and is explicitly labelled derived; it does not resolve the source's unit-label inconsistency.
6. The Table 9.2 caption says highlighted streams are unavailable measurements replaced by estimates. The table's highlighting could not be established reliably from the extracted text. Therefore the row-level estimate flag is deliberately `NOT_ASSESSED_FROM_TEXT_EXTRACTION`; do not infer which measurements are estimates from this transcription.
7. The thesis abstract says that of 32 temperature measurements, all reconciled values except two were within specified bounds and that gross errors were confirmed for two. The CSV contains the source measurements and bounds, not the thesis' reconciled outputs.

## Data quality and permitted use
- Classification: published source-table transcription of refinery-provided HCU data; steady-state case-study inputs, not time series.
- No pressure, composition, mass-flow, density, viscosity, thermal-conductivity or full thermodynamic-property data are added because they are not present in these two tables.
- No missing field has been inferred or imputed.
- Cite the thesis and its author. The thesis is © 2015 Cristina Murcia Mayo; this repository links to the source rather than redistributing the PDF. Confirm applicable permissions before reusing substantial source material or publishing a re-packaged version.

## Reproducible checks
`validate_hcu_transcription.py` checks the expected row counts and verifies the reported FCP numbers against the independently calculated numerical ratio Q/absolute endpoint temperature span. This check is numerical consistency only; it is not an independent field validation.


## Cross-source lineage audit against Preem LYR Part II (2014)

A row-level crosswalk was completed against Åsblad et al. (2014), Table 5 (ICR 810):
- **19/19** Table 9.1 stream rows match one-to-one by stream identity and source labels.
- All 19 inlet temperatures and all 19 target temperatures agree after rounding the 2015 thesis values to the integer precision printed in the 2014 report.
- **18/19** duties agree after rounding the 2015 thesis values to 0.1 MW. One exception is stream 810-5B: 2014 prints 23.3 MW, while the 2015 thesis prints 23.36435 MW (which rounds to 23.4 MW). The 0.06435 MW discrepancy is preserved, not silently reconciled.
- Crosswalk: `datasets/Preem-LYR-2013/part-ii-2014/ICR-810-2014-vs-HCU-2015-LINEAGE-CROSSWALK.csv`.

This confirms that the two publications contain the same 19-row ICR/HCU stream set to a high degree of numerical agreement. They are **not independent datasets**. The 2015 thesis provides greater numeric precision for most rows and adds a separate 32-reading temperature-measurement table, but does not provide timestamps or a historian series.

See `QA-REPORT.md` for the detailed comparison, the 810-5B exception and data-use boundary.
