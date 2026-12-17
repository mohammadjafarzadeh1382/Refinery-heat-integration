# Research session log — 2026-12-17

## Purpose
Consolidate the verified work completed in this session and provide a durable hand-off without duplicating source data or changing established dataset classifications.

## Repository state checked
The default-branch records were re-read before preparing this log:
- `research-management/CURRENT-STATUS.md`
- `datasets/README.md`
- `datasets/ACQUISITION-STATUS-2026-12-17.md`
- `research-management/MASTER-DATASET-REGISTER.csv`

## Newly completed source re-extraction: PINCHCO Case 24
The source-specific records are already stored in the dataset directory and remain the authoritative data artifacts:
- Dataset directory: `datasets/PINCHCO-Case-24-Crude-Fractionation/`
- 13 process streams (11 hot, 2 cold); 2 utility rows.
- 18 Table 24.3 records, 15 reduced-grid records, and 23 network/result records.
- Re-extracted source tables and Figure 24.5 were separated into machine-readable files.
- Maximum stream-duty arithmetic difference: 0.05 kW.
- Aggregate process/utility balance: -0.02 kW.
- Utility cost, area/investment, and TAC reproduce the printed Table 24.2 values at source precision.
- Dedicated CI run: [50046880287](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50046880287) — SUCCESS.

### Evidence boundary
Case 24 is a published steady-state heat-exchanger-network benchmark. It is not raw plant historian data, not a fouling time series, and not independent industrial validation. The original source PDF is linked but not mirrored; redistribution permission for the PDF/transcribed tables has not been established. Independent match-level re-synthesis and proof of global optimality remain open under P7-02.

## Related repository records
- Dataset index and QA summary: `datasets/README.md`
- Acquisition and lineage status: `datasets/ACQUISITION-STATUS-2026-12-17.md`
- Master dataset register: `research-management/MASTER-DATASET-REGISTER.csv`
- Master project status and phase tracking: `research-management/CURRENT-STATUS.md`

## Open research constraints retained
- Raw, authorized, timestamped refinery historian data have not been acquired for the identified literature families.
- Independent temporal validation on raw industrial historian data remains blocked.
- Literature publications that may reuse the same plant campaign are not counted as independent datasets unless row-level lineage is established.
- Source-reported, transcribed, digitized, reconciled, derived, simulated, and synthetic records must remain explicitly distinguished.
- No unavailable source values, missing observations, or licences are to be inferred or fabricated.

## Next action
Continue the alphabetical dataset audit from the repository's master directory inventory. For each dataset, preserve original source files, record checksums and licensing, produce reproducible row-level QA, update the master register and status files, and verify the corresponding CI run before marking the dataset complete.


## First-level dataset-directory coverage reconciliation

- Compared the live `main` recursive Git tree against the prior first-level coverage CSV.
- Found 47 first-level `datasets/` directories, not 43. The previous CSV omitted INA-MOL-Rijeka-2025, Japan-four-refineries-2022, Polish-CDU-26-exchanger-fouling-2018 and open-industrial-historian.
- Verified that the first three already had QA packages; the historian source register already had a README and acquisition register.
- Rebuilt the CSV and Markdown coverage report for all 47 directories. The uppercase EU28 folder is explicitly classified as a navigation alias to the canonical 2020 folder.
- Live tree snapshot: 1219 tracked files and 223 directory entries at `52827bdaef92c8988b9b388a969bcdf01b6bc762`.
- Final presence classes: HAS_REVIEW_OR_QA_ARTIFACT=27, NAVIGATION_ALIAS=1, NO_REVIEW_ARTIFACT=3, README_ONLY=16.
- Added `scripts/validate_dataset_directory_coverage.py` and integrated it into the repository-inventory GitHub Actions workflow.
- Scientific limitation: folder coverage is not dataset independence, scientific validation, or proof of raw Historian acquisition.
- Next content audit: `datasets/independent-historian-validation/` (protocol, schema, status and REF-X linkage).


## Independent Historian validation-package audit

