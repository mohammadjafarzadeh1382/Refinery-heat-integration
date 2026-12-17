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
- The 2012 Tehran refinery study full-text extraction is now completed: five DCS signals, 2-hour sampling, approximately 185 relative days, one two-shell series preheater, documented welding and sensor-gap events, three ANN inputs, a calculated combined Rf target, and all nine moving-window MRE scenarios. Raw rows, exact timestamps and reuse permission remain unavailable.
- The 2021/2022 dynamic-network study evaluates 37 exchangers across eight HENs, but much of its evidence is simulation/model comparison rather than independent historian validation.
- Raw Rijeka historian data (61,170 records) and the separate 1,240-day REF-X series remain unavailable in this repository. No artificial reconstruction was created.

## Research interpretation

The strongest practical pattern identified is clean-state virtual sensing: estimate expected clean exchanger outlet temperatures, compare them with measurements, and infer fouling progression from persistent residuals and independently checked thermal indicators. This should be combined with data reconciliation/gross-error detection and, where available, pressure-drop evidence. Model evaluation must use chronological holdouts and explicit tests for crude-batch changes, cleaning events, operating-regime drift and sensor faults.

No novelty claim is approved at this stage. The matrix is a first-pass evidence extraction, not a completed PRISMA systematic review.

## Next actions

1. Complete remaining full-text/supplementary extraction for FOU-02, FOU-04 and FOU-06; FOU-05 Tehran full-text extraction is now complete and its raw-data gaps are documented.
2. Check whether FOU-01 and FOU-02 share the same 61,170-point Rijeka historian lineage; do not double-count them.
3. Extract the complete methods and results tables from FOU-01, including the reported time splits, feature treatment, metrics, and any caveats in the discussion.
4. Obtain author permission/access for the Rijeka and 1,240-day REF-X raw historian datasets; keep request status separate from data availability.
5. Expand the search systematically across Scopus, Web of Science, Crossref and Google Scholar; record reproducible Boolean strings, result counts, deduplication and inclusion/exclusion reasons.
6. Only after the review protocol and data audit are stable, translate the literature into this independent refinery-fouling study's experimental plan.

## Status

- Literature review matrix: **first-pass created and committed**.
- Systematic search protocol and PRISMA screening: **not complete**.
- Full-text extraction of all included studies: **in progress**; Tehran 2012 and Polish CDU lineage now have dedicated source-level audits.
- Raw industrial historian acquisition: **not complete**; no raw Tehran, Rijeka, Polish CDU, Malaysian, Japanese, Preem/US or Brazil 2025 historian export has been acquired in this pass.
- Independent industrial model validation: **not complete**.


## New work — 2026-12-17 follow-up

- Completed a source-level cross-publication reconciliation for the Polish CDU 26-exchanger family. The 2011 network schematic and 2018 monitored E05/E09/E25 equipment provide a high-confidence physical-network match; exact row/date overlap with the later 2021/2023 three-year archive remains unresolved.
- Added the dedicated reconciliation report and corrected the earlier conservative wording in the 26-exchanger lineage audit and acquisition-status record.
- Completed the accessible full-text extraction of Kashani et al. (2012), including all five DCS signal ranges, event timeline, three online inputs, derived Rf target, ANN structure, all nine window-scenario MRE rows and limitations.
- Added the dedicated Tehran audit, updated FOU-05 in the comparison matrix and indexed the audit in the literature README.
- Removed cross-project naming from the working literature and code documentation; migrated the EPA Access inventory utility from the old unrelated Java package namespace to `org.refineryresearch.audit` and updated its Maven and CI references.
- CI: Component 2 schema inventory completed successfully; Component 1 archive validation completed successfully. The latest Component 1 schema inventory run was still in progress at the last poll and must be checked before being marked complete.
- Remaining: acquire raw historian files and use permissions; exact timestamp/row-count reconciliation; finish systematic-review search/deduplication and remaining full-text checks.


## Additional full-text dataset audits — 2026-12-17

- Added `MALAYSIA-2007-REFINERY-FOULING-DATASET-AUDIT-2026-12-17.md`: full extraction of 996 × 44 daily-average Data Set A, 63 PCA outliers / 933 retained, cleaning-method history, ANN results, later Data Set B and confirmed drift after a CDU operating change. Updated FOU-06, supplementary FOU-35, README and acquisition register.
- Added `JAPAN-FOUR-REFINERIES-2022-INDUSTRIAL-FOULING-DATASET-AUDIT-2026-12-17.md`: full six-page extraction of four named contributing oil companies, four anonymized refinery sites, 31 operational data sets, U/Rf definitions, cumulative processed-volume model, cleaning threshold, all Table 1/2 statistics and validation limits. Updated FOU-04, README and acquisition register.
- Confirmed the Japanese model is validated quantitatively on seven qualifying records from refinery A only; it is not external validation across all four refineries. The article does not publish raw row counts, cadence, timestamp coverage or tag dictionaries.
- Component 1 CI retry/fix: see latest workflow run ID 50044751614; final result still to be checked.


## Brazil 2025 full-text model audit — 2026-12-17

- Added `BRAZIL-2025-25-EXCHANGER-INDUSTRIAL-DATASET-AUDIT-2026-12-17.md`; Soares et al. report 25 HXs, seven branches, 57,225 rows, 2014-09-01–2021-07-25 and a confidential source CSV.
- Inspected all seven article pages including the model diagrams, preprocessing flowchart, results and conclusion.
- Flagged: scalers applied before the 80/20 split in the documented flow; no chronology for split; Rf formula/units not disclosed despite U coefficients being predictor columns; model tensor sequence length 1; R² about 0.30; DNN/Hybrid narrative ranking inconsistency.
- Updated FOU-37, literature README, acquisition register Section 22 and marked relationship with Apio et al. (2023) as unresolved rather than assuming same refinery.
- No raw CSV or licence obtained; no author contacted.


