# Canonical dataset schema and integration policy — v1.0

**Status:** approved as a metadata contract; row-level integration remains gated.  
**Scope:** refinery heat integration, exchanger operation, fouling, process time series, laboratory experiments and published case studies.

## 1. Why a contract is needed

The repository already contains a profiling/normalization pipeline and a 16,705,742-row long-form staging table. That staging table preserves source file, sheet, row, column and value, but its own report explicitly states that it is not yet a physically harmonized engineering dataset. It includes distinct classes: fouling experiments, heat-exchanger experiments, heat-pump experiments, process-dynamic experiments, refinery context and refinery stream records.

This contract does not replace `DATA-DICTIONARY.md`, the existing profile pipeline, or dataset-specific validators. It adds a stricter provenance and compatibility layer before any cross-dataset modelling.

## 2. Canonical record envelope

Every future row-level canonical observation must be traceable to:

| Field | Required | Meaning |
|---|---:|---|
| dataset_id | yes | Stable ID from the master register |
| site_id / unit_id | when known | Site and process-unit identity; use explicit anonymized IDs where source is anonymous |
| exchanger_id | for exchanger data | Original equipment tag or documented pseudonym |
| timestamp | for time series | ISO-8601 with offset where known; never synthesize calendar time |
| relative_time_index | conditional | Integer index only with documented sampling interval and origin |
| variable_id | yes | Stable canonical variable identifier |
| value_original | yes | Source value, unchanged |
| unit_original | yes | Source unit or `not_reported` |
| value_canonical | conditional | Converted value; only after verified conversion |
| unit_canonical | conditional | Explicit canonical unit |
| data_origin | yes | Controlled provenance class |
| data_status | yes | Raw/transcribed/digitized/reconciled/derived/simulated/synthetic/reported/quarantined |
| source_reference | yes | DOI, URL, repository object or internal source ID |
| source_location | yes | Page/table/figure/sheet/row/tag locator |
| transformation_id | conditional | Versioned reproducible transformation |
| quality_flag | yes | Source flag or researcher QA flag; keep them separate |
| missing_reason | conditional | Why a value is absent |
| uncertainty | conditional | Value, unit and interpretation if source reports it |
| licence_status | yes | Rights/reuse state; repository presence is not permission |

## 3. Controlled data-origin vocabulary

- `measured`: direct plant sensor or instrument measurement.
- `laboratory_measured`: laboratory instrument measurement; not plant historian.
- `derived`: calculated from other values, e.g. duty or Rf inferred from U and operating conditions.
- `digitized`: values recovered from a published plot/image.
- `simulated`: output of a numerical or process model.
- `synthetic`: generated data, including augmentation.
- `reported_summary`: aggregate/statistical values reported by a source without row-level raw observations.
- `reconstructed`: researcher reconstruction from published inputs or equations.
- `unknown`: source does not establish the origin.

Never collapse these categories into a generic `measured` or `real` label.

## 4. Temporal and asset compatibility

A row-level merge requires all of the following:
1. Same physical meaning and variable definition.
2. Compatible units and reference basis.
3. Identifiable site/unit/exchanger or an explicit reason why the data are asset-agnostic.
4. Compatible temporal grain and timestamp semantics.
5. Known provenance and allowed reuse.
6. No unresolved duplication or source-lineage overlap.

A time-series merge must not bridge exchanger identities, cleaning events, shutdowns, overhauls, feed campaigns or operating-mode boundaries. Relative indices cannot be treated as calendar timestamps.

## 5. Fouling resistance target gate

Do not harmonize a field named `Rf` by its header alone. Before it can be used as a common target, record:
- exact equation or direct measurement method;
- unit and dimensional basis;
- shell-side/tube-side or total resistance basis;
- area basis (inside, outside, effective, per shell, etc.);
- clean-reference or design-reference definition;
- whether U is measured, reconciled or calculated;
- uncertainty and any censoring/filtering rules.

If target Rf is calculated from U and U or its algebraic components are also model inputs, flag possible target leakage/circularity and exclude the affected predictors until the dependency graph is reviewed.

## 6. Validation and machine-learning split rules

- Split chronologically before fitting scalers, imputers, feature selectors or encoders.
- For cross-exchanger generalization, hold out complete exchangers; for cross-site generalization, hold out complete sites.
- Keep all windows within a single exchanger and operating/cleaning cycle.
- Fit transformations on training data only; apply unchanged to validation/test.
- Preserve source and researcher outlier flags independently.
- Preserve missingness and imputation indicators; do not silently fill missing values.
- Report both within-asset temporal performance and held-out-asset/site performance where data permit.

## 7. Current repository integration decision

The existing `datasets/processed/quality-and-normalization/` staging output contains 16,705,742 long-form cells across six classes. It is a provenance-preserving staging representation, not a common process-observation table. Its current row schema has source coordinates and raw values but does not establish canonical physical units or a universal exchanger/time key.

Therefore:
- retain existing shards and hashes unchanged;
- do not append Japanese case counts, Brazilian article-reported counts, Esfahan deposit samples, SmartPM-derived outputs or aggregate refinery studies into the staging table as if they were equivalent observations;
- build per-dataset adapters only after their local QA and licence gates pass;
- create a separate modelling-ready cohort for each compatible task (e.g. measured fouling time series, laboratory fouling experiments, published steady-state HEN cases).

## 8. Source families requiring distinct treatment

| Source family | Current evidence class | Integration rule |
|---|---|---|
| INA/MOL Rijeka | published summary + independently reported raw time-series count; raw historian not present in repo | no row-level integration until raw file is obtained |
| Brazil CDU 2025 | article-reported 57,225 records and 25 exchangers; raw CSV not present | evidence metadata only; do not materialize 57,225 synthetic rows |
| Japan four refineries 2022 | 31 reported case/data-series groupings across four sites; raw historian not public | case-level metadata only; do not treat 31 as rows or exchangers |
| EORC Esfahan | published operating summaries and deposit/sample chemistry records | separate sample/summary tables; not a common time series |
| TOTAL Normandy/Grandpuits SmartPM | real-plant case descriptions plus reconciled/derived indicators | preserve site and measured-vs-derived separation |
| REF-X 1,240-day case | source-described long-duration operational case; raw series not present | metadata only until source data are acquired |

## 9. Acceptance gates for a canonical cohort

A cohort can be released for modelling only when:
- schema validation passes;
- source file hashes and source locators are recorded;
- row uniqueness and duplicate checks pass;
- unit and variable semantics are reviewed;
- temporal ordering and sampling gaps are profiled;
- cleaning/shutdown/campaign boundaries are represented;
- target definition and dependency/leakage audit pass;
- licence/reuse review is recorded;
- a deterministic CI job reproduces the cohort build and QA report.

## 10. Non-goals

This contract does not claim that every dataset can be converted to one universal table. It does not claim that a public paper's reported record count means its raw file is present. It does not authorize redistribution of third-party data. It does not convert published summaries into raw measurements.
