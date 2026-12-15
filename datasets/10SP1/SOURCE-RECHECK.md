# 10SP1 — second-pass source transcription check

**Checked on:** 2026-12-16  
**Source:** Daniel Declercq, *Heat exchanger network design based on physical principles and heuristics — Case 17*, Table 17.1, PDF page 1.  
**Source URL:** https://www.pinchco.com/images/site/case17-newbenchmarkforthe10sp1case2015_06_12.pdf

## Review method

The values below were transcribed again directly from the rendered source-page image, independently of the repository CSV, and then compared field-by-field with `10sp1-source-transcription.csv`. This is a second-pass machine/visual check by the current reviewer; it is **not** a second-person human review. The source image shows five hot streams, five cold streams and one cooling-utility record.

## Field-by-field comparison

| Record | Supply °C | Target °C | Duty kW | U·f kW/(m²·K) | CSV comparison |
|---|---:|---:|---:|---:|---|
| H1 | 160 | 93 | 588.93 | 1.704 | Exact match |
| H2 | 249 | 138 | 1,171.05 | 1.704 | Exact match |
| H3 | 271 | 149 | 1,532.32 | 1.704 | Exact match |
| H4 | 227 | 66 | 2,377.97 | 1.704 | Exact match |
| H5 | 199 | 66 | 2,358.09 | 1.704 | Exact match |
| C1 | 82 | 177 | 1,641.60 | 1.704 | Exact match |
| C2 | 93 | 205 | 1,556.80 | 1.704 | Exact match |
| C3 | 38 | 221 | 1,544.52 | 1.704 | Exact match |
| C4 | 60 | 160 | 762.00 | 1.704 | Exact match |
| C5 | 116 | 222 | 644.48 | 1.704 | Exact match |
| Cooling | 38 | 82 | 1,878.96 | 1.704 | Exact match |

**Comparison result:** all 44 numeric source-table cells (11 records × 4 numeric fields) match the archived CSV exactly. The record identifiers and row classes also match the source's stated structure.

## Derived values and independence

- The source table does not provide an independent measured mCp column.
- The archived `derived_mCp_kW_per_K` values are recalculated as (Q/|T_t-T_s|); they remain derived values.
- Figure 17.4 also prints the five hot- and five cold-process mCp values, which agree with the displayed two-decimal derived process-stream values.
- The cooling-utility mCp is calculated from its own duty and 38→82°C interval; it is not treated as a measured value.

## Review disposition

- **Source transcription:** PASS — exact field-by-field match on the accessible source table.
- **Second-person review:** NOT OBTAINED — do not describe this as an independent human review.
- **Impact:** the lack of a second human reviewer is a traceability limitation, but it does not prevent use as a small, publicly specified HEN software benchmark. A formal paper submission should identify the review process accurately and seek an independent co-author/reviewer check if required by the journal or project QA protocol.
