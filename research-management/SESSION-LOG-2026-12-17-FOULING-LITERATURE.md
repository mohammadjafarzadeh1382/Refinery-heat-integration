# Session log — refinery fouling literature review

**Date:** 2026-12-17  
**Repository:** Japharzadeh/Refinery-heat-integration  
**Branch:** main  
**Commit adding matrix:** 95e51348e8069c2461fe39adf5a18f3e69718ad4  
**Commit linking matrix:** 8d685f1b338221401abf7c0f622e5e2b50da04eb

## Work completed

- Conducted a first-pass targeted literature search for refinery preheat-train fouling, plant-data prediction, neural networks, moving-window methods, dynamic network models, data reconciliation and cleaning optimization.
- Created `literature/FOULING-LITERATURE-REVIEW-MATRIX-2026-12-17.md`.
- Extracted and compared 10 studies, separating real refinery operational data from simulated/model-generated evidence.
- Added a link in `literature/README.md`.

## Important evidence captured

- The 2025 Sensors paper reports 61,170 five-minute samples from one refinery shell-and-tube exchanger, six process measurements and laboratory crude properties. Raw data are available on request. The study's later deployment data are used to detect divergence from a clean-state model, not as a conventional independent accuracy test.
- The 2024-online/2025-issue Petroleum Science and Technology paper is likely part of the same Rijeka research/data lineage. It is not counted as an independent refinery dataset pending full-text and author/data-lineage verification.
- The 2025 JBTH paper reports 57,225 records from 25 exchangers over 2014-09-01 to 2021-07-25, but its reported R² values are only about 0.29–0.30. This is retained as a cautionary result; dataset size alone is not evidence of predictive quality.
- The 2012 Tehran refinery study reports two-hourly data and approximately 8% mean relative error for a 50-hour fouling-rate prediction using a moving-window ANN.
- The 2021/2022 dynamic-network study evaluates 37 exchangers across eight HENs, but much of its evidence is simulation/model comparison rather than independent historian validation.
- Raw Rijeka historian data (61,170 records) and the separate 1,240-day REF-X series remain unavailable in this repository. No artificial reconstruction was created.

## Research interpretation

The strongest practical pattern identified is clean-state virtual sensing: estimate expected clean exchanger outlet temperatures, compare them with measurements, and infer fouling progression from persistent residuals and independently checked thermal indicators. This should be combined with data reconciliation/gross-error detection and, where available, pressure-drop evidence. Model evaluation must use chronological holdouts and explicit tests for crude-batch changes, cleaning events, operating-regime drift and sensor faults.

No novelty claim is approved at this stage. The matrix is a first-pass evidence extraction, not a completed PRISMA systematic review.

## Next actions

1. Obtain permitted full texts/supplementary materials for FOU-02, FOU-04, FOU-05 and FOU-06; verify exact variables, sample counts, sampling intervals, target definitions and split procedures.
2. Check whether FOU-01 and FOU-02 share the same 61,170-point Rijeka historian lineage; do not double-count them.
3. Extract the complete methods and results tables from FOU-01, including the reported time splits, feature treatment, metrics, and any caveats in the discussion.
4. Obtain author permission/access for the Rijeka and 1,240-day REF-X raw historian datasets; keep request status separate from data availability.
5. Expand the search systematically across Scopus, Web of Science, Crossref and Google Scholar; record reproducible Boolean strings, result counts, deduplication and inclusion/exclusion reasons.
6. Only after the review protocol and data audit are stable, translate the literature into the the independent refinery-fouling project fouling-model experiment plan.

## Status

- Literature review matrix: **first-pass created and committed**.
- Systematic search protocol and PRISMA screening: **not complete**.
- Full-text extraction of all included studies: **not complete**.
- Raw industrial historian acquisition: **not complete**.
- Independent industrial model validation: **not complete**.
