# QA report — Rijeka refinery fouling 2025 published-summary package

**Audit date:** 2026-12-17  
**Scope:** published summary statistics, channel dictionary, geometry and source-evidence ledger. Raw time series are not archived.

## Source-reported scope
The 2025 Sensors paper reports 61,170 observations at five-minute intervals for six channels (four temperatures and two mass-flow variables) from a refinery CDU preheat-train exchanger. The six-row processed/time-series-variable-dictionary.csv records the reported channel names, units, count and interval. The paper says raw data are available from the corresponding authors on request.

## Files present and absent
Present: descriptive process-data summaries, crude-blend laboratory summaries, exchanger geometry, published metadata and a raw-data request specification.  
Absent: the 61,170 timestamped rows, exact timestamps/timezone, historian tag names, quality flags, original/imputed masks, complete event log and author-provided data dictionary.

## QA interpretation
- 61,170 is a source-reported observation count, not a count of rows stored in this folder.
- Five-minute cadence is source-reported; exact timestamp sequence and timezone are unavailable.
- Summary means/standard deviations must not be expanded into synthetic observations.
- Do not infer cleaning events from a plotted index transition without timestamps/work orders.
- Raw series and reuse terms remain author-request-only.

## Disposition
**ACCEPTED** as a published-summary and acquisition-specification package.  
**BLOCKED** for row-level fouling-model fitting, time-series validation and independent plant validation until authorized raw observations are received.