- Audited the independent validation status, protocol, raw observation schema, REF-X dossier, Figure 15 channel inventory and the 2020/2022 same-network documentation.
- Clarified the source count: the thesis reports 5 flow + 17 temperature indicators (22 total); Figure 15 shows only 10 plotted inlet series (5 + 5), not the full panel.
- Added five normalized, header-only companion schemas for tag dictionary, event log, laboratory assays, property basis and file manifest.
- Added QA report, deterministic structural validator and a dedicated GitHub Actions workflow.
- No raw Historian files were received; no author email was sent; no permission or independent validation is claimed.
- Rebuilt the first-level directory inventory after these additions: 1228 tracked files, 224 directory entries and 47 first-level dataset directories at `3653e2a60c1f3bc7cde15f83af1916fae3bc6aa1`.
- Updated coverage classes: HAS_REVIEW_OR_QA_ARTIFACT=28, NAVIGATION_ALIAS=1, NO_REVIEW_ARTIFACT=2, README_ONLY=16.


### CI result for the independent Historian package

- Dedicated run 50087568082 completed SUCCESS.
- The first attempt correctly exposed a validator-side expected-column mismatch in the Table 3 transcription (11 columns = 2 descriptors + 9 exchanger sections). The validator expectation was fixed; the source CSV was not modified.
- Passing checks are structural/provenance checks only. Raw historian acquisition and independent model validation remain blocked.


## Automated verification
- Repository inventory and first-level dataset coverage CI: run 50087894072 — SUCCESS.
- Master dataset register integrity CI: run 50087894041 — SUCCESS.


## Preem LYR Part II 2014 — source-table extraction and lineage QA

- Identified the public Chalmers Part II report (2014), which explicitly states it uses the Part I stream inventory.
- Transcribed Table 5 (ICR 810, 19 rows) and Table 6 (MHC 240, 12 rows) into separate CSVs under `datasets/Preem-LYR-2013/part-ii-2014/`.
- Preserved source literals including ICR `R-1802`; flagged narrative mismatch with `R-8102`.
- Classified MHC H-2401 flue-gas 6.1 MW as a fictional/assumed cooler for waste-heat screening, not a measured process stream.
- Arithmetic diagnostics: ICR hot/cold sums 239.5/178.6 MW (difference +60.9 MW); MHC 138.3/111.6 MW including flue-gas row (difference +26.7 MW). Differences are unresolved table-scope diagnostics, not asserted closed energy balances; no values were adjusted.
- Cross-linked 2013/2014 Preem reports to the 2020 Swedish 212-stream paper. The latter cites both reports but states most 212 streams were collected in 2008; exact row identity with Part I/Part II is unproven. No merge or independent-dataset count added.
- Added deterministic validator and GitHub Actions workflow. CI run 50098457045 SUCCESS.
- Updated Preem and Swedish README files, QA report, master dataset register and CURRENT-STATUS.
- Rights boundary: 2014 report is copyright-protected with no open redistribution licence identified; preserve private research traceability only pending permission. Full-site 2013 workbook remains unreceived.


## Preem ICR/HCU 2014–2015 source-lineage crosswalk

- Compared 2014 Part II Table 5 against 2015 thesis Table 9.1 by stream identity and all published temperature/duty fields.
- One-to-one mapping: 19/19 rows.
- Inlet temperatures: 19/19 match after rounding 2015 values to 1°C; target temperatures: 19/19.
- Duties: 18/19 match after rounding to 0.1 MW. Stream 810-5B is the sole exception: 23.3 MW (2014) versus 23.36435 MW (2015), +0.06435 MW difference; both retained.
- Four slash-separated readings in Table 9.2 remain literal; 810-5B and 810-16 names remain flagged for visual verification; estimate-highlight flags remain unassessed.
- Added crosswalk CSV, HCU QA report, stronger validator checks and expanded CI path filters.
- Data classification: same underlying 19-row ICR/HCU stream set, not independent datasets; the additional 32 temperature points are not time-series observations.


## Shiraz refinery 2016 preheat-train HEN — engineering QA

- Rechecked seven stream rows and six Table III exchanger schedule rows against the public PDF.
- All seven stream Q values agree with FCP × absolute endpoint temperature span within 0.01683%.
- Hot/cold stream totals: 25,813.2/25,813.4 kW; exchanger schedule duty total: 25,813.2 kW; overall residual 0.2 kW.
- LMTD-based area reproduction agrees with all six reported areas within 0.038 m².
- Cost formula reproduces E101–E105. E129's reported USD 300,134.9 matches three units of 230 m² each (E129 A/B/C) rather than one 690 m² unit; recorded as a supported grouping inference, while source's six-exchanger wording is retained.
- Open discrepancy: applying global stream FCP to each individual exchanger terminal-temperature segment yields residuals up to 1,156.9 kW despite good stream/network total reconciliation. No source values adjusted; possible flow split/basis/temperature-table issue unresolved.
- Added side-duty and design/cost reproduction CSVs, QA report, deterministic validator and dedicated workflow. CI 50101113860 SUCCESS.
- Classification remains published steady-state benchmark; author-calculated Q from operating inputs, not raw Historian or independent duty measurement.


