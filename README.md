# Refinery Heat Integration Research Repository

A traceable research archive for Pinch Analysis, process heat integration, heat-exchanger network (HEN) design and retrofit, refinery preheat trains, utility optimization, fouling-aware analysis, uncertainty and exergy evaluation.

## Data integrity rules
- Distinguish plant-operating data, source-table transcriptions, academic benchmarks, derived values and synthetic samples.
- Never describe a paper-based benchmark as a raw plant historian dataset.
- Keep source values unchanged in `raw/` or clearly named transcription files; label every calculated field as derived.
- Preserve missing values as blank. Do not invent mCp, utility loads, pressure drops or time-series rows.
- Check energy balances with Q = CP × |ΔT| only where the stream is sensible heat and the required values are genuinely reported.
- Record units, original source, table/page, source revision, licence and reuse limitations.

## Principal industrial refinery cases

| Case | Plant / unit | Archived evidence | Research value |
|---|---|---|---|
| PINCHCO Case 23 | Bandar Imam aromatics plant | 16 hot/cold process streams and utility tables | Refinery/petrochemical HEN; C4/C8/C10 primary-source balance discrepancies documented; C10 remains a major unresolved source inconsistency |
| PINCHCO Case 24 | Crude fractionation | 13 streams and utility tables | Refinery HEN and targeting |
| Zawia 2026 | Catalytic naphtha reforming unit, Libya | 3 hot + 4 cold streams, mCp, targets, area and economics | Direct refinery case with independently checked stream balances |
| Kuwait 2021 | CDU crude-oil preheat train | 8 hot streams, sequential crude-feed heating stages, 19 exchanger records, targets and retrofit economics | Real CDU retrofit; segment-average CP derived from enthalpy/temperature |
| Canadian FCC 2012 | Fluid catalytic cracking unit | 15 exchanger-service rows and utility targets | Existing FCC heat recovery; process and utility matches distinguished |
| Azzawiya 2026 | CDU crude preheat train, Libya | 6 exchanger matches, crude CP, temperature intervals and exergy performance for 3 scenarios | Industrial rematching and integrated HEN/fired-heater exergy |
| Suez 2023 | Atmospheric crude distillation unit, Egypt | Tables 3/4 aggregate utilities, savings, costs and payback for two operation modes | Real refinery case; detailed stream table S1 is confidential/unavailable |
| Aramco/Luberef Yanbu 2022 | Vacuum distillation unit B-1001 | Published aggregate targets and retrofit economics | Stream table is image-only and not yet reliably transcribed |
| Swedish refinery 2020 | 16 units / 7 process areas | Site totals, utility-target scenarios and machine-readable aggregate evidence; paper reports 212 streams | Site-wide energy targeting; individual 212-stream table not archived |
| Nynas refinery 2011 | Nynas AB distillation section, Sweden | 22 published hot/cold stream rows transcribed from Chalmers thesis Table 5, with duty-reconciliation QA | Published table transcription, not historian data; one process area, not full refinery |
| Preem LYR 2013 | Whole refinery | Full-site stream inventory described; per-unit worksheets and calculation backgrounds held by CIT | Highest-priority request for detailed multi-unit refinery stream data |
| Classic 6H1C preheat train | Literature case reproduced in 2022 | Stream CP, exchanger duties/areas, utility loads | Useful reproducible benchmark; not counted as a new independent plant |

The 2020/2022 fouling studies add published engineering and model information. Their row-level 1,240-day measurement series is not publicly provided. The 2025 fouling study reports 61,170 observations but the raw series is available on request only; its channel and exchanger metadata are archived separately. The EPA 2011 Refinery ICR archives 15 public binaries; Component 1 and Component 2 ACCDBs have read-only schema inventories (Component 2: one emissions table, 350,743 rows/66 fields), and all 248 Component 2 ZIP file members are hash-inventoried. It is public facility/emissions context, not a complete stream-level HEN or Historian dataset. A public TUM continuous-distillation mini-plant time-series archive is mirrored under `datasets/raw-public-binaries/Ancillary-lab-data/`; it is ancillary laboratory data, not refinery/fouling data.

## Algorithmic benchmark archives

