# PINCHCO Case 23 – Bandar Imam Aromatics Plant

**Source PDF:** https://www.pinchco.com/images/site/case23-benchmarksolutionforthebandarimamaromaticsplant.pdf

**Dataset type:** published steady-state process-integration benchmark. The PDF contains 13 pages.

## Files
- `processed/streams.csv`: all 16 process streams transcribed from Table 23.1 (6 hot, 10 cold).
- `processed/utilities.csv`: flue-gas, steam, and cooling-water utility records and unit cost assumptions.
- `ENERGY-BALANCE-PRIMARY-SOURCE-REVIEW.md`: primary-source verification and exact recalculation of the three flagged rows.
- Original PDF is linked above; its binary is not yet committed.

## Source context and units
The source says the Bandar Imam Aromatics Plant was studied as a grass-roots project with simplifying assumptions. Do not describe this as a complete raw historian export.

Temperatures °C; duties kW; optimized shifts K; corrected (U f) in kW/(m² K); heat-capacity flow rates kW/K. Cost units USD/(kW·year). HEX cost: 26,600 + 4,147.5 × A^0.62.

## Source-reported benchmark
For 8,700 kW flue-gas heating, the source reports pinch caused by H2 and minimum 19 units for a system segregated at pinch. Reported pinch-analysis values include vertical area 28,414 m², criss-cross area 28,328 m², utility cost 1,170 thousand USD/year, investment cost 6,635 thousand USD/year, and total cost 7,805 thousand USD/year. Not independently reproduced.

## Energy-balance quality status
The three flagged rows have now been checked against the original publisher PDF, not just against the repository CSV:
- C4: 0.11736% mismatch between source duty and source mCp·ΔT.
- C8: 0.38001% mismatch.
- C10: 13.04442% mismatch; the source network diagrams repeat the approximately 4,594 kW duty, confirming that the discrepancy is present in the published source.
All source values remain unchanged. The C10 value is not corrected because the publication does not identify which field is wrong. See the primary-source review for calculations and handling rules.

## Status
The transcription and primary-source discrepancy investigation are complete. Numerical correction and full benchmark reproduction remain pending authoritative clarification and independent model reproduction.