## Suez ADU 2023 — detailed aggregate scenario QA

- Re-read the existing source metadata and aggregate CSVs; no new raw or supplementary stream data were acquired.
- Added `datasets/Suez-refinery-ADU-2023/QA-REPORT.md` and `validation/scenario-recalculation.csv`.
- Mode 1 Table 3 hot utility reduction recalculates to 13.49%, consistent with 13.5%; Table 3 cold reduction recalculates to 11.69%, not 12.3%. Narrative cooler components sum to 26.0941 MW and narrative target 22.86 MW gives 12.40%, indicating a different baseline/target basis. The 25.816 MW Table 3 base and 26.0941 MW narrative sum remain distinct.
- Mode 2 Table 4 graphical values recalculate to 21.13% hot and 19.68% cold, consistent with published rounded percentages. Section 3.2.3.2 hot target 22.937 MW, conclusion 22.2/24.35 MW, and Table 4 22.2743/24.412 MW remain separately preserved; no value was silently corrected.
- Confidential supplementary Table S1 remains NOT OBTAINED. The article's actual-industrial-data claim does not make the underlying stream table or Historian publicly available. No raw timestamps, tags or fouling histories were acquired.
- Dataset classification remains aggregate ADU scenario evidence; not stream-level HEN, not raw Historian, not fouling validation. CC BY-NC-ND 4.0 reuse restrictions remain applicable.

## Swedish refinery 2020 — aggregate energy and lineage QA

- Added `datasets/Swedish-refinery-2020/QA-REPORT.md` and `validation/aggregate-reconciliation.csv`.
- Reconciled published aggregate identities: 1,226−409=817 MW; 650+167=817 MW; 409+25=434 MW. The 1,372−1,226=146 MW difference is retained as a diagnostic between separate hot/cold inventories, not called a closed network balance residual.
- Confirmed the published 212-stream count (122 hot, 90 cold), but no machine-readable 212-row stream table or raw timestamped Historian is available.
- Reviewed citation lineage to Preem LYR 2013/2014. The Swedish paper says most data were collected in 2008; Part II describes Part I process-system screenshots from 2010-04-23. This establishes a cited source-family relationship, not row-level identity. No merge or independent-campaign claim was made.
- Added links in both dataset READMEs and the top-level datasets README; updated both existing master-register rows.

## Research boundary and next action

- The Suez and Swedish source packages are now documented at aggregate level. Neither closes the central raw-Historian acquisition gap.
- Next technical priority remains auditing sources that may expose time-resolved fouling/deposit-aging behaviour (including the Preem/US deposit-aging publication already catalogued under `industrial-refinery-fouling/PREEM-US`). Before adding records, verify the exact source, measurement cadence, data availability, reuse rights and whether reported time windows are raw observations or derived summaries.
- Do not claim that the 2018 deposit-aging paper has been newly audited in this session; it is a next-step candidate only.


### Aggregate QA verification status

- Manually re-read both new CSV outputs from GitHub after commit. Suez recalculation CSV: 5 data rows, 9 columns on every row; the principal Mode 1 and Mode 2 percentages match the documented calculations. Swedish reconciliation CSV: 5 data rows; three aggregate identities and stream count pass; the 146 MW inventory difference remains DIAGNOSTIC_ONLY.
- Added dedicated workflow `.github/workflows/validate-aggregate-refinery-qa.yml` and validator `scripts/validate_aggregate_refinery_qa.py`.
- Workflow run [50113312117](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50113312117) was triggered, but both attempts failed before any job step: GitHub reported runner_id=0, empty runner_name and no steps. This is recorded as a runner-assignment/infrastructure failure; it is **not** represented as a data-test failure or a successful CI run. Retry remains subject to runner availability.

## INA/MOL Rijeka 2025 — expanded method and metric reconciliation