- `datasets/PINCHCO-Benchmarks/`: 20 additional case folders (173 process-stream rows before de-duplication) plus the original Case 23 and 24 folders (29 rows). Related variants and repeated stream systems are flagged in the case index.
- `datasets/PINCHCO-small-network-benchmarks-2018/`: 10 academic 2H/2C examples (40 streams), independently audited by CI 49952195503. All source mCp cells are blank; no mCp inferred. Example 03 matches OpenHENS Yee–Grossmann and Example 09 overlaps a subset of Case20; Example08 base/crisscross utility variants share one process stream set.
- `datasets/PINCHCO-literature-problems-2018/`: seven academic literature cases / 46 process streams with independent CI QA, normalized source-preserving view and SHA-256 manifest. Five source mCp checks pass; two stored derived mCp values in Case 2 are flagged without altering raw data; near-isothermal phase-change rows are kept out of sensible-heat inference. Not refinery historian data.
- `datasets/OpenHENS-benchmarks/`: 18 immutable CSV cases (213 process streams: 123 hot/90 cold) and one XLSX practice workbook; canonical derived stream view, case profiles, SHA-256 manifest and CI QA; mixed sectors, not refinery-only.
- `datasets/min-matches-benchmarks/`: 51 MUC inputs / 1,537 records, 54 derived MNM instances and 18 GAMS files; independent CI checked 1,750 residual-cascade intervals with zero failures. Six MUC↔MNM pairs omit unused utilities; three large-scale MNM outputs have documented generator provenance but no archived MUC snapshots. Two MUC source anomalies and four clock-seeded GAMS scripts are flagged. Algorithmic benchmarks only, not refinery historian data.

These counts describe rows and benchmark instances, not independent refineries. Benchmark overlap is explicitly noted in each directory.

## Industrial fouling and process-energy datasets
- `datasets/refinery-preheat-train-2020/`: 9 exchanger sections, geometry, deposition/removal parameters, cleaning durations/costs and economics.
- `datasets/refinery-preheat-train-dynamic-model-2022/`: bibliographic and licensing record for the complementary dynamic fouling paper. The publisher page shows a CSV control for Table 3; Table 4 is displayed as HTML and a separate CSV export was not verified. The article PDF was blocked with HTTP 403, and the 1,240-day raw series is not publicly downloadable. The 1,240-day raw series is not publicly downloadable.
- `datasets/refinery-fouling-2025/`: six published variable summaries, each based on 61,170 observations, plus crude properties, exchanger geometry and structured source metadata. Raw observations are available from the authors on request.
- `datasets/Preem-LYR-2013/`: full-refinery PFD/process-computer stream extraction is described in the report; published aggregate energy context is transcribed; the detailed workbook is held by CIT and needs permission.
- `datasets/EPA-2011-Refinery-ICR/`: public non-CBI Component 1–4 source register and facility-docket acquisition route; not a stream-HEN table.
- `datasets/continuous-distillation-miniplant-2025/`: original Zenodo ZIP mirrored once under shared raw-public-binaries and verified (MD5/SHA-256/CRC); 28 experiment series / 69,528 timestamped rows imply 579.4 h at 30 s, close to the 2026 paper's ~580 h and distinct from the Zenodo/preprint 630 h description. 37 YAML events cross-linked to clock-window candidate labels; 5 calendar-day ambiguities, 1 invalid advanced label value 0.5 and 6 exact duplicate rows remain flagged. This is laboratory mini-plant data, not refinery or fouling evidence.
- `datasets/Swedish-refinery-2020/`: 212 streams reported; site-level energy data, Table 1 targets, utility conditions and a structured published aggregate-evidence CSV stored; detailed rows unavailable.
- `datasets/synthetic-refinery-data/OIL-019-XpertSystems/`: eight original CSVs (210,820 rows) with pinned source revision, manifest, structural QA and row-level physical-domain flag; synthetic only, with one impossible conversion_pct value (102.17%). Not industrial validation evidence.
- `datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx`: original EU28 multi-sector workbook recovered (83,341 bytes; SHA-256 verified); its refinery entries are distillation reboiler/condenser heat aggregates. `datasets/IndustryHeat-EU-2026/`: pinned v1.2.0 archive extracted and validated, 56 CSVs, 28 geographic regions and 313 process mappings; macro context only, not HEN stream data.
- `datasets/Oilfield-treatment-stabilization-2026/`: published Table 1 six-stream transcription and Tables 2–4 exchanger/energy transcriptions, with independent CP/duty and exchanger-area QA; oil-field OPSU, not refinery or raw historian.

