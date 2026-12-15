# Nynas refinery distillation-section stream table (2011)

## Source and scope

Anna Gunnarsson and Carin Magnusson, *Pinch analysis of Nynas refinery — an energy efficiency study*, Master's thesis, Chalmers University of Technology, 2011.

- Source PDF: https://publications.lib.chalmers.se/records/fulltext/142245.pdf
- Source table: Table 5, printed page 22 (PDF page 32 / page index 31).
- The thesis studies Nynas AB, a Swedish refinery, and focuses on the distillation area. The authors state that process data were gathered from the plant's PI ProcessBook, energy/mass balances, simulations and site measurements.
- The thesis reports 22 stream records in Table 5: 15 labelled Hot and 7 labelled Cold.

## Archived files

- `streams/published-stream-table.csv`: faithful transcription of all 22 Table 5 rows. Decimal commas have been normalized to decimal points; values, stream labels, direction labels and signed duties are retained as printed.
- `streams/duty-reconciliation.csv`: derived screening check using (Q_{calc}=\dot m C_p(T_{target}-T_{start})). The source duty is never overwritten.

## Data quality findings

The thesis states that average process data were collected for May–August 2010, for the most frequent product mode (160/220; reported as 65% of operating time). It describes inputs from PI ProcessBook, process energy/mass balances, simulations and site measurements. It also explicitly says assumed stream data were used where measurements were unavailable or too broad. Therefore the source does not establish row-level measured-versus-estimated provenance for all 22 records.

1. Stream 9 is labelled `Cold`, although its listed temperature decreases from 110 °C to 45 °C and its published duty is negative. The source classification is preserved and flagged; it has not been silently corrected.
2. Rows 10C, 11A, 11B and 11C exceed a 5% relative difference between the simple (\dot m C_p\Delta T) check and the published signed duty. Several of these duties are very small, so rounding can inflate relative error; 11B also has a noticeable absolute difference. These rows require source-level clarification before they are used for strict independent balance validation.
3. All original source values remain unchanged in the transcription. The reconciliation file is a derived QA screen, not a correction table.

## Important boundaries

- This is a **published table transcription**, not a raw historian export.
- It covers the studied distillation section, not all Nynas refinery units.
- Some process values in the thesis were obtained from the plant PI system and site measurements, while other values may have been calculated or estimated. The source discusses those uncertainties; the row-level basis is not fully encoded in Table 5.
- The thesis does not state an explicit open-data licence for reuse. The source report remains subject to its original copyright. Cite the thesis and verify reuse rights before republication or redistribution.

## Research use

Suitable as an additional real-refinery stream case for checking parsers, stream classification, composite-curve construction and pinch-target calculations. Do not treat it as a 22-row independent raw-measurement historian dataset or as a substitute for the unavailable Preem full-site workbook, Swedish 212-stream file, Rijeka time series or REF-X historian data.