- Re-read the full MDPI article sections on model development, validation, results, equations, tables and assumptions.
- Added `datasets/INA-MOL-Rijeka-2025/METHODOLOGY-REVIEW-2026-12-17.md` and `model-metric-reconciliation.csv`.
- Arithmetic findings: XGB-cold Table 9 central bins imply 98.48% within ±0.3 K vs 95.1% in narrative; XGB-hot Table 10 bins imply 89.90% within ±1 K vs 83.6% in narrative. Table 10 has 166 unrepresented residuals; Table 8 has 114 unrepresented residuals. LSTM-hot Table 8's represented bins still reproduce the 90.9% within ±1 K narrative.
- Table 4's LSTM history range is 2–25, whereas the method text says 2–24; selected history length is 12.
- Documented unresolved methodological limits: operator-assumed clean baseline, non-conventional 1,000-row onset window, incomplete time-aware CV description, no pressure-drop channel, inferred/model-dependent Rf, no row-aligned crude assays, unverified Cmin assumption and scenario-based CO2/economic estimates.
- Updated the dataset QA/README and master register. No raw historian data was acquired, no model was rerun, no values were corrected, and no external validation is claimed.

### CI verification note — Rijeka method review

- The dedicated Rijeka source-evidence workflow and master-register workflow were triggered by the commits, but their jobs completed with `runner_id=0`, blank runner name and no execution steps.
- Workflow runs: [50114526010](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50114526010), [50114536074](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50114536074), [50114526069](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50114526069), [50114536161](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50114536161), [50114581009](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50114581009).
- These are runner-assignment/infrastructure failures, not executed validator failures. No CI success is claimed. Files were independently fetched back from GitHub after commit; the metric reconciliation arithmetic was manually rechecked.

## Rijeka / Preem deposit-aging cross-publication audit

- Reviewed the full public 2017 HEFC PDF for Ishiyama et al. (journal version DOI 10.1080/01457632.2018.1522072), the open-access 2020 Springer deposit-ageing visualization paper (DOI 10.1007/s41660-019-00104-8), the 2022 Rijeka fouling paper (DOI 10.1080/01457632.2021.2016149), the 2024-online/2025-issue Rijeka neural-network paper (DOI 10.1080/10916466.2024.2399738), and the 2025 Sensors paper.
- Created `literature/RIJEKA-PREEM-FOULING-LINEAGE-AND-AGEING-AUDIT-2026-12-17.md`.
- Confirmed that the three Rijeka papers acknowledge the same refinery and use operating-data methods, but exact exchanger identity and row/time overlap are unresolved. They are one linked publication family, not three proven independent datasets.
- Classified the 2020 22-shell network study as modelled/simulated: its network is based on Panchal & Huang-Fu (2000), with modified inputs and assumed fouling/ageing scenarios. It is not a measured plant time series.
- Confirmed 2017 HEFC and journal versions are the same Preem/US case-study source family. Preem and US remain distinct sites.
- Identified unresolved US event-E boundary: table date 2008-10-28 to 2009-01-02 versus Figure 6 axis ending around 2008-11-06 and stated end-2008 shutdown. Retained source date; flagged the uncertainty.
- Updated Preem/US QA and README, Rijeka canonical lineage audit, dataset index, master register and current status. No raw Historian records were acquired; no digitized series or synthetic records were created.

### CI verification — lineage audit

- Preem/US source-evidence workflow [50118280805](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50118280805) and master-register workflow [50118280709](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50118280709) were triggered.
- Both jobs returned runner_id=0, blank runner name and no execution steps. This is a runner allocation/infrastructure failure, not a validator result. No CI success is claimed. All affected files were fetched back from GitHub after commit.

## Algiers and Brazil cross-case audit

- Rechecked publisher sources for Kouidri et al. (2025) Eng DOI 10.3390/eng6050085, Kouidri et al. (2025) SAGE DOI 10.1177/16878132251344071, Apio et al. (2023) DOI 10.1080/00986445.2023.2202316 and Soares et al. (2025) DOI 10.34178/jbth.v8i4.523.
- Created `literature/ALGIERS-BRAZIL-FOULING-CROSSCASE-AUDIT-2026-12-17.md`.
- Found an internal SAGE Table 2 vs Table 3 flow-range conflict for both MFC and MFH; preserved all printed values and flagged for author clarification.
- Flagged E101/E102 process narrative versus experimental dataset boundary in SAGE; no inference that E102 records are part of the E101 campaign.
- Confirmed two Algiers 2025 papers share E101 CBA and the same stated 290-day period; they remain one likely overlapping campaign, not two independent datasets.
- Kept Apio 2023 and Soares 2025 Brazil records separate because no common refinery, tags or historian overlap is established. Distinguished EKF-estimated/smoothed values from measurements.
- Updated Algiers source-lineage report/README, Brazil Soares and Apio QA, industrial fouling README and master register. No raw Historian data or synthetic observations acquired/created.