## Central reference library

- `references/README.md`: mandatory citation and verification workflow.
- `references/references.bib`: central BibTeX bibliography.
- `references/references.csv`: structured bibliographic and evidence-status register.
- `references/SCREENING-LOG-2026-12-18.md`: dated novelty-screening record and claim boundaries.

All new manuscript citations must use stable keys from `references/references.bib`; verify metadata and inspect status in `references/references.csv` before citing.

## Research folders
| Path | Contents |
|---|---|
| `datasets/` | Stream, plant, benchmark and sector data |
| `literature/` | Paper bibliography and source register |
| `data-processing/` | Parsers, normalization and data validation |
| `pinch-analysis/` | Composite curves, GCC and energy targets |
| `hen-optimization/` | Network synthesis and optimization |
| `fouling-analysis/` | Fouling, exchanger performance and cleaning |
| `uncertainty-analysis/` | Robust and scenario-based analysis |
| `exergy-analysis/` | Physical exergy and integrated system evaluation |
| `results/` | Reproducible outputs and benchmark comparisons |

## Raw refinery-data acquisition update
- [Raw refinery data acquisition report](datasets/RAW-REFINERY-DATA-ACQUISITION-REPORT-2026-12-15.md): distinguishes public raw submissions, aggregates, historian series requiring author access and laboratory/benchmark data.
- [Machine-readable raw-data priority register](datasets/RAW-REFINERY-DATA-PRIORITY-REGISTER.csv): source URLs, acquisition status, refinery specificity and suitability for heat-integration research.

- [Executable study protocol v1.1](research-management/EXECUTABLE-STUDY-PROTOCOL-v1.1.md): predeclared case gates, estimands, analysis sequence, scenario rules, robustness criteria, conditional fouling gate and stop/go requirements. This is a protocol draft, not a report of completed model runs.
- [G2 case eligibility worksheet](research-management/CASE-ELIGIBILITY-WORKSHEET-G2-2026-12-17.md): evidence-based provisional screening of PTA, fouling and temporal-validation eligibility; not final independent validation.
## Research design — 17 December 2026
- [Provisional research design charter v1](research-management/RESEARCH-DESIGN-CHARTER-v1.md): scope, work packages, data boundaries, methods, validation hierarchy and stop/go gates.
- [Research questions and testable hypotheses v1](research-management/RESEARCH-QUESTIONS-HYPOTHESES-v1.md): operational research questions, hypotheses, endpoints and analysis safeguards.
- [Provisional case-selection and claim-boundaries register](research-management/CASE-SELECTION-AND-CLAIM-BOUNDARIES-v1.csv): candidate cases, provenance, QA constraints and permitted claims.
- [Provisional novelty and prior-work map](research-management/PROVISIONAL-NOVELTY-AND-PRIOR-WORK-MAP-v1.md): closest prior work, non-novelty boundaries and remaining novelty checks.

## Start here
- [Dataset index](datasets/README.md)
- [Acquisition and validation status](datasets/DOWNLOAD-STATUS.md)
- [Source register](DATA-SOURCES.md)
- [PINCHCO benchmark index](datasets/PINCHCO-Benchmarks/README.md)
- [OpenHENS archive](datasets/OpenHENS-benchmarks/README.md)
- [Minimum-matches archive](datasets/min-matches-benchmarks/README.md)
- [Canonical normalized stream data](datasets/normalized/core-streams-canonical-v1.csv)
- [Row-level independent balance audit](datasets/normalized/stream-energy-balance-audit-detail.csv)
- [Data acquisition requests](requests/README.md)

## Licence
There is no blanket licence for all third-party content. Each source retains its own licence and restrictions. Some sources permit CC BY reuse, some CC BY-NC or non-commercial reproduction only, some prohibit derivatives, and some provide no explicit data licence. Review the per-dataset licence/provenance notes before redistribution or commercial use.

