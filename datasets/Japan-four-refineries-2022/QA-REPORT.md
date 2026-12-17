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


## Independent source and lineage re-check (2026-12-17)

The full six-page AIDIC article was re-read. It confirms:
- the four companies and four anonymized refinery sites A–D;
- the 31 Table 1 counts (14+12+3+2) are data-set counts, not raw historian row counts;
- the target exchangers are the final/high-temperature shell-and-tube units immediately before each furnace;
- the four sites have different process configurations and crude feeds, so the authors explicitly reject applying one identical fouling model unchanged across all sites;
- IQR outlier screening is stated, but the IQR multiplier and excluded row IDs are not supplied;
- the paper uses both the conventional Rf=1/U−1/U0 and a modified approximation Rf≈1/U. These targets are not interchangeable;
- the threshold 0.01 m²·h·K/kcal is approximately 8.60×10⁻³ m²·K/W.

A related 2023 IEEE Sensors Journal paper by the same author group was cross-referenced (DOI 10.1109/JSEN.2023.3317936). This establishes a related publication family, not proof of identical site records or row overlap. Do not count it as a second independent dataset without a crosswalk.

### Reproduction blockers retained
No public timestamps, cadence, row counts per series, tag dictionary, raw process records, cleaning work orders, exact IQR exclusions, fitted coefficients, or source-level reuse permission are available. The seven-case timing assessment is restricted to refinery A and does not establish cross-refinery generalization. The sudden Rf decrease remains unexplained and must not be assigned to cleaning or sensor failure without evidence.

**Disposition remains:** PASS for the 35-row source-evidence ledger and source arithmetic only; OPEN for raw data acquisition, coefficient-level reproduction, IQR sensitivity, time-forward/external validation and permission.