## EORC / TOTAL thermo-hydraulic data-boundary audit

- Reviewed the EORC 2017 Applied Energy full manuscript and official TotalEnergies Grandpuits chronology, in addition to the 2013 EORC and 2022 SmartPM publisher records.
- Created `literature/EORC-TOTAL-THERMOHYDRAULIC-FOULING-AUDIT-2026-12-17.md`.
- EORC E155AB 1,256-day window: 9% gross-error exclusions; intermittent shell-side outlet temperature; interpolation and heat-balance reconciliation; measured and model-derived outputs explicitly separated.
- Extended EORC source evidence from 25 to 32 rows and validator assertions for the new data states.
- TOTAL: retained Normandy and Grandpuits as separate sites and the 2019 conference / 2022 journal versions as one publication family. Added official Grandpuits March 2021 refining cessation and clarified that 2019–2022 is a publication identifier, not the historian time span.
- Extended TOTAL source evidence from 22 to 24 rows and updated validator, QA and README.
- Updated master register and current status. No raw Historian data, synthetic time series or graph-digitized values were added.

### CI execution note — EORC / TOTAL audit

- EORC workflow run `50120264238`, TOTAL workflow run `50120355276`, and master-register runs `50120264300`, `50120355368`, `50120467914` all ended with failure status before any steps were recorded. Direct job metadata show `runner_id=0`, empty `runner_name` and empty `steps`.
- Classified as Runner assignment/infrastructure failure, not a validator result. No CI success claimed. CSV row counts and unique evidence IDs were independently checked from GitHub file contents (EORC 32; TOTAL 24; master register 46 unique records). Python validators still require execution on an available Runner.


## Petrobras legacy FoulingTR lineage audit (2007–2013, rechecked 2024)

- Reviewed primary sources: Liporace & Oliveira (2007); Oliveira Filho et al. (2009); Costa et al. (2011) full proceedings PDF; Assis et al. (2013) publisher record; Lemos et al. (2013) full proceedings PDF; Gonçalves de Assis et al. (2024) PSE-BR proceedings.
- Created literature/PETROBRAS-LEGACY-FOULING-LINEAGE-AUDIT-2007-2013-2024-2026-12-17.md.
- 2011 single-exchanger source summary: 378 observations over 604 days (April 2005–December 2006) for estimation and 77 observations over 245 days (December 2008–August 2009) for post-shutdown prediction; no parameter refitting; source-reported average relative prediction error 8.9%.
- 2011 Rf is FoulingTR-derived from process measurements, not a direct Rf sensor. Raw 455 rows, timestamps, cadence, tags and calibration/quality records are not publicly included in the reviewed source.
- 2007 source reports 25 monitored exchangers; 2013 cleaning model reports 35 exchangers (IDs 28–62), five branches and a post-preflash monitoring exclusion. The equipment boundary difference remains unresolved.
- 2013 65 cleaning actions are optimization outputs over a 105-week model horizon, not historical cleaning work orders. The paper references 2009 for network/equipment data and Assis et al. (2012) for stream data.
- Extended Petrobras source-evidence ledger from 15 to 52 records and updated validator, QA, README, industrial dataset register, master register, current status and cross-case report.
- No raw Historian data were acquired, no plotted series were digitized, no synthetic observations were created, and no model was rerun.
- Dedicated validator workflow is .github/workflows/validate-petrobras-foulingtr.yml; actual Runner execution must be checked before declaring CI success.


### Final structure and CI check — Petrobras audit

- Re-fetched all changed Petrobras and registry files from GitHub.
- CSV parser checks: Petrobras source-evidence ledger 52 rows / 52 unique IDs / 7 columns; master register 47 unique dataset records / 20 columns; industrial fouling dataset register 7 records / 10 columns. All rows now match their header width.
- Fixed one unquoted comma in PTBR-044 and two pre-existing malformed CSV rows in the master register (PREEM-LYR-FULLSITE-2013 and PREEM-LYR-HCU-THESIS-2015). No source values were altered.
- Workflow runs for Petrobras source evidence: 50121716459, 50121725491, 50121734895, 50122122792. Master register runs: 50121839715, 50122122420, 50122137667.
- Jobs returned no recorded execution steps; no validator actually ran. CI is not marked successful, and the workflow failure is not treated as a data-validation failure.