## Data acquisition tracker and additional HCU transcription
- [Data acquisition and completion tracker](DATA-ACQUISITION-TRACKER.md) summarizes each outstanding data request, public availability and next steps.
- [Primary-source PDF/spreadsheet binary register](literature/PRIMARY-SOURCE-BINARY-REGISTER.md) distinguishes linked sources from binaries actually held in this repository.
- [Preem HCU 2015 appendix transcription](datasets/Preem-LYR-HCU-2015-transcription/README.md) contains a limited 19-stream / 32-temperature appendix transcription; it is not the full refinery inventory.
- [Swedish 212-stream provenance clarification](requests/06_SWEDISH_212_STREAM_DATA_REQUEST.md) is prepared; the 2020 paper cites the Preem LYR 2013 report, so cross-check the underlying source before counting it independently.
- [EPA 2011 refinery ICR component register](datasets/EPA-2011-Refinery-ICR/COMPONENT-REGISTER.md) describes the official non-CBI files and their limits.
- [Thermophysical-property request template](requests/07_STREAM_THERMOPHYSICAL_PROPERTY_DATA_DICTIONARY_REQUEST.md) standardizes missing property and sensor-metadata requests.

## Current acquisition status (17 December 2026)
- [Verified 17 December acquisition and QA update](datasets/ACQUISITION-STATUS-2026-12-17.md): IndustryHeat-EU, OIL-019 and OPSU 2026 additions, with their scientific boundaries and outstanding source discrepancies.
- [Verified eight-item acquisition status](datasets/ACQUISITION-STATUS-2026-12-15.md) separates archived data from author-access blockers and binaries that could not be mirrored.
- [EPA Component 3 public extraction notes](datasets/EPA-2011-Refinery-ICR/COMPONENT-3-EXTRACTION-NOTES.md) and [selected nine-record feed chemistry CSV](datasets/EPA-2011-Refinery-ICR/processed/component3-feed-chemistry-selected-9-records.csv) contain a traceable partial transcription of official non-CBI published tables; this is not the complete ICR workbook.
- [Primary source binary download index](literature/SOURCE-BINARY-DOWNLOAD-INDEX.csv) lists verified public source URLs, size/licence notes and whether each original binary is actually mirrored.
- [Thermophysical-property coverage matrix](datasets/normalized/THERMOPHYSICAL-PROPERTY-COVERAGE-MATRIX.csv) shows, source by source, which stream properties are reported, derived, partial, aggregate-only or unavailable.
- [Additional public data extracts and raw-data acquisition templates](datasets/ACQUISITION-UPDATE-2026-12-15.md) describe EPA tables, Rijeka metadata and acquisition boundaries.
- [EPA public component and docket crosswalk](datasets/EPA-2011-Refinery-ICR/EPA-DOCKET-ITEM-CROSSWALK.csv) lists the Component 1–4 non-CBI file types and exact public docket document IDs, with a binary-mirror status for each item.
- [Swedish refinery steam-header and unit metadata](datasets/Swedish-refinery-2020/processed/utility-system-conditions.csv) and [process-unit abbreviation legend](datasets/Swedish-refinery-2020/processed/process-unit-abbreviation-legend.csv) add published site/utility context; these do not substitute for the missing 212 stream-level rows.
- [REF-X 1,240-day measurement evidence and channel structure](datasets/refinery-preheat-train-dynamic-model-2022/1240-DAY-PRIMARY-SOURCE-EVIDENCE.md) documents the source-reported 1,240 daily points, five flow channels and seventeen temperature channels (27,280 point-values), plus preprocessing and the absence of the raw historian file.
- [Original public source binaries](datasets/raw-public-binaries/README.md) are stored without modification; their SHA-256 manifest is committed alongside the files when the acquisition workflow completes.
- [2022 REF-X published thermophysical-property coverage and limits](datasets/refinery-preheat-train-dynamic-model-2022/THERMOPHYSICAL-PROPERTY-AVAILABILITY.md) records the five-fluid Table 4 fields and clearly distinguishes them from unavailable pressure, composition and enthalpy values.
- [Final verified acquisition result — 15 December 2026](datasets/FINAL-ACQUISITION-RESULT-2026-12-15.md): verified binary archive inventory, failed transfers and remaining author/refinery-owner access requirements.
- [Additional acquisition/source-verification update — 15 December 2026](datasets/ACQUISITION-STATUS-UPDATE-2026-12-15.md): newly structured Swedish, Rijeka and Preem published evidence and remaining access-gated items.
- [Case 23 primary-source energy-balance review](datasets/PINCHCO-Case-23-Bandar-Imam/ENERGY-BALANCE-PRIMARY-SOURCE-REVIEW.md): verifies C4/C8/C10 against the publisher PDF and preserves unresolved source discrepancies.


