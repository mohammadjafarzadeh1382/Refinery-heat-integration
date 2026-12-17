# QA report — Japan four-refinery fouling evidence

**Date:** 2026-12-17  
**Scope:** published source evidence only; no raw historian rows.

## Deterministic checks

- Four site-level case counts: 14, 12, 3, 2.
- Aggregate: 31 reported data sets.
- Correlation magnitude ranges retained as printed; the relationship is negative.
- Four maximum crude temperatures retained in kelvin.
- U and both Rf definitions are explicitly distinguished.
- Cleaning threshold and seven-case validation scope retained.
- Raw row count, cadence, date ranges and tag mapping explicitly marked undisclosed.

## Interpretation controls

1. 31 is not a count of time-series rows, exchangers, independent plants, or independent statistical samples.
2. Four refinery labels A–D are anonymized sites; no company-to-site mapping is inferred.
3. U and Rf are derived quantities, not direct sensor channels.
4. The paper's modified Rf≈1/U is not silently merged with conventional Rf=1/U−1/U0.
5. The seven-case timing validation is only from refinery A; no external refinery holdout is claimed.
6. The unexplained non-monotonic Rf drop is retained as an unresolved failure mode.
7. No raw plant data or redistribution rights are claimed.

## QA disposition

**PASS — source-evidence ledger and arithmetic.**  
**OPEN — raw data acquisition, coefficient-level reproduction, temporal validation, and reuse permission.**

The validator checks source evidence consistency only. It does not establish raw-data completeness, predictive performance, or industrial generalization.