## Industrial fouling dataset selection and validation matrix

- Rechecked the existing Algiers and Brazil source-family dossiers and their public primary-source records.
- Confirmed the two 2025 Algiers publications describe the same named E101 CBA asset and 290-day 2019 campaign; no independent dataset count is added. Existing unresolved flow-range and reciprocal-U unit conflicts remain acceptance blockers.
- Confirmed Soares et al. (2025) report 25 exchangers, seven branches, 57,225 records and 2014-09-01 to 2021-07-25, but the raw CSV remains unavailable; Apio et al. (2023) remains a separate Brazil case with undisclosed plant and raw-data scope.
- Created literature/INDUSTRIAL-FOULING-DATASET-SELECTION-AND-VALIDATION-MATRIX-2026-12-17.md, distinguishing acquisition priority from actual availability and specifying separate roles for training, temporal holdout, leave-one-exchanger/branch-out, hydraulic QA, cleaning-event analysis and cross-refinery external validation.
- Added Algiers E101 CBA 2019 and Brazil Soares 2025 as separate rows in datasets/industrial-refinery-fouling/dataset-register.csv; linked the matrix from the industrial fouling index and updated the status.
- No raw Historian rows, digitized series or synthetic observations were created. No raw-data acquisition or independent validation is claimed.


## EPA ICR — official public-asset and attachment-level audit

- Re-opened the current EPA landing page and reconciled its Component 1–4 listings against the committed acquisition manifest, dataset README, QA report and docket crosswalk.
- Confirmed the repository archive subset: 15 original binaries (Component 1 non-CBI ACCDB; three Component 2 ZIPs; eleven docket memorandum PDFs).
- Identified one separately listed Component 3 Excel workbook and eight separately listed Component 4 companion summary spreadsheets that are not in the repository. Added eight explicit spreadsheet rows to `datasets/EPA-2011-Refinery-ICR/EPA-DOCKET-ITEM-CROSSWALK.csv`.
- Clarified that each memo and its companion spreadsheet may share one docket URL; a mirrored memo PDF does not establish that the spreadsheet attachment was acquired. Attachment-level IDs and checksums remain unverified.
- Reconfirmed that EPA directs users to individual facility submissions in docket documents 0064–0069; the set has not been screened attachment-by-attachment for public/non-CBI status. Two standalone Component 2 ACCDB files remain unmirrored.
- Created `datasets/EPA-2011-Refinery-ICR/EPA-PUBLIC-ASSET-AND-ACCESS-AUDIT-2026-12-17.md` and updated the EPA README, component register and QA report.
- Scientific boundary: EPA ICR is supporting refinery/unit/emissions/feed-chemistry context, not a stream-level HEN dataset or raw Historian/fouling time series.
- No additional binaries were downloaded or committed in this step; no CI result is claimed for these documentation-only commits.


## EPA and Swedish primary-source audit closeout — 2026-12-17