- `datasets/Nynas-refinery-2011/`: 22 published Nynas distillation-section stream rows with a separate (\dot m C_p\Delta T) QA screen; not raw historian data.


- `datasets/Zawiya-refinery-CDU-2026/`: nine published streams for Zawiya atmospheric-distillation Unit 10 (2026 paper), kept as a separate data version from Rahouma et al. (2022) because the source reports different hot-utility targeting on the same CDU.


- `datasets/Zawiya-refinery-CDU-2026/`: nine published streams for Zawiya atmospheric-distillation Unit 10 (2026 paper), kept as a separate version from Rahouma et al. (2022) because the source reports different hot-utility targeting on the same CDU.


- `datasets/Shiraz-refinery-distillation-2016/`: seven published operating-data streams from Shiraz Oil Refinery's distillation preheat section and a six-exchanger schedule from the 2016 source paper.


- `datasets/Zawiya-refinery-CDU-2022-Rahouma/`: original 2022 published stream table, source duty audit and row-by-row 2022/2024/2026 data-version reconciliation for the same Zawiya CDU.


- `datasets/Kaduna-refinery-VDU-pinch-2021/`: eight published PFD-derived streams from Kaduna Refinery's vacuum distillation unit, with unit-normalized values and source-formula QA.


## Energy-balance audit update — 16 December 2026
- [Consolidated energy-balance control and data-quality audit](datasets/normalized/ENERGY-BALANCE-CONTROL-AND-DATA-AUDIT-2026-12-16.md) records the current 180-row audit, evidence classes, discrepancy thresholds, source-level exceptions and reproducibility paths.
- A column-mapping error in the earlier Kaduna VDU reconciliation was corrected. The revised check uses original source CP and unshifted stream endpoints; shifted temperatures are reserved for DeltaTmin targeting. All eight Kaduna duties remain source-formula-derived and are not independent validation.
- Current audit inventory: 137 direct arithmetic-check rows, 42 derived/non-independent rows and 1 row with missing/other prerequisites. These are literature/benchmark consistency checks, not 137 independent historian measurements.
- Main unresolved source discrepancies remain PINCHCO Case 23 C10 and Zawiya CDU 2022 C-1/C-2. Source values are preserved.


## Master data acquisition and QA log
- [Master data acquisition, provenance and QA log (16 December 2026)](datasets/DATA-ACQUISITION-AND-QA-MASTER-LOG-2026-12-16.md) consolidates the refinery/industrial source inventory, public binary archive, normalized/benchmark counts, energy-balance findings, access blockers and correction history.

- [180-row energy-balance audit rerun](datasets/normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md): complete arithmetic recalculation of the archived audit, including the Case 15 source-provenance correction; not a claim of full fresh PDF re-transcription.

- [180-row energy-balance audit rerun](datasets/normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md): full arithmetic recalculation with Case 15 and Case 22 CP provenance crosswalks.

- Machine-readable outputs: [180-row audit rerun](datasets/normalized/stream-energy-balance-audit-rerun-2026-12-16.csv) and [dataset-level summary](datasets/normalized/stream-energy-balance-audit-rerun-summary-2026-12-16.csv).

## Research management and master checklist

The research workflow is controlled through the [Research Management System](research-management/README.md). Start each work session from [Current Status](research-management/CURRENT-STATUS.md), follow the [Master Roadmap](research-management/MASTER-ROADMAP.md), and update the [Master Checklist](research-management/MASTER-CHECKLIST.md). Evidence, decisions, external data requests, experiments and session changes are recorded in dedicated registers under research-management/. Tasks are not marked complete without verifiable evidence and acceptance criteria.


