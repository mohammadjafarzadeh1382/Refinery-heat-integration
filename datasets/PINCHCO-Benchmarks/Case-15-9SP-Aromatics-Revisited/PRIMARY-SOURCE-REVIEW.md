# PINCHCO Case 15 — primary-source review and audit reclassification

**Primary source:** Daniel Declercq, *Case 15 – The 9SP Aromatics Plant revisited using an improved tick-off procedure*, publisher PDF: https://www.pinchco.com/images/site/case15-improvedtick-offprocedure(9sp-aromaticsplantrevisited)v2.pdf

**Primary location:** Table 15.1, PDF page 2 (printed page 2). The table reports supply temperature, target temperature, heat duty, shift, heat-transfer coefficient and stream description. It does **not** report an independent (mCp) / heat-capacity-flow column.

## Finding

The repository's earlier `streams.csv` contained an `mCp_kW_K` column with values that exactly equal (Q/|T_s-T_t|) for all nine streams. Those values were therefore derived from the same source heat duty and endpoint temperatures, not independently reported in Table 15.1. The previous audit incorrectly classified the nine rows as direct `reported_Q_and_CP` checks.

This is a provenance/classification error, not evidence that the source heat duties are numerically wrong. The source values for (Q), (T_s), and (T_t) are retained unchanged. The CP values are retained as derived values but the field is now explicitly named `mCp_kW_K_derived_from_Q_deltaT`.

## Corrected treatment

- All 9 rows are reclassified as `CP_DERIVED_FROM_SOURCE_Q_AND_TEMPERATURES`.
- Their status is `NOT_INDEPENDENTLY_CHECKABLE`.
- Their calculated Q and relative-difference fields are blanked in the audit detail; a circular identity is not reported as validation.
- The canonical table's `cp_basis` is changed to `derived_from_heat_duty_and_temperature_range`.
- No published values have been silently corrected or overwritten.

## Consequence for the 180-row audit

The nine Case 15 rows are removed from the direct arithmetic-check population. The updated summary has 128 direct source CP/Q checks and 51 derived/non-independent rows, plus one row with missing/other prerequisites. This correction reduces the apparent pass count by nine; it does not change the three known source-table discrepancies in PINCHCO Case 23.

## Reproducibility boundary

The central 180-row arithmetic audit has been recalculated from the archived source-table transcriptions and the provenance correction above. Publisher PDFs were directly inspected for PINCHCO Cases 8, 9, 10, 15, 20, 23 and 24, and Case 25; the 2022 Zawiya CDU and 2021 Kaduna VDU papers were also inspected. The remaining source groups still require direct binary/page-level re-extraction before the entire 180-row audit can be described as fully primary-source re-transcribed. The current rerun therefore closes the complete arithmetic recalculation and fixes the discovered provenance error, but does **not** claim complete independent verification of every original PDF/table.

## Reuse note

The publisher PDF is linked rather than copied into the repository. Cite the source and verify redistribution terms before republishing its table.