- Re-opened the current EPA official landing page and reviewed the full Swedish 2020 article at MDPI and the Chalmers-hosted full-text PDF.
- EPA Component 1 and 2 schema-level findings, archived binary inventory and archive integrity boundaries were reconciled with the primary EPA page. Component 1 remains contextual facility/unit/energy data; Component 2 remains emissions/release-point data, not process hot/cold stream data.
- Re-reviewed the Component 3 technical memo: 130 submissions, 30 CBI claims, five workbook tabs, BDL/DLL/ADL handling and EPA's warning that some source data had not completed QA. The nine facility rows and Tables V-1–V-3 are partial PDF transcriptions; the full Excel workbook remains unmirrored.
- Reconciled Component 4: eight memo PDFs are archived; all eight companion summary spreadsheets are separately listed by EPA and remain unmirrored. Facility submissions 0064–0069 have not been screened attachment-by-attachment for public/non-CBI status. Two standalone Component 2 ACCDBs remain unmirrored.
- Swedish primary PDF confirms 11.4 Mt/y capacity, 16 process units, seven process areas, 90 cold + 122 hot streams, and 2008 collection of most exchanger temperatures/loads. The article does not provide the full machine-readable 212-row table.
- Rechecked the 1,226/1,372 MW aggregate totals and 409/167/650/25/434 MW heat/utility figures. Arithmetic identities 1,226−409=817; 650+167=817; 409+25=434 pass. The 146 MW hot/cold total difference remains diagnostic-only.
- Rechecked Table 1 (28 scenario rows) and utility headers (40, 22.4, 11.6, 4.6 bar(a)); unreported MP/LP superheat values remain unfilled.
- Reconfirmed Swedish article cites Preem LYR Part I/II, but its 2008 data basis is not proven row-identical to 2010 screenshots and 31 published Part II rows. No merge or independent-campaign claim.
- Created literature/EPA-SWEDISH-PRIMARY-SOURCE-AUDIT-CLOSEOUT-2026-12-17.md and appended this closeout to CURRENT-STATUS.md.
- Status: available-source review closed for EPA and Swedish; missing public attachments and the 212-row Swedish source table remain acquisition blockers. No new raw data or Historian rows were added. No new CI run is claimed.


## Preem and REF-X primary-source audit closeout — 2026-12-17

- Re-opened the complete Cambridge-hosted Ishiyama et al. Preem/US deposit-ageing paper and the primary REF-X papers/thesis (2019 E04 shell-side fouling paper, 2020 Processes article, 2022 Heat Transfer Engineering paper and Imperial PhD thesis).
- Preem: verified the two-site boundary, conference/journal de-duplication, three Preem exchanger groups and Table 2 ranges. Kept E45 Table 2 surface temperature 220–260 C distinct from period-A 220–240 C. Verified E45 periods A/B, α=50 h^-1 conditional on Ef=43.3 kJ/mol, roughness 43/200 μm sensitivity, assumed ±10% ΔP uncertainty, and fitted period-B ageing age/ka. Deposits were not laboratory analysed. US cleaning events A-E preserved; event E remains as printed but plot/shutdown boundary unresolved; some bypass actions were unrecorded.
- REF-X: verified 1,240 daily-average points, 5 flow +17 temperature indicators, 22 channels and 27,280 channel-time values. Figure 15 is only the five inlet-stream flow/temperature traces (10 channels). Verified HP-filter parameter 1300, 95% confidence filtering, missing-value time-series estimation, duty-based outlier removal, reported discard percentages and persistent tube/shell duty residual.
- Distinguished the 200-day thesis parameter-fit subset (days 250–450) from the separate 2019 E04 study (1,174 days = 445-day estimation +729-day forward prediction). E04 remaining heat-balance residual is within ±10%; duty is averaged from both sides; model-derived shell-side Rf fraction/deposit thickness/clearance blockage are not physical measurements. Direct plant pressure-drop validation was unavailable in the thesis network case.
- Verified 2022 network boundary: five physical exchangers, four double-shell, nine model sections; Table 3/4 roles; 37 exchanger/eight network model comparison is not 37 separate plant datasets. 1.4% cost difference is model-to-model.
- Reviewed license boundary: 2020 Processes article CC BY 4.0 does not release underlying refinery historian; thesis and 2022 journal content have NC-ND restrictions as documented.
- Created literature/PREEM-REFX-COMPREHENSIVE-PRIMARY-SOURCE-AUDIT-2026-12-17.md; appended detailed closeout to both dataset README/QA pairs; updated industrial dataset register and CURRENT-STATUS.md.
- Status: available-public-evidence audits closed for Preem and REF-X. Raw Historian exports, complete event logs, Table 4 source export, and author-confirmed overlap crosswalk remain acquisition blockers. No new CI run or raw data acquisition is claimed.


## Brazil and Petrobras public-source audit closeout

