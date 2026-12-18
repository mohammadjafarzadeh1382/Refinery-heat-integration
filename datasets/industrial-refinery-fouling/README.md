# Industrial refinery fouling datasets — acquisition and evidence register

**Audit conclusion:** the eight items initially grouped together are not eight independent downloadable datasets. Several publications reuse the same refinery records. No complete raw Historian export was found publicly downloadable for the principal cases in this audit. This folder stores verified source metadata and exact published summary statistics only; it does not fabricate time-series rows.

## Dataset lineages

| Lineage | Publications | Reported scope | Access |
|---|---|---|---|
| INA/MOL Rijeka, Croatia | Ujević Andrijić & Rimac 2025; Rimac et al. 2022 | 61,170 five-minute observations; six measured channels; one exchanger; slightly over seven months | Data available on request from corresponding authors |
| REF-X / Imperial hot-end PHT | Lozano-Santamaria & Macchietto 2020/2022; Diaz-Bejarano et al. 2018 | 1,240 daily averages for network; 1,174 daily averages for E04 | No public raw file found |
| EORC / Esfahan, Iran | Mozdianfard & Behranvand 2013/2015; Diaz-Bejarano et al. 2017/2019 | Eight-year field investigation; 1,256-day E155AB analysis | No public raw file found |
| Preem Sweden + unnamed US refinery | Ishiyama et al. 2019/2020 | Preem temperatures, flow and gauge pressure; US temperatures, flow and cleaning logs | No public raw file found |
| Brazilian CDU HEN | Apio et al. 2023 | Real refinery case; some unavailable measurements estimated by constrained Kalman filter | No public raw file found |
| Petrobras FoulingTR | Gonçalves de Assis et al. 2024 | 18-year programme, 20+ distillation units, real-time flow/temperature and digital-twin KPIs | Conference description only; raw data not public |

## Critical de-duplication

1. Rijeka 2022 and 2025 both concern INA/MOL Rijeka. Do not assume independent records. The 2025 paper is the strongest acquisition target: 61,170 five-minute rows and explicit on-request availability.
2. REF-X 1,240 days and E04 1,174 days share the hot-end refinery network context and E04/E02AB/E05AB identifiers. Treat them as potentially overlapping data windows until the authors confirm.
3. Esfahan 2013, 2015, 2017 and 2019 are one EORC data lineage. The 2015 paper describes an eight-year field investigation; the 2017 E155AB analysis reports 1,256 operating days. These are not four datasets.
4. Preem and US are two separate refinery cases inside one deposit-aging paper.
5. Brazil 2023 distinguishes actual measurements from Kalman-estimated unavailable variables. Estimates are not raw Historian tags.
6. Petrobras 18 years describes a monitoring programme across more than 20 units, not an openly released 18-year CSV.

## What has been saved

- Rijeka: exact published Table 1 exchanger geometry, Table 2 six-channel descriptive statistics, Table 3 crude laboratory summary statistics.
- E04: published statement of 1,174 daily observations and measured channel classes.
- E155AB/EORC: published statement of 1,256 operating days, flow/temperature/pressure-drop data and deposit chemistry.
- Preem/US: measured variable classes and case-study identity.
- Brazil: measured-vs-estimated data boundary.
- Petrobras: monitoring duration, unit coverage and process/KPI descriptions.

## Acquisition priority

1. Rijeka 2025: Nikola Rimac (nrimac@fkit.unizg.hr), Željka Ujević Andrijić (zujevic@fkit.unizg.hr).
2. EORC/Esfahan: Mohammad Reza Mozdianfard and Elaheh Behranvand; request the eight-year archive and 1,256-day E155AB records.
3. REF-X/E04: Federico Lozano-Santamaria and Sandro Macchietto; ask whether the two reported windows overlap.
4. Preem/US: Edward Ishiyama (edward.ishiyama@htri.net) and Erik Falkeman.
5. Brazil: Andressa Apio (andressaapio@hotmail.com).
6. Petrobras: authors and Petrobras CENPES.

## Licensing and validation rules

Do not redistribute author-supplied raw data unless the owner grants redistribution rights. Keep raw measurements separate from cleaned values, estimates, model outputs and graph-digitized approximations. A plot digitization is never to be labelled original Historian data.

## Source-specific files

- dataset-register.csv
- published-summary/rijeka-2025-process-statistics.csv
- published-summary/rijeka-2025-exchanger-geometry.csv
- published-summary/rijeka-2025-crude-lab-statistics.csv
- RIJEKA-2025/README.md
- REFX-HOTEND/README.md
- EORC-ESFAHAN/README.md
- PREEM-US/README.md
- BRAZIL-CDU/README.md
- PETROBRAS-FOULINGTR/README.md
- data-request-templates.md

**Current status: no full raw refinery Historian dataset was downloaded in this audit.** Rijeka is the most concrete acquisition opportunity because its paper explicitly offers the data on request.

## Algiers refinery (new evidence family, 2026-12-17)

- Algiers E101 CBA/FED and E102 publications are cross-referenced in ALGIERS-REFINERY/.
- Two 2025 papers report the same E101 CBA 290-day campaign; do not count them as independent data sources before raw-row crosswalk.
- Published flow ranges differ and the SAGE reciprocal-U RFC unit basis requires clarification. No raw historian has been acquired.
- Full audit: ALGIERS-REFINERY/SOURCE-LINEAGE-REVIEW-2026-12-17.md.

## TOTAL Normandy and Grandpuits (newly registered case family, 2026-12-17)