## Verified dataset processing update — 17 December 2026
- IndustryHeat-EU v1.2.0: archive acquisition/inventory CI passed; 56 CSV tables, 28 geographic regions and 313 process mappings.
- OIL-019: eight original synthetic CSVs / 210,820 rows archived and structurally checked; one physically impossible conversion value is flagged. Synthetic-only use.
- Oil-field OPSU 2026: six published streams and exchanger tables transcribed; independent CP/duty and exchanger-area checks passed. Table 4 scale/arithmetic conflicts and Table 1 notation ambiguity remain explicitly unresolved; Table 5 is not transcribed.
- Acquisition tracker, dataset index, source register and validation-status notes were updated. Raw industrial historian blockers remain open; no external data requests were sent.

- OpenHENS: 18 mixed-sector benchmark CSVs / 213 process streams independently profiled; canonical stream view, SHA-256 inventory and zero-flag QA committed (CI 49949351813). Not refinery-only.


## Minimum-matches archive audit — 17 December 2026
- [Independent MUC/MNM/GAMS QA report](datasets/min-matches-benchmarks/validation/QA-REPORT.md): 51 MUC inputs, 54 derived MNM instances and 18 GAMS files; 1,750 interval residual checks passed.
- [Large-scale generator provenance](datasets/min-matches-benchmarks/UPSTREAM-LARGE-SCALE-GENERATOR-PROVENANCE.md) explains the 3 MIP-only large-scale outputs whose generated MUC snapshots are not archived.
- The archive is algorithmic benchmark data only, not refinery historian evidence.


## Repository-wide data staging and integration controls

The generated source-cell staging layer is documented under [`datasets/processed/quality-and-normalization/`](datasets/processed/quality-and-normalization/README.md). It contains 16,705,742 manifest-listed source-cell records in 17 compressed shards; these are **not** process observations. Workbook extraction is bounded (84 sheets profiled, 21 incomplete; at least 201,579 nonempty cells omitted). The staging data are not approved for direct model training.

Read the [pipeline methods and limitations](datasets/processed/quality-and-normalization/PIPELINE-METHODS-AND-LIMITATIONS.md), [staging data dictionary](datasets/processed/quality-and-normalization/STAGING-DATA-DICTIONARY.md), [canonical integration contract](research-management/CANONICAL-DATASET-SCHEMA-AND-INTEGRATION-v1.md) and [current research status](research-management/CURRENT-STATUS.md) before constructing a modelling cohort. Laboratory, cement-rig, process-dynamic, refinery-context and refinery-stream records must remain separate unless physical, temporal, provenance and licence compatibility are demonstrated.


## Open industrial Historian and process time-series sources (17 December 2026)

See [datasets/open-industrial-historian/README.md](datasets/open-industrial-historian/README.md) for seven new source dossiers: Motor Oil Greece refinery compressor DCS, Arab Potash ABB 800xA centrifuge Historian, Aker BP Valhall/Cognite, Petrobras 3W v2, Equinor Volve, Zhejiang chemical-plant boiler DCS and Gelfilter chemical-plant run-to-failure data. These are source records, not claims that new raw binaries have been copied here. The TUM continuous-distillation mini-plant ZIP is already archived once and was not downloaded again.


## Current dataset inventory and evidence coverage

The authoritative 46-record inventory, folder-alias crosswalk, review-status counts, raw time-series availability and independent refinery-Historian gap are documented in [`research-management/DATASET-COVERAGE-AUDIT-2026-12-17.md`](research-management/DATASET-COVERAGE-AUDIT-2026-12-17.md). The master record is [`research-management/MASTER-DATASET-REGISTER.csv`](research-management/MASTER-DATASET-REGISTER.csv). A CLOSED evidence-review status does not mean raw Historian acquisition or independent validation is complete.


## External AI dataset-download search — 17 December 2026
- [Independent audit of external AI download leads](literature/EXTERNAL-AI-DATASET-LEADS-AND-DOWNLOAD-LINKS-AUDIT-2026-12-17.md) documents all eight priority refinery sources, the alternative datasets, verification limits and next actions.
- [Machine-readable candidate register](literature/EXTERNAL-AI-DATASET-LEADS-AND-DOWNLOAD-LINKS-REGISTER-2026-12-17.csv) separates public pages, direct files, access blockers, data class, licence and verification status.
- No new raw refinery Historian binary was acquired in this pass. RareTech is only a potential PHE auxiliary benchmark; the claimed 11-HX Figshare record remains unverified; GitHub optimization outputs are simulated/calculated; Petrobras 3W is upstream oil-well data already documented under `datasets/open-industrial-historian/`.