- Added the consolidated audit report `literature/BRAZIL-PETROBRAS-COMPREHENSIVE-AUDIT-AND-CALCULATION-RECONCILIATION-2026-12-17.md` and machine-readable arithmetic ledger `literature/BRAZIL-PETROBRAS-CALCULATION-RECONCILIATION-2026-12-17.csv`.
- Rechecked Soares et al. (2025): sqrt(MSE) reproduces the three published RMSE values to rounding. DNN leads MSE/RMSE/R² while Hybrid has the lowest MAE; this is metric-dependent, not a universal model ranking. The 2,520-day inclusive calendar span and 57,225 records yield 22.708 records/day in aggregate, explicitly not a sampling cadence.
- Kept Apio et al. (2023) separate from Soares 2025 and Petrobras because public evidence does not establish common refinery, equipment tags or row overlap.
- Added the overlooked Tavares et al. (2011) hydraulic branch case to Petrobras evidence: seven exchangers, eight pipe segments, two branch-end pressure indicators, 2007-02 to 2008-03, model-fitted effective fouling thickness 0.12–0.54 mm.
- Recalculated cylindrical fouling resistance endpoints from published rounded inputs (Di 14.85 mm; assumed kf 0.5 W/m K): 0.0002419605 and 0.0011212872 m² K/W. Residuals against approximate printed endpoints are -2.44% and +0.29%; this is not pointwise validation.
- Added Costa et al. (2011) three-refinery aggregate impact evidence: throughput 190k/105k/308k bpd; time horizons 2076/1250/1574 days; average absorbed-energy penalties 10.5/16.2/6.9%. Graph-derived costs/emissions remain approximate.
- Extended Petrobras source-evidence ledger from 52 to 70 rows, updated validator/README/QA, and updated the master dataset register and CURRENT-STATUS.
- Raw historian exports and confidential Soares CSV remain unavailable; no data request was sent; no raw records were fabricated; no independent cross-refinery validation is claimed.
- CI was not claimed successful; inspect the actual Actions run/logs before any PASS statement.


### GitHub Actions runner verification for this audit

- Checked the actual push-triggered runs for Petrobras source evidence (run 50131641937), Brazil CDU evidence (run 50131688161) and master dataset register (run 50131705168).
- All three runs concluded `failure`, but each job had `runner_id=0` and an empty `steps=[]` list. No Python validation step started; these are runner-assignment/infrastructure failures, not demonstrated validator assertion failures.
- Job logs were not retrievable from the GitHub log endpoint. No CI PASS is claimed. The validator source was committed and re-read, but its execution remains pending a functioning Actions runner.


## ممیزی سراسری پوشه‌های datasets و اسناد QA — 2026-12-17

- درخت کامل GitHub در branch main به‌صورت recursive خوانده شد؛ 47 پوشه سطح اول و در پایان 1,106 فایل زیر datasets/ ثبت شد.
- ماتریس پوشش بازسازی و به‌روز شد: datasets/FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv و گزارش datasets/FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.md.
- 47 سند QA موجود پیش از این دور بازخوانی شد؛ دامنه، disposition، منشأ، محدودیت‌ها و مرز ادعاهای validation مرور شد.
- 15 سند QA استاندارد/alias اضافه شد: normalized، Kaduna، Zawia 2026، Zawiya 2022 و 2026، Rijeka summary، REF-X 2020/2022، raw-public-binaries، open-industrial-historian، recovered-public، quality-and-normalization و سه alias/index برای EU28، Swedish 212-stream و refinery fouling time series.
- README سطح اول برای 5 پوشه container/staging که فاقد README بودند افزوده شد؛ در پایان هر 47 پوشه سطح اول README دارد.
- شمارش نهایی QA: 62 سند در 46 پوشه؛ industrial-case-studies تنها container بدون QA مستقل است و دو پرونده فرزند آن مستند شده‌اند.
- یافته‌های کلیدی و محدودیت‌ها در گزارش کامل ثبت شدند؛ 223 ردیف normalized با 207 pass/10 review/2 fail/4 not-testable، اختلاف C10 در Case 23، اختلاف C1/C2 در Zawiya 2022، نبود raw Rijeka/REF-X و مرز archive binary بدون re-hash تازه.
- هیچ raw historian، پاسخ نویسنده، مجوز جدید یا اعتبارسنجی مستقل بین پالایشگاه‌ها در این مرحله دریافت نشد.


### بررسی CI پس از ممیزی سراسری — 2026-12-17

- برای commit ممیزی نهایی، run مربوط به master register با شناسه `50134520351` ایجاد شد و با conclusion=failure خاتمه یافت.
- تنها job با `steps=[]` و `steps=null` برگشت؛ validator اجرا نشد. این رخداد شکست assertion رجیستر نیست و PASS هم محسوب نمی‌شود.
- وضعیت CI در این دور: EXECUTION UNVERIFIED / RUNNER OR WORKFLOW INFRASTRUCTURE ISSUE.
