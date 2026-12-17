# Algiers refinery fouling evidence family

**Status:** source-review complete for five linked publications; raw time-series not acquired; not eligible for independent industrial model validation.

This is an evidence/metadata record, not a raw-data archive. It contains no fabricated or reconstructed historian observations.

## Asset and publication lineages

- Early E101: E101 CBA and E101 FED are described in Harche et al. (2014) and Harche et al. (2016). Exact row-level overlap is unresolved.
- E102: Harche and Mouheb (2022) explicitly monitor the E102 exchanger battery in the same refinery. Treat as a separate equipment lineage.
- E101 CBA 2019: Kouidri et al. (2025) in Eng and Advances in Mechanical Engineering report the same 290-day date range and three shells in series. Treat as one likely overlapping campaign pending raw-row crosswalk.

## Core files

- SOURCE-LINEAGE-REVIEW-2026-12-17.md: full source-by-source lineage and scientific QA audit.
- DATA-AVAILABILITY-AND-REQUEST-STATUS.md: what is and is not present; exact acquisition blockers.
- Related literature audit: literature/ALGIERS-REFINERY-FOULING-LINEAGE-AUDIT-2026-12-17.md.
- Request draft: requests/13_ALGIERS_E101_CBA_2019_DATA_AND_UNIT_CLARIFICATION.md.

## Use restrictions

Published values may be used only with source attribution, explicit data-class labels and their stated limitations. Do not treat calculated Rf as a directly measured sensor channel. Do not merge flow rates or resistance values across the 2025 papers until unit bases and tag lineage are reconciled. The license attached to a paper does not automatically license the underlying refinery historian.

## Additional primary-source re-check (2026-12-17)

The SAGE 2025 paper contains an internal flow-range discrepancy: Table 2 and the Table 3 narrative give different MFC and MFH intervals. It also mentions E102 CBA in the process narrative while identifying E101 CBA as the experimental cell. See `literature/ALGIERS-BRAZIL-FOULING-CROSSCASE-AUDIT-2026-12-17.md`. These differences remain unresolved; do not harmonize or merge ranges.
