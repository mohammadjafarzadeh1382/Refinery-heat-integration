# Recent systematic reviews of heat-exchanger fouling prediction — comparative audit — 2026-12-17

## Purpose and counting rule

Two recent systematic reviews were appraised as secondary evidence. Their final study counts are not added: the reviews use different date windows, databases, search strings and eligibility criteria, and likely include overlapping primary papers. A count of papers is not a count of refineries, assets or independent raw historian datasets.

## SLR-01 — Ichsan et al. (2026)

D. K. Ichsan, M. I. P. Hidayat, A. D. Pramata and R. Hantoro, “Machine learning for heat exchanger fouling prediction: A systematic review of hybrid and non-hybrid approaches for model selection,” Results in Engineering 32, Article 112383 (December 2026). DOI: https://doi.org/10.1016/j.rineng.2026.112383.

### Reported method and screening

- Search coverage: 2016–2026.
- Databases: ScienceDirect, Scopus and Google Scholar.
- Initial records: 356 + 42 + 491 = 889.
- After deduplication/automatic filtering: 254 titles and abstracts screened.
- 191 excluded at title/abstract stage; 63 full texts assessed.
- 20 excluded at full text (3 review articles, 15 not relevant to fouling prediction, 2 without ML/DL).
- Final qualitative synthesis: 43 primary studies.
- Eligibility is restricted to English-language peer-reviewed journal articles with ML/DL fouling prediction, sufficient method detail and quantitative performance information. Conference papers, books, theses and non-peer-reviewed records are excluded.

### Findings and critical appraisal

The review reports fouling resistance as a frequent target (26 of 43 studies) and discusses classical ML, deep learning and hybrid approaches. It cautions that strong in-domain metrics do not prove cross-condition or cross-plant generalization and identifies temporal validation, uncertainty, data transparency and industrial deployment as ongoing concerns.

The review is useful for model taxonomy and current ML/DL gaps, but its hybrid-oriented query clauses may under-retrieve non-hybrid papers that do not mention hybrid, CFD, metaheuristics or physics-informed concepts in their indexed metadata. Journal-only and English-only criteria also omit conference, thesis and non-English evidence, some of which may be important for refinery-specific lineage. The reported 43 is a study/publication count under the review protocol, not an independent dataset count.

## SLR-02 — Soomro et al. (2026)

A. W. Soomro et al., “Artificial intelligence in industrial heat exchanger fouling prediction: A 20-year systematic review of AI, ML, and DL approaches,” ICT Express 12(1) (2026). DOI: https://doi.org/10.1016/j.icte.2025.12.003.

### Reported method and screening

- Coverage: 2005 through June 2025.
- Eight scholarly databases returned 902 records; 44 further records came from other sources/reference searching.
- 174 duplicates removed; 772 titles/abstracts screened.
- Two independent reviewers screened records; reported agreement 90.03%, Cohen's kappa approximately 0.90.
- 157 full texts assessed; 117 excluded; 40 retained from that stage plus 11 from reference chaining = 51 studies.

### Findings and critical appraisal

The review surveys ANN/DNN, Gaussian-process and other AI/ML/DL approaches for industrial heat-exchanger fouling. Its broader time window and reference chaining make it a useful discovery source. Its reported classifications and performance claims still require verification against the primary papers, especially where targets are derived or validation is not chronological.

## Why 43 and 51 must not be pooled

| Dimension | Ichsan et al. (2026) | Soomro et al. (2026) |
|---|---|---|
| Time window | 2016–2026 | 2005–June 2025 |
| Search sources | ScienceDirect, Scopus, Google Scholar | Eight databases plus reference chaining |
| Initial records | 889 | 902 database + 44 other |
| Final synthesis | 43 | 51 |
| Eligibility | English peer-reviewed journals, quantitative ML/DL fouling prediction | Broader industrial AI/ML/DL evidence, including technical reports |
| Independent screening | Not established in inspected passages | Two reviewers, kappa approximately 0.90 |

The counts are not competing estimates of exactly the same population, are likely overlapping, and are not additive. Do not write “94 unique studies” or “94 datasets.”

## Requirements for our own review

1. Search databases independently rather than adopting either review's final count.
2. Run search families separately: refinery/preheat/HEN/Pinch; crude fouling/deposition/aging; historian monitoring/pressure drop/temperature/flow/cleaning; ML/soft sensors/state estimation; reconciliation/uncertainty/gross errors; cleaning scheduling/maintenance/economics.
3. Record the exact query, database, search date, number of results and export file for every search.
4. Deduplicate by DOI, then normalized title/author/year; preserve conference-to-journal and related-version lineage rather than deleting related publications.
5. Screen title/abstract and full text, recording one primary exclusion reason and retaining borderline records for adjudication.
6. Extract refinery/site, unit/tag, period, sampling interval, row count, sensor channels, target provenance, method, validation split, data access, licence and independent dataset family.
7. Distinguish measured, source-reported, transcribed, derived, estimated, simulated and synthetic data.
8. Use two independent reviewers where available. If only one reviewer is available, mark screening as single-reviewer and conduct a documented second-pass audit rather than claiming inter-rater reliability.
9. Never equate publication count with dataset, asset or refinery count.
10. Treat random splits as non-temporal; require a time-ordered locked holdout for future prediction.

## Current status

- Comparative appraisal of these two secondary reviews: complete.
- Independent multi-database search for this project's broader scope: not yet complete.
- Search export archive, DOI/title deduplication, screening ledger and PRISMA flow for our own review: not yet complete.
- Primary-source re-extraction of the 43/51 review tables: not yet complete.

**Gate:** SECONDARY REVIEW CROSSWALK COMPLETE; PROJECT-SPECIFIC SYSTEMATIC REVIEW STILL IN PROGRESS.

## Sources

- https://doi.org/10.1016/j.rineng.2026.112383
- https://doi.org/10.1016/j.icte.2025.12.003
