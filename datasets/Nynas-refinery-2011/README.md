# Nynas refinery distillation-area stream data (2011 thesis)

## Source

Anna Gunnarsson and Carin Magnusson (2011), *Pinch analysis of Nynas refinery – an energy efficiency study*, Master's thesis, Chalmers University of Technology, Göteborg, Sweden.

- Source PDF: https://publications.lib.chalmers.se/records/fulltext/142245.pdf
- Source stream table: Table 5, printed page 22.
- Site / process: Nynas AB, Gothenburg refinery, distillation section.
- The thesis record does not state an explicit CC/open-data licence; retain attribution and verify reuse permission before external redistribution.

## Archived stream transcription

Table 5 is transcribed to `streams/published-stream-table.csv` with 22 segment rows:
- 15 rows labelled Hot and 7 labelled Cold in the original table.
- 16 hot and 6 cold process roles after the explicitly flagged provisional normalization of stream 9.
- The original source label is never overwritten. Segment 9 (VD gas) is labelled Cold in Table 5, has 110°C → 45°C and signed Q = −83 kW, but Figure 14 depicts it as a red/hot line. It remains a source conflict pending clarification.

The duty reconciliation is stored in `streams/duty-reconciliation.csv`. The current canonical cross-dataset stream file `datasets/normalized/core-streams-canonical-v1.csv` has 223 data rows in total, including exactly 22 Nynas records (the previous 190-row note was incorrect).

## Source-data provenance

The thesis describes average process data collected from 5 May until August 2010 and reports that the 160/220 operating mode was active for about 65% of operating time. Its later uncertainty discussion describes using an average value for one summer month and one operating mode. These descriptions are not fully reconciled in the source; the archive therefore treats the data as published averages for a selected operating condition, not a time series or an unequivocal four-month mean.

The data sources are mixed:
- PI ProcessBook / process data for several plant stream segments.
- Aspen HYSYS condensing-curve simulation for segments 5A/5B/5C, 10A/10B/10C and 11A/11B/11C.
- Segment 8's specific heating value is derived from a process energy balance for a multicomponent condensing stream.

Segments 5B, 10B and 11B are phase-change intervals and are excluded from the simple sensible-duty m·Cp·ΔT screening. Segment 8 is excluded from independent CP-duty screening because its specific heating value is source-derived. These records remain in the source table and canonical store; exclusion applies only to the stated validation screen.

## Validation

Run:
`python datasets/Nynas-refinery-2011/validate_nynas_streams.py`

The dedicated GitHub Actions workflow is `.github/workflows/validate-nynas-refinery.yml`. It validates source row structure, provenance flags, the canonical 22-row mapping and arithmetic screening. Outputs are uploaded as a workflow artifact:
- `validation/validation-summary.json`
- `validation/QA-REPORT.md`
- `validation/stream-screen-recalculation.csv`

The m·Cp·ΔT comparison is a consistency check, not independent measurement validation. Among 18 eligible rows, nine differ from the printed duty by more than 1%, and three by more than 5%. The affected rows and exclusions are explicitly listed in the report.

## Scientific-use boundary

This is a useful published distillation-section case for Pinch analysis, stream-classification tests, canonical-data integration and provenance-aware quality screening. It is not raw PI historian data, does not include timestamps or longitudinal variation, and is not suitable as a fouling/cleaning time series. Some rows are simulated and one specific-heat value is derived.

See `SCIENTIFIC-SUITABILITY-REVIEW.md` for the detailed interpretation, period ambiguity, stream 9 conflict, provenance classes and limitations.


## PTA full-table regression (2026-12-19)

The 22-row Table 5 segment inventory is now exercised by the segmented PTA engine. The run derives heat-capacity flow from the table's published mass flow and mass-specific Cp, retains the original source Hot/Cold label, and normalizes role from temperature direction for the calculation. Stream 9 remains flagged as a source-label conflict. The 10°C ΔTmin is an explicit analysis scenario, not a source-reported optimum.

Segments 5B, 10B and 11B remain finite-span high-CP HYSYS-simulated records; they are not silently reclassified as exact isothermal latent segments. The new engine's exact isothermal event support is tested separately using the NRCan BFW sensible/latent steam split.

Run:
```bash
python -m pytest -q tests/test_nynas_pta_benchmark.py
python scripts/run_nynas_pta_benchmark.py --dtmin 10
```

The Nynas full-table PTA is a distillation-area stream-segment analysis, not a full refinery HEN topology or raw Historian validation. The independent numerical oracle is a separate test implementation, not a third-party solver. Hosted CI verification is pending until the workflow run executes the new tests and runner successfully.