- The 2019 HECF proceedings paper and 2022 *Heat Transfer Engineering* journal article are the same-title two-site case-study family; do not count as separate refinery datasets.
- Normandy and Grandpuits are two distinct refinery sites and must remain separate process boundaries.
- Normandy cleaning schedule and economics in the conference paper are illustrative, not actual plant actions/costs.
- Grandpuits hydraulic simulation is explicitly preliminary and was still under validation with the refinery at publication.
- No row-level Historian export, timestamps, cadence or full tag dictionary is publicly supplied.
- Dossier: `TOTAL-NORMANDY-GRANDPUITS/README.md`; evidence ledger and CI validator are stored in that folder.


## Petrobras FoulingTR (2024 keynote, evidence dossier completed 2026-12-17)

- 2007 source describes FoulingTR at a 360,000 bpd refinery with 25 monitored exchangers; the 2011 study details one exchanger in a 200,000 bpd CDU with 378 estimation and 77 post-shutdown prediction observations.
- 2011 reports 8.9% average relative prediction error, but its Rf target is FoulingTR-derived from PI process measurements, not a direct sensor channel; the 455 raw rows are not publicly available in the reviewed source.
- 2013 source models a 35-exchanger, five-branch network; its 65 cleaning actions are optimization outputs, not actual maintenance records. The 25-versus-35 exchanger boundary remains unresolved.
- The 2024 keynote reports an 18-year programme across more than 20 distillation units; this is programme scope, not a single continuous public dataset.
- Dossier: PETROBRAS-FOULINGTR/QA-REPORT.md; 52-row evidence ledger and validator committed. Full lineage audit: literature/PETROBRAS-LEGACY-FOULING-LINEAGE-AUDIT-2007-2013-2024-2026-12-17.md.


## Preem Göteborg and unnamed US refinery (evidence QA completed 2026-12-17)

- The 2017 conference paper and 2019/2020 journal version describe the same two deposit-aging case studies.
- Preem: E45/E5AB/E50ABC published operating ranges, two E45 monitoring windows in 2015, ±10% pressure-drop uncertainty and roughness sensitivity at 43/200 μm.
- US case: three-year monitoring history and five cleaning events (A–E) transcribed. The source says some bypass actions were not recorded.
- Published Rf, deposit thickness and thermal-conductivity profiles are derived from plant measurements; they are not raw Historian channels.
- Dossier: `PREEM-US/QA-REPORT.md`; 25-row evidence ledger, validator and dedicated CI workflow committed.


## REF-X / Imperial hot-end PHT (2019/2022 source family)

- 2022 five-exchanger network: 1,240 daily-average plant flow/temperature observations; one-year optimization scenario compared Model B against Model A (1.4% simulated cost difference).
- 2019 E04 single-shell study: 1,174 daily-average days, 445-day estimation and 729-day forward prediction; heat-balance residual reported within ±10%.
- E04/E02AB/E05AB identifiers link both papers to the same hot-end network family; exact row/timestamp overlap between the 1,240- and 1,174-day windows remains unverified.
- Same-site temporal prediction is not external refinery validation. Raw daily Historian exports are not public.
- 24-row evidence ledger, QA report and dedicated CI: `REFX-HOTEND/`.

## Algiers and Brazil cross-case re-check (2026-12-17)

- The SAGE 2025 Algiers E101 CBA paper has an internal mismatch between Table 2 and Table 3 MFC/MFH ranges and an E101/E102 process-boundary clarification issue. Do not harmonize ranges without author/source data.
- Brazil Apio 2023 and Soares 2025 remain separate publication evidence families. Soares reports 25 exchangers and 57,225 records; Apio reports an EKF/smoothing method for an actual CDU but public metadata do not disclose the plant boundary or row count.
- Comparative audit: `../../literature/ALGIERS-BRAZIL-FOULING-CROSSCASE-AUDIT-2026-12-17.md`.


## Cross-case dataset selection and validation plan (2026-12-17)

- The new decision matrix ranks acquisition targets and assigns defensible roles for temporal testing, multi-exchanger testing, hydraulic QA and external validation.
- Highest-priority requests: Rijeka 2025, Algiers E101 CBA 2019 and Soares Brazil 2025; priority is based on disclosed data scope and potential scientific value, not guaranteed access.
- None currently provides a raw historian file in this repository. Independent cross-refinery raw validation is therefore not yet possible.
- Algiers and Soares Brazil have separate rows in `dataset-register.csv`; Apio 2023 remains a separate Brazil case.
- Full plan: `literature/INDUSTRIAL-FOULING-DATASET-SELECTION-AND-VALIDATION-MATRIX-2026-12-17.md`.


## Independent validation execution gate (2026-12-18)

- The exact Rijeka 2025 source was rechecked: 61,170 five-minute measurements over one exchanger are reported, but the article's Data Availability Statement is **available on request**, not a public raw-data link. Corresponding authors and addresses are recorded in the source dossier and the request tracker.
- Existing email templates are drafts only. No emails have been sent and no author data transfer is claimed.
- Added `REQUEST-TRACKER-2026-12-18.csv` with six acquisition targets and explicit `DRAFT_NOT_SENT` status.
- Added `research-management/INDEPENDENT-INDUSTRIAL-VALIDATION-PLAN-2026-12-18.md` defining the minimum data package, timestamp/tag traceability, thermodynamic QA, leakage-resistant temporal holdout, acceptance gates and the distinction between single-site temporal validation and cross-refinery external validation.
- Current result remains **BLOCKED** until raw measured records, metadata, event labels and reuse permission are received. The openly available continuous-distillation mini-plant data may support a laboratory-process robustness test only; it is not refinery validation.
