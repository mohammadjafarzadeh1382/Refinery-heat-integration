# Nynas refinery distillation-section stream table (2011)

## Primary source and study scope

Anna Gunnarsson and Carin Magnusson, *Pinch analysis of Nynas refinery — an energy efficiency study*, Master's thesis, Chalmers University of Technology, 2011.

- Official source PDF: https://publications.lib.chalmers.se/records/fulltext/142245.pdf
- Source: Table 5, printed page 22 (PDF page 32 / zero-index page 31).
- The study concerns Nynas AB in Gothenburg and focuses on the distillation area, not the complete refinery.
- Table 5 reports 22 stream segments: 15 labelled Hot and 7 labelled Cold.
- The thesis says average process data for May–August 2010 were used; the dominant 160/220 product mode was selected (reported as about 65% of operating time).
- The data gathering section names PI ProcessBook, process energy/mass balances, simulations and site measurements. The thesis also explicitly states that assumed stream data were used where measurements were unavailable or the measured span was too wide. The table does not provide row-by-row measured/estimated flags.

## Archived files

- `streams/published-stream-table.csv`: transcription of all 22 published Table 5 rows. Decimal commas are converted to decimal points for machine readability; source stream IDs, content, Hot/Cold labels, temperatures, mass flows, specific heat values and signed duties are retained.
- `streams/duty-reconciliation.csv`: derived source-table screening using `Q_calc = F × Cp × (T_target − T_start)`. It includes condensation exclusions, source-role discrepancies and screening flags. It is not a correction table.
- `../normalized/core-streams-canonical-v1.csv`: the same 22 records are included in the repository's 190-row harmonized stream table. Heat-capacity flow is calculated as published mass flow × published specific heat and is labelled as derived.

## Source-specific interpretation and QA

1. **Streams 5, 10 and 11 involve condensation.** The thesis describes Aspen HYSYS condensing-curve simulations and divides the streams into pre-condensation, condensation and post-condensation segments. Rows 5B, 10B and 11B are the condensation intervals; they are excluded from simple sensible-heat `mCpΔT` checks. The adjacent A/C segments are simulation-based representations, not direct historian CP measurements.
2. **Stream 8 is multi-component condensing.** The thesis says its specific heating value was solved through an energy balance over the stream. Its CP therefore is not independent and this row is excluded from independent CP·ΔT validation.
3. **Stream 9 has a source classification conflict.** Table 5 labels it Cold, while Figure 14 depicts stream 9 as red/hot. Its temperature falls from 110 °C to 45 °C and its published duty is negative. The canonical table provisionally classifies it as hot based on the process direction and Figure 14, while the original Table 5 label remains unchanged in the transcription. This needs source clarification.
4. **Duty reconciliation is screening only.** Among rows not excluded for phase change or source-derived CP, nine show a >1% difference between the simple `mCpΔT` calculation and the published duty (1B, 2, 4, 9, 10A, 10C, 11A, 11C and 12). Three exceed 5% (10C, 11A and 11C). Since row-level measured/estimated provenance is absent and some streams are simulation-derived, these flags do not prove an independent measurement error.
5. Original published numbers are not changed to force a balance. The raw transcription, derived CP and QA screen remain separate.

## Research suitability and limitations

Suitable as an additional real-refinery published stream case for parser checks, stream classification, composite-curve construction, pinch targeting and source-data QA. It is **not** a raw historian export, not a full-site refinery inventory and not a substitute for the unavailable Preem/CIT workbook, chronological Rijeka series or REF-X historian data.

Table 5 does not provide a complete row-level record of pressure, stream composition, exchanger instrument tags, uncertainty bounds or source measurement status. Do not infer missing properties or silently reclassify source rows.

## Licence and redistribution

The thesis record does not state a specific open-data licence for Table 5. The thesis remains subject to its original copyright. Cite the source and verify reuse permission before redistributing this transcription outside the research repository or using it commercially.