## TÜPRAŞ and Petrobras full-source lineage audits — 2026-12-17

- Added `TUPRAS-IZMIR-2011-2013-INDUSTRIAL-FOULING-LINEAGE-AUDIT-2026-12-17.md`. Reconciled the 2011 DHP E-2 four-shell installation (1,710-day Rf trend; first-two-day baseline fit uses 45 feasible hourly observations) with the 2013 CDU E-1–E-18, two-train monitoring paper and the AIChE program abstract. Same İzmir site/software program, distinct physical units; AIChE abstract not a third dataset.
- Added `PETROBRAS-FOULINGTR-MULTIREFINERY-DATA-LINEAGE-AUDIT-2005-2024-2026-12-17.md`. Reconciled the 2007 25-HX/360,000-bpd FoulingTR deployment, the 2011 HEATMODEL one-HX series (378+77=455 points, 604+245 days), the separate three-anonymized-refinery 2011 environmental case, and the 2024 18-year / >20-unit deployment review.
- Important counting correction: the 2024 “>20 distillation units” refers to software implementation footprint, not >20 released raw datasets; publications from one FoulingTR software lineage must not be added as independent datasets without row/tag provenance.
- Updated FOU-38/FOU-39, literature README, and acquisition register Sections 23–24.
- No raw TÜPRAŞ or Petrobras records were obtained and no author/company contact was made. Both acquisition items remain OPEN.


## Master data catalog and lineage crosswalk — 2026-12-17

- Created `datasets/INDUSTRIAL-DATASET-CATALOG-AND-LINEAGE-2026-12-17.md` (DF-01…DF-20 candidate families). It separates publication/site/process/asset-cycle/dataset counts and defines measured, reconciled, derived, simulated and plot-only evidence classes.
- Catalog includes 20 refinery evidence families/candidates: Rijeka; Polish CDU; 1,240-day hot-end HEN; Tehran; Malaysia; Japan; Preem; US refinery; Algiers E101/E102/2019 campaign; Dologlu; Apio; Brazil 25-HX; TÜPRAŞ DHP/CDU; Petrobras 360k plant and three anonymous trains; ENAP Concón; Coletti thesis auxiliary evidence.
- Added explicit duplicate-publication and cross-paper dataset lineage rules, raw acquisition status, readiness tiers A/B/C/D/X, per-dataset acceptance gates, normalized schema, acquisition priorities and model-design implications.
- Indexed the catalog in literature README and acquisition register Section 25.
- Clarification: DF IDs denote evidence-family tracking units; not all are confirmed independent datasets. The audited literature raw-data acquisition count remains zero, and no new raw historian files or reuse licences are claimed.


## Additional industrial programmes and lineage audits — 2026-12-17

- Added `REPSOL-ARGENTINA-18-HX-PHT-DATASET-AUDIT-2009-2011-2026-12-17.md`: linked 2009 Argentine 18-HX/9-month source and 2011 Repsol Argentina SmartPM case; 30–85% heat-balance acceptance; no raw row counts/cadence.
- Added `EXXONMOBIL-SEVEN-TRAIN-THERMAL-HYDRAULIC-FOULING-DATA-AUDIT-2016-2017-2026-12-17.md`: seven train programme, 25 HX/two train/five-year daily thermal-hydraulic phase, 14/25 retained, 61/108 operating-years, 58 fit cycles and separate 12-HX/23-cycle validation cohort.
- Added `TOTALENERGIES-HTRI-SMARTPM-CDU-CLEANING-PROJECT-PROPOSAL-AUDIT-2023-2026-12-17.md`: historian-linked SmartPM project proposal; distinguishes 12 upstream shell positions, 14 downstream exchanger elements and 18 cleaning-campaign shells; scenarios are not measured realized savings.
- Added `GERMAN-REFINERY-THERMAL-CRACKING-E1-E9-FOULING-DATASET-AUDIT-2015-2026-12-17.md`: one year temperature/flow for nine thermal-cracking exchanger positions; first 100 days E1–E4 excluded as unstable; derived fouling/mechanism analysis.
- Added master catalogue families DF-21 to DF-24, matrix sources FOU-40 to FOU-43, README index, acquisition register Sections 26–29.
- No raw ExxonMobil, Argentina, TotalEnergies or German refinery historian files acquired; no author/company requests were sent and no reuse licenses were confirmed.


## Esfahan and TOTAL two-refinery evidence — 2026-12-17

- Added `ESFAHAN-REFINERY-CRUDE-PREHEATER-FOULING-DATA-LINEAGE-AUDIT-2013-2017-2026-12-17.md`: links the 2013 24-preheater operational/maintenance study, 2015 two-operating-period post-desalter/preflash model study and 2017 end-of-run tube SEM/EDX deposit analysis. The cluster is related by refinery but lacks a complete exchanger/tag/date crosswalk.
- Added `TOTAL-NORMANDY-GRANDPUITS-FOULING-MANAGEMENT-DATA-AUDIT-2019-2026-12-17.md`: 2019 source has two distinct French refinery cases—Normandy 12-shell post-desalter train and Grandpuits E31AB/E31CD insert/hydraulic comparison. Normandy scheduling savings are modeled scenarios; Grandpuits hydraulic model is preliminary and still under validation.
- Added DF-25 (Esfahan cluster), DF-26 (TOTAL Normandy), DF-27 (TOTAL Grandpuits); added matrix entries FOU-44 and FOU-45; updated README and acquisition status Sections 30–31.
- No raw refinery historian data or permissions acquired; no author or company contact made.