## Fouling model design audit — 17 December 2026
- [REF-X model input sufficiency audit](research-management/REFX-MODEL-INPUT-SUFFICIENCY-AUDIT-2026-12-17.md): separates a possible nominal/scenario model from unavailable 1,240-day reproduction and independent validation.

- [Computational method specification v1](research-management/COMPUTATIONAL-METHOD-SPECIFICATION-v1.md): canonical units, Pinch targeting, evidence classification, uncertainty scenarios, conditional fouling equations and verification tests.
- [REF-X model input sufficiency audit](research-management/REFX-MODEL-INPUT-SUFFICIENCY-AUDIT-2026-12-17.md): separates a possible nominal/scenario model from unavailable 1,240-day reproduction and independent validation.


## Reproducible PTA implementation — 18 December 2026

- [PTA engine usage and method notes](PTA-ENGINE-README.md)
- [PTA implementation and initial refinery case-run report](research-management/PTA-IMPLEMENTATION-AND-CASE-RUN-REPORT-2026-12-18.md)
- [Machine-readable PTA case summary](results/pta/CASE-SUMMARY-2026-12-18.csv)
- [PTA source and artifact provenance manifest](results/pta/PROVENANCE-MANIFEST-2026-12-18.json)

The implementation is a constant-CP sensible-heat Problem Table Algorithm, with unit tests, a JSON output schema, a source-hash-guarded case runner and a GitHub Actions workflow. The verified initial runs cover the Shiraz distillation 2016 table at its reported ΔTmin and the Zawia reformer 2026 table across the declared 10–30 °C sensitivity grid. These are published-table reproductions, not raw Historian or independent sensor-level validation. GitHub Actions runs were observed for this branch, but both attempts failed before exposing job steps; the job log endpoint returned 404. Local checks are not CI success, and runner/permission failure remains unresolved.


### Full data citations and source provenance

- [PTA data pack and complete references](research-management/PTA-DATA-PACK-AND-FULL-REFERENCES-2026-12-18.md)
- [Structured PTA source register (CSV)](research-management/PTA-SOURCE-REGISTER-2026-12-18.csv)

The data pack records the exact source papers, DOI/landing/PDF links, source table and printed page for every input table, row-level stream transcriptions, duty provenance, reuse/licensing constraints, SHA-256 and Git blob identifiers, all six PTA target rows, and unresolved source/precision issues. The source CSVs remain at their original dataset paths; no article PDF is republished by this addition.


## Zawiya CDU 2026 PTA case

- [Zawiya CDU 2026 stream table and source notes](datasets/Zawiya-refinery-CDU-2026/README.md)
- [Zawiya CDU 2026 PTA transcription/reproduction QA](datasets/Zawiya-refinery-CDU-2026/validation/PTA-REPRODUCTION-QA-2026-12-18.md)
- [Source-version audit and PTA reconciliation](research-management/ZAWIYA-CDU-2026-PTA-SOURCE-AND-VERSION-AUDIT-2026-12-18.md)

The September 2026 nine-stream table is selected for the primary PTA run. The 2022 source version remains separate because its reported hot-utility target differs by approximately 374.4 kW; the 2024 and 2026 versions are treated as one data lineage. This is published-table reproduction, not raw Historian validation.


## Zawiya CDU source-version crosswalk

The 2024 and 2026 publications reproduce the same nine-stream table at displayed precision. The 2022 article repeats the same CP and temperature endpoints but contains major inconsistencies in the C-1/C-2 enthalpy values and a further C-2 Figure 5/Table 1 discrepancy. See [the full 2022–2026 source-version audit](research-management/ZAWIYA-CDU-2022-2026-SOURCE-VERSION-CROSSWALK-2026-12-18.md). The 2022 utility target is not reproducible from its published CP/T table and is retained as a comparison-only result.
