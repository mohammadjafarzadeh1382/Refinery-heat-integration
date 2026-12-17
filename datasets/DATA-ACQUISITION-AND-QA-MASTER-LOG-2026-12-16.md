# Master data acquisition, provenance and QA log

**Repository:** Japharzadeh/Refinery-heat-integration  
**Last consolidated:** 16 December 2026  
**Purpose:** Single navigation point for acquired refinery/industrial evidence, source transcriptions, normalized data, energy-balance QA, acquisition attempts and outstanding data-access requirements.

## 1. Repository data-integrity policy

1. Preserve original source files and source-table values; never silently overwrite a published value to force a balance.
2. Distinguish raw historian observations, published table transcriptions, aggregate evidence, derived values, academic benchmarks, laboratory data and synthetic data.
3. Keep the source unit, normalized unit, formula, source page/table, licence and limitations traceable.
4. Do not count source versions of the same plant/unit as independent refineries without a verified crosswalk.
5. Do not call a CP·DeltaT calculation independent validation when Q or CP was derived from the other values.
6. Do not invent missing temperatures, flow rates, duties, compositions, timestamps or thermophysical properties.

## 2. Master inventory and navigation

The full folder-level inventory is maintained in [datasets/README.md](README.md). Key records:

- [Canonical normalized stream table](normalized/core-streams-canonical-v1.csv)
- [Row-level energy-balance audit](normalized/stream-energy-balance-audit-detail.csv)
- [Per-dataset audit summary](normalized/stream-energy-balance-audit-summary-v2.csv)
- [Thermophysical-property coverage matrix](normalized/THERMOPHYSICAL-PROPERTY-COVERAGE-MATRIX.csv)
- [Raw refinery-data priority register](RAW-REFINERY-DATA-PRIORITY-REGISTER.csv)
- [Raw refinery-data acquisition report](RAW-REFINERY-DATA-ACQUISITION-REPORT-2026-12-15.md)
- [Source binary register](../literature/PRIMARY-SOURCE-BINARY-REGISTER.md)
- [Data acquisition requests](../requests/README.md)

## 3. Industrial and refinery source cases represented

| Source / case | Archived evidence | Important distinction |
|---|---|---|
| Bandar Imam / PINCHCO Case 23 | 16 stream rows, utility context and row audit | C10 has 13.0444% source discrepancy; C4/C8 also flagged |
| Crude fractionation / PINCHCO Case 24 | 13 stream rows | Published benchmark/case table; not a historian export |
| Zawia reformer 2026 | 7 streams | Published Q/CP/endpoints internally consistent at printed precision |
| Kuwait CDU 2021 | 8 hot process segments, sequential crude-feed stages and 19 exchanger records | CP derived from source enthalpy and temperature |
| Canadian FCC 2012 | 15 exchanger service rows | Equipment/service evidence, not a complete stream table |
| Azzawiya CDU 2026 | 6 exchanger matches and exergy scenarios | Several match-level quantities are derived |
| Swedish refinery 2020 | 16 units, 7 areas and published 212-stream aggregate scope | Full row-level table not archived; possible Preem lineage |
| Preem LYR 2013 / HCU 2015 | Whole-site aggregate context and partial 19-stream HCU appendix | Full refinery workbook/PFD/tag crosswalk remains access-gated |
| Nynas 2011 | 22 published distillation stream segments | Transcription includes model/condensation and assumed-data caveats |
| Zawiya CDU 2022 and 2026 publications | Two versions of 9-stream Unit 10 table | Same CDU, not independent refinery cases; 2022 C-1/C-2 discrepancies remain |
| Shiraz refinery 2016 | 7 preheat streams and 6 exchanger records | Q calculated by authors from operating data; non-independent duty |
| Kaduna VDU 2021 | 8 PFD-derived streams | Q defined by CP·DeltaT; no historian time series; QA mapping corrected 16 Dec 2026 |
| Suez ADU 2023 | Aggregate utilities, savings, costs and payback | Detailed stream supplement S1 remains confidential/unavailable |
| Aramco/Luberef Yanbu VDU 2022 | Published aggregate targets and retrofit context | Stream table image not reliably transcribed |
| Rijeka CDU fouling 2025 | Six-channel descriptive statistics, geometry and metadata | 61,170 chronological observations per channel are available on request, not archived |
| REF-X dynamic fouling | Published 1,240-day / 22-channel scope and source metadata | Raw historian series not archived |
| 2020 fouling/cleaning case | Nine exchanger sections and published fouling/cleaning/economic parameters | Dynamic raw time series not public in the source article |
| 6H1C crude preheat literature case | Six hot + one cold case and process/utility boundary data | HEN recovery and full crude-feed duty are separate boundaries |

## 4. Public binaries and acquired files

- The datasets/raw-public-binaries archive contains 22 source binaries (EPA files, refinery papers/reports and ancillary laboratory data).
- datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx is an additional original Mendeley XLSX (83,341 bytes, CC BY 4.0, SHA-256 verified). Its refinery entries are reboiler/condenser aggregates, not full stream-level HEN data.
- EPA Component 1 non-CBI database, Component 2 ZIP/HEM/map packages and selected Component 1–4 PDF memoranda are archived. These do not amount to a complete hot/cold stream inventory.
- TUM continuous-distillation mini-plant data are experimental laboratory data, not refinery operating data.
- The 2020/2025 refinery fouling papers and Preem/Swedish reports are archived as publications; corresponding access-gated raw workbooks/time series are not.

## 5. Normalized data and benchmark archives

- normalized/core-streams-canonical-v1.csv: 223 normalized stream/segment rows from 20 selected source files.
- normalized/stream-energy-balance-audit-detail.csv: 180 row-level checks, including one additional benchmark variant beyond the canonical table.
- normalized/stream-energy-balance-audit-summary-v2.csv: 19 dataset-level summary rows.
- PINCHCO additional cases: 173 stream rows before deduplication, plus Cases 23/24 stored separately.
- PINCHCO small-network benchmarks: 40 stream rows across ten 2H/2C systems.
- PINCHCO literature problems: 46 stream rows across seven problems.
- OpenHENS: 213 stream records across 18 CSVs and one XLSX practice file; mixed sectors, not refinery-only.
- Minimum-match archive: 51 MUC inputs, 54 derived MNM instances and 18 GAMS models.
- Long-format normalized observations: 16,705,727 rows across 17 compressed CSV files. These are reshaped source-cell observations, not 16.7 million independent sensor/time-series measurements.

Do not sum these different counts or describe them as the number of independent refinery plants.

## 6. Energy-balance audit status (16 December 2026)

The consolidated audit is [ENERGY-BALANCE-CONTROL-AND-DATA-AUDIT-2026-12-16.md](normalized/ENERGY-BALANCE-CONTROL-AND-DATA-AUDIT-2026-12-16.md).

Current row-level audit: 180 rows; 137 direct arithmetic checks, 42 derived/non-independent rows and 1 row with missing/other prerequisites. Status breakdown: 134 pass at the current rounding screen, 2 review-small-mismatch, 1 major mismatch, 18 not independently checkable, 7 derived duty, 17 derived Q and 1 missing source CP. These are table-consistency checks, not independent validation against plant historian data.

### Main flagged source discrepancies

- PINCHCO Case 23: C4 = 0.11736%; C8 = 0.38001%; C10 = 13.04442%. C10 is quarantined from validated results pending source clarification.
- Zawiya CDU 2022: C-1 = approximately 11.63%; C-2 = approximately 4.42%. These Q values are formula-dependent and inconsistent with the source CP/endpoints and later publications.
- Kaduna VDU 2021: an earlier QA file had a column-mapping error that used shifted temperatures for DeltaTmin targeting in the energy-balance calculation. On 16 December, the row-level audit and source-specific QA CSV were corrected using original CP and unshifted supply/target temperatures. The corrected maximum arithmetic difference is approximately 0.3341%. All eight Q values remain derived/non-independent.

### Independent-validation boundary

Even rows classified as direct arithmetic checks are not independent instrument validation. A valid independent plant validation campaign still needs source historian tags, timestamps, calibration/uncertainty metadata, stream/property definitions, system boundary and independently measured or calculated duty reconciliation.

## 7. Acquisition blockers and access requests

The following high-value primary datasets remain incomplete or access-gated:

1. Preem LYR full Pinch Analysis at LYR-Data workbook, PFDs and tag crosswalk (CIT/Preem permission).
2. Swedish refinery 212 detailed stream rows and unit map (author/refinery-owner route; possible shared Preem lineage must be crosswalked).
3. Rijeka CDU 61,170-row chronological historian series for six channels (corresponding-author request).
4. REF-X 1,240-day series across five flow and seventeen temperature channels (author/plant-owner request).
5. Suez ADU supplementary stream table S1 (confidential; owner permission).
6. EPA Component 3/4 original Excel attachments and full component-level schema verification (public docket route; previously attempted endpoints had HTTP 403; one OMB attachment lead remains unverified).
7. Complete thermophysical properties and stream metadata: pressure, composition, phase, Cp(T), enthalpy, density, viscosity, thermal conductivity and sensor uncertainty.

Draft requests are stored in requests/. No external emails are claimed as sent and no third-party permissions are claimed as granted.

## 8. Chronological event log

| Date | Event | Recorded outcome |
|---|---|---|
| 15 Dec 2026 | Consolidated public-source and raw-data acquisition review | EPA source inventory, Swedish/Preem/Rijeka/REF-X/Suez access blockers and public-source distinctions documented |
| 15 Dec 2026 | EU28 public workbook recovery | Original 83,341-byte XLSX archived and SHA-256 verified; aggregate-only refinery scope |
| 15 Dec 2026 | Additional refinery table transcriptions | Nynas, Zawiya CDU versions, Shiraz and Kaduna stream tables registered with source-specific caveats |
| 15 Dec 2026 | Normalized data and QA summaries | Canonical 223-row table, 180-row audit detail and 19-row dataset summary maintained |
| 16 Dec 2026 | Review of energy-balance audit | Kaduna shifted-temperature column-mapping defect identified and corrected in two QA CSVs |
| 16 Dec 2026 | Consolidated audit documentation | Equations, thresholds, status counts, source discrepancies, provenance rules and CI limitations recorded |

## 9. Execution and reproducibility

From the repository root, run:

    python datasets/normalized/validate_normalized_streams.py

The validator screens the canonical dataset conservatively and writes datasets/normalized/validation-generated.csv. It does not repair source data or infer missing measurements. The 16 December update manually recalculated and verified the eight Kaduna rows from original source fields. No new GitHub Actions success is claimed for the documentation commits; the pre-existing CI runs were against earlier commits.

## 10. Current scientific readiness

The archive is suitable for paper development, literature-data synthesis, algorithm prototyping and benchmark comparisons, provided evidence classes remain separated. It is not yet a complete raw refinery historian dataset and does not support a claim of final independent industrial validation. The paper must disclose these limitations and avoid presenting derived or benchmark values as measured refinery observations.


### 16 Dec 2026 — complete arithmetic rerun and source provenance correction

- Recalculated all 180 archived row-level audit records using the recorded source-table inputs.
- Direct source CP/Q checks now total 128; derived/non-independent rows total 51; one row still lacks source CP/other prerequisites.
- Corrected nine PINCHCO Case 15 rows: publisher Table 15.1 has Q and endpoint temperatures but no independent mCp. The repository mCp values were Q/|ΔT| derivatives, so they are no longer counted as direct validation.
- Source PDFs directly inspected in this pass: PINCHCO Cases 8, 9, 10, 15, 20, 23, 24 and 25; Zawiya CDU 2022; Kaduna VDU 2021.
- Fresh PDF/page-level re-transcription of all remaining source groups is still outstanding. The rerun is complete as an arithmetic recalculation of the 180 archived rows, not as full primary-source re-extraction or independent historian validation.
- Reproducible script: [normalized/rerun_energy_balance_audit.py](normalized/rerun_energy_balance_audit.py); detailed report: [normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md](normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md).


### 16 Dec 2026 — full 180-row arithmetic rerun and cross-source provenance

- Recalculated all 180 archived row-level audit records using the recorded source-table inputs.
- Direct source CP/Q checks total 137; derived/non-independent rows total 42; one row still lacks source CP/other prerequisites.
- Verified cross-source CP provenance for PINCHCO Case 15 via Case 4 Table 4.1 and for Case 22 via Case 20 Table 20.1 Problem 1. The source CSV headers, canonical table and audit detail now identify those sources explicitly.
- Publisher PDFs directly inspected in this pass: PINCHCO Cases 4, 8, 9, 10, 15, 18, 20, 22, 23, 24 and 25; Zawiya CDU 2022 and 2026; Kaduna VDU 2021.
- Fresh PDF/page-level re-transcription of every remaining source group is still outstanding. The rerun is complete as an arithmetic recalculation of the 180 archived rows, not as full primary-source re-extraction or independent historian validation.
- Reproducible script: [normalized/rerun_energy_balance_audit.py](normalized/rerun_energy_balance_audit.py); detailed report: [normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md](normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md).

- Machine-readable rerun output: [180-row recalculated CSV](normalized/stream-energy-balance-audit-rerun-2026-12-16.csv) and [19-dataset summary](normalized/stream-energy-balance-audit-rerun-summary-2026-12-16.csv).


## 2026-12-16 — Aramco/Luberef Yanbu VDU B-1001 (2022) dataset review

- Alphabetical review order after 10SP1: `Aramco-Yanbu-VDU-B1001-2022`.
- Source lineage checked across Farooq and Almutairi, OGJ Part 1 (2022-01-03) and Part 2 (2022-02-07); both articles describe one Yanbu VDU study.
- Transcribed and classified 23 aggregate/target/economic metrics, 6 unit-context records and 43 narrative temperature observations.
- QA identities: 35.8 + 21.5 = 57.3 Gcal/h; shares 62.478%/37.522%; existing-to-retrofit hot and cold utility target deltas both 2.03 Gcal/h; MP+LP steam heat 2.5+2.1=4.6 Gcal/h; 21 paired temperature endpoint groups have consistent hot/cold directions.
- Dedicated validator: `datasets/Aramco-Yanbu-VDU-B1001-2022/validate_aramco_yanbu.py`.
- CI: run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49673709574 (success); artifact ID 16941403500.
- Critical missing source: Part 2 Table 1 hot/cold stream table is embedded as an image whose accessible rendition is not readable with confidence. Raw historian, complete stream flow/duty/Cp data and the simulation model are not in the repository.
- Data request `requests/08_ARAMCO_YANBU_B1001_STREAM_DATA_REQUEST.md` is DRAFT / NOT SENT.
- Disposition: CLOSED FOR AGGREGATE CASE-STUDY USE; NOT a stream-level HEN benchmark or raw historian validation dataset. Never infer stream-level duties or Cp from aggregate targets/temperature-only observations.


## 2026-12-16 — Azzawiya CDU preheat-train exergy case (2026)

- Alphabetical dataset review order after Aramco Yanbu: `Azzawiya-refinery-CDU-exergy-2026`.
- Primary source: Mahadzir and Maghtuf (2026), PAJE 10(2), Article 2, DOI 10.61762/pajevol10iss2art002; publisher policy confirms CC BY 4.0.
- Six hot-service/crude exchanger matches reviewed; case-basis separated from scenario outcomes to prevent treating Base/S1 crude temperature 223°C as an observed S2 temperature.
- Q_i recalculated as crude mCp × crude-side ΔT; six derived duties total 44.82192 MW vs source 44.823 MW (difference 0.00108 MW / 0.00241%). E-3 and E-4 source duties are preserved separately and match at 0.001 MW precision; remaining match Q fields stay derived.
- Hot-side CP recalculated as Q / hot-side temperature drop; these CP values remain labelled derived.
- Physical exergy recalculated for six exchangers with constant-mCp formula and T0=298.15 K; total calculated 5.152968 MW vs Table 4 5.154 MW. E-2 remains a review residual of -0.001697 MW (-0.342%).
- Table 4 exchanger values sum exactly to HEN totals in all three scenarios. Table 5 system total does not equal HEN + heater components for Base (+0.026 MW) and S1 (+0.033 MW); S2 sums exactly. No source values were altered.
- Scenario analysis: S1 reduces HEN destruction by 0.167 MW but leaves heater duty at 23.10 MW; S2 raises HEN destruction by 0.047 MW but reduces heater duty by 1.01 MW and raises overall system efficiency by 0.84 percentage points. Source-reported system-total residuals are still disclosed.
- Anti-duplication check: possible broader-site overlap with the Zawiya 2022 CDU source is unconfirmed; Zawia 2026 folder is a separate catalytic reforming unit. No data folders were merged.
- CI: run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49675070984 SUCCESS; commit 8058559b9531888c9922c693bdcf06d66879980b; artifact 16941659146.
- Request 09 for full-precision inputs and Table 5 clarification is DRAFT / NOT SENT.
- Disposition: ACCEPTED FOR INDUSTRIAL CDU HEN/EXERGY CASE-STUDY COMPARISON WITH DISCLOSED SOURCE RESIDUALS; NOT raw Historian or fouling validation data.


## 2026-12-16 — Canadian FCC refinery heat-recovery and Pinch case

- Primary source: Natural Resources Canada / CanmetENERGY, *Energy Recovery at a Fluid Catalytic Cracking (FCC) Unit* (2012), official Government of Canada PDF. The source case is simplified data based on an existing FCC unit, with 35,000 BPD capacity; refinery/operator is not named.
- Source page images checked for Table 1 (printed p.11), Table 2 utility data, Table 3 DeltaTmin (printed p.14), Table 4 utility targets (printed p.17), Table 5 cross-pinch contributions (printed p.19), and retrofit results (printed pp.20-24).
- Archived 15 Table 1 rows, five Table 2 utility segments, four Table 3 assumptions, six Table 4 target records including hot/cold totals, 15 Table 5 cross-pinch contributions and three retrofit results.
- Preserved E1A/E1B split-feed representation from the source mixing correction. No mCp or mass-flow/Cp values were invented.
- Utility sums recomputed from Table 1: fired heater20.34 vs20.3; steam18.43 vs18.4; air19.99 vs20.0; cooling water27.52 vs27.5; total cold utility65.94 vs65.9 MW.
- Table 5 rounded row sums: process pinch9.20 vs9.2; steam pinch9.22 vs9.2; air pinch21.36 vs21.3 MW. Table4 cooling-water scope is 21.3MW while displayed endpoints yield21.2MW. All remain explicit REVIEW items.
- Annual fuel-saving reproduction using 9.2MW, 8,400h/y, 85% efficiency and 5 CAD/GJ gives CAD1,636,517.65/y vs source CAD1,641,000/y. Table2 marginal-cost rate gives CAD1,637,600/y; both deviations are below0.3% and treated as rounding/source review.
- Selected retrofit Project1 and Project2 totals:5.64+0.91=6.55MW; annual savings CAD934,000+143,000=CAD1,077,000/y. The implementation target remains below the theoretical 9.2MW utility target.
- Source conflicts E11, E6 and Project2 E1/E2 are retained verbatim in a dedicated machine-readable register.
- Rights review: Crown copyright, no CC BY/OGL assumed; the CSVs are restructured extractions and adaptation terms are not assumed automatically covered. REQ-11 is DRAFT / NOT SENT.
- Missing: raw Historian/time-series, stream flow, Cp/mCp, U, area, pressure, composition, fouling/cleaning and ΔP. This is not a raw measured dataset or independent full Pinch validation.
- Dedicated validator: datasets/Canadian-FCC-refinery-2012/validate_canadian_fcc.py. Path-triggered workflow: .github/workflows/validate-canadian-fcc.yml. CI run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49678331183 SUCCESS; tested commit 1524373066f5e9de0e7d451c43875927dc08292f; artifact 16944232382.
- Disposition: CLOSED FOR PUBLISHED FCC CASE-STUDY AND CROSS-PINCH REFERENCE; NOT RAW HISTORIAN; NOT FULL INDEPENDENT PINCH REPRODUCTION.


## 2026-12-16 — TUM continuous distillation mini-plant metadata audit

- Zenodo v1, DOI 10.5281/zenodo.17628963, published 2025-11-17; CC BY 4.0. The associated Scientific Data paper is DOI 10.1038/s41597-026-08308-7 and was published 2026-10-01.
- Zenodo metadata states 28 experiments / 630 hours; the 2026 article's indexed Background & Summary says approx. 580 hours. Earlier preprint table sums 630 hours. This is retained as a version/source discrepancy.
- Zenodo file listing: ContinuousDistillationData.zip, 3.6MB, MD5 9d57e894374486e130ff9885cd741f7e. Separate indexed snapshots show record-level data volume of 2.5GB and 263.7MB; relation to the 3.6MB file listing remains unresolved pending exact ZIP inspection.
- Three laboratory scenarios: single-component water distillation; heteroazeotropic n-butanol/water separation with two columns and decanter; reactive OME distillation. Article describes up to 38 sensors and 11 actuators.
- One row represents a 30-second time step; timestamp is clock time without calendar date. Startup/shutdown removed. Scenario B clocks aligned by authors onto common 30-second grid; some early 20-second readings were averaged into bins.
- Flow provenance: F-series designated Coriolis readings; M103/M203 bottoms values calculated from buffer-vessel mass balances; A-series masses and load-cell signal variability must be tracked. PDIC101/201 are differential-pressure level proxies; control setpoints and actuator states are not measurements of process response.
- Common anomaly labels are binary; advanced labels are 0-3 phases (normal, cause initiated, visible effect, recovery). Naturally occurring anomalies have binary labels.
- Source reports sample material-balance losses of 7.9% for water and 6.4% for n-butanol/water runs. These are source-reported sample results, not blanket correction factors.
- Article explicitly excludes long-term fouling, coking, corrosion, packing degradation, foaming, leaks and maldistribution; anomalies evolve over minutes to hours. This is not a refinery/HEN/fouling dataset.
- Official binary download failed in the current environment due DNS resolution failure to zenodo.org; no ZIP bytes were received or committed. No MD5, SHA256, ZIP CRC, extraction, file inventory, row counts, timestamp QA or label QA completed.
- Metadata-only manifests, variable provenance, anomaly schema, source review, scope exclusion, licence review, validation blocker and validator/workflow have been committed. Gate remains open until archive acquisition and data-level checks.


### CI metadata-only — TUM continuous distillation mini-plant
- Run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49680010797: SUCCESS.
- Tested commit: 83862c027e7da722017f6eade10f53fd0009c38c.
- Artifact: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49680010797/artifacts/16945411359.
- Log output: metadata/provenance/anomaly labels/discrepancies PASS; original Zenodo ZIP absent; MD5/ZIP CRC/extraction/row-level QA BLOCKED.
- Repository status remains METADATA_REVIEWED; BINARY_NOT_ACQUIRED; ROW_LEVEL_QA_BLOCKED.


## 2026-12-16 — Crude preheat train 6H1C literature-case source and HRAT audit

- Primary source: Osman and Mirghani (2022), *Processes* 10(12), Article 2541, DOI 10.3390/pr10122541, published 29 November 2022, CC BY 4.0.
- Source inheritance: article methodology says this is a common existing refinery preheat-train example adopted from reference [20] and the same data were already studied by Ibrahim [21] in 2013. Ref [20] = Panjeshahi and Tahouni (2008), DOI 10.1016/j.energy.2007.09.013. The 2008 paper's 7-stream flow/property basis independently reproduces all 2022 CP values. The 2008 paper also cites deeper 1992 thesis and 1990 article; those binaries/licences were not obtained.
- Base case: six hot streams, one cold crude, six process exchangers E1-E6, one heater H, five coolers C1-C5, HRAT 35°C. Process duties111,980kW; heater80,418kW; coolers53,536kW; utilities133,954kW; exchanger area6,960m2.
- Stream rows now distinguish the hot-stream outlet from the process exchanger and the separate cooler outlet; crude heating segment endpoints are calculated by cumulative Q/CP and marked derived.
- CP×DeltaT recalculation: process sum111,980.778kW vs source111,980kW; crude total CP load192,400kW vs source process+heater192,398kW; residual−2kW.
- Cross-publication H/area/CP mapping stored; HGO and ATB h differences small; BPA h difference +59.6W/m2K kept as REVIEW.
- Utility paths A-K and all five combined path options recorded; Option5 is A,F,B,C,D,E.
- Appendices transcribed: 80 process rows Tables A1-A5 and 80 utility rows Tables A6-A10. Row-sum QA records A4 +4kW at HRAT10/12/14; A5 Option5 HRAT12 −100kW; A6 Option1 HRAT2 −2kW; 8 negative cooler duties for options2/4 below HRAT10°C are source-flagged infeasible.
- Economic summary separates explicit values from chart-read approximations; utility price label $/kW vs annual cost model remains ambiguous.
- Rights: 2022 CC BY4.0; 2008 author-copy has separate restrictive reuse terms; Ibrahim2013 thesis and deeper sources not obtained/licence not reviewed. No source PDF, thesis or raw Historian archive mirrored.
- Dedicated validator: datasets/Crude-preheat-train-6H1C-literature-case/validate_crude_preheat.py. Workflow: .github/workflows/validate-crude-preheat-6h1c.yml.
- Final CI run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49879451515 SUCCESS; tested commit 38e6a8a8d8d1ca73f9e45cad3622ec64328291bd; artifact 17037643252.
- Disposition: CLOSED FOR LITERATURE REPRODUCTION / HRAT REGRESSION ONLY; NOT INDEPENDENT REFINERY; NOT RAW HISTORIAN.


## 2026-12-17 — EPA 2011 Petroleum Refinery ICR binary and transcription QA

- Dataset scope: EPA 2011 Petroleum Refinery Information Collection Request; public/non-CBI releases only. No CBI data included or inferred.
- Direct repository audit confirmed 15 original EPA binaries under datasets/raw-public-binaries/EPA/: one Component 1 non-CBI ACCDB, three Component 2 ZIP packages and eleven docket memorandum PDFs (IDs 0074, 0076 and 0078–0086).
- Added byte-count/SHA-256 checks against the acquisition manifest, PDF/ZIP/ACCDB integrity checks, docket crosswalk validation and Component 3 CSV structural/arithmetic checks.
- Added datasets/EPA-2011-Refinery-ICR/QA-REPORT.md, validate_epa_icr_archive.py and .github/workflows/validate-epa-icr.yml.
- Final dedicated CI run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49936180557 SUCCESS; tested commit 4f409ab7f882298c3e0b361244c9bb10e914dd68.
- Component 3 workbook and Component 4 companion spreadsheets remain unmirrored; two oversized Component 2 ACCDB files remain unmirrored; facility submissions require public/non-CBI screening.
- Disposition: ACCEPTED AS PUBLIC MULTI-REFINERY CONTEXT / FEED-CHEMISTRY EVIDENCE; NOT COMPLETE STREAM-LEVEL HEN; NOT RAW HISTORIAN.

## 2026-12-17 — EU28 industrial process and waste heat workbook extraction

- Source: Marina, Spoelstra, Zondag and Wemmers (2020), Mendeley Data v1, DOI 10.17632/gyxjmvzbx8.1, CC BY 4.0.
- Original XLSX preserved unchanged: 83,341 bytes; SHA-256 c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e.
- Workbook structure: Dataset sheet 312×29 (1,828 non-empty cells, 10 formulas); References sheet 282×10 (49 non-empty cells).
- Reproducible outputs: two raw-grid worksheet exports, 213 structured source-table records, 62 product/process groups, workbook inventory, formula cache reconciliation, and independent validation summary.
- Sector source rows/groups: Paper 40/15; Chemical 90/27; Refinery 34/9; Food and Beverage 49/11.
- Independently summed all-temperature process/waste heat (PJ/a): Paper 356.470344/230.853240; Chemical 386.359128/400.495464; Refinery 668.426400/639.036072; Food and Beverage 208.934099/100.844780; total 1,620.189971/1,371.229556.
- Independently summed 15–200°C process/waste heat (PJ/a): Paper 356.470344/230.853240; Chemical 354.612744/337.145112; Refinery 219.069864/464.890905; Food and Beverage 193.099073/97.195426; total 1,123.252025/1,130.084683. All five cached workbook formula summaries reconcile within tolerance and match the rounded public preview.
- The refinery subset is anonymized distillation reboiler/condenser aggregate evidence, not 34 complete independent plant streams, a full HEN stream table, exchanger-level data or raw historian/fouling data. Temperature ranges and dash/missing markers remain source text.
- Outputs and detailed QA: datasets/EU28-industrial-waste-heat-2020/QA-REPORT.md and processed/.
- Dedicated workflow: .github/workflows/inspect-eu28-workbook.yml. Final run and commit to be recorded after the latest run completes.


### Final EU28 CI verification

- Dedicated workflow run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49937681171 — SUCCESS.
- Tested workflow commit: 59611dced12902ccf53e9dfce52864b7c93d114a.
- Generated outputs commit: 2e2330f5ad4a53ddda95a8cf2d486d314f2d6bf9.
- The workflow verified original XLSX size/hash/package integrity, both worksheet exports, 213 unique records, 62 groups, independent all-temperature and 15–200°C sums, all five formula-cache comparisons, and preview rounding. The validator result is PASS.
\n\n- Dedicated workflow run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49937681171 — SUCCESS.\n- Tested workflow commit: 59611dced12902ccf53e9dfce52864b7c93d114a.\n- Generated outputs commit: 2e2330f5ad4a53ddda95a8cf2d486d314f2d6bf9.\n- The workflow verified original XLSX size/hash/package integrity, both worksheet exports, 213 unique records, 62 groups, independent all-temperature and 15–200°C sums, all five formula-cache comparisons, and preview rounding. The validator result is PASS.\n

## 2026-12-17 — IndustryHeat-EU v1.2.0 acquisition, analysis and QA

- Acquired original Zenodo v1.2.0 archive from record 22728673 (version DOI 10.5281/zenodo.22728673; concept DOI 10.5281/zenodo.17414345; CC BY 4.0).
- Original ZIP: 79,524 bytes; MD5 cfbd67e25fb59fd0923f93e5f76b6c13; SHA-256 e7766bbedf7cd8c43141a2652bb02f6f8f96b454122dfee581d675a4ec907c30. ZIP CRC validation passed; all 62 members extracted unchanged.
- Inventory: 56 CSV tables (final energy/useful energy for EU27 aggregate plus 27 Member States), each 7 category rows x 13 columns; 12 subsectors; 313 process-category mappings.
- EU27 totals: final energy 2,222.588337 TWh; useful energy 1,266.026254 TWh. Chemicals final energy 513.096678 TWh; useful energy 299.707184 TWh.
- Citation audit found original embedded JSON and BibTeX point to 10.5281/zenodo.17414346 (v1.0.0). The v1.2.0 version DOI is 10.5281/zenodo.22728673; concept DOI is 10.5281/zenodo.17414345. Original source metadata remains unchanged; corrected citation is supplied.
- Scientific boundary: EU27 sector-level context only. No separate petroleum-refining subsector; 100–400°C cannot be split at 200°C; no plant-level streams, HEN, exchanger or fouling/historian data.
- Detailed report: datasets/IndustryHeat-EU-2026/QA-REPORT.md. Dedicated CI run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49938852294 SUCCESS; tested commit 5a161b9bc0e42efe9453d2d37976281b293d21d6; generated archive/analysis outputs commit f7c5db581158ab0665408fe858207f120a729f3c.


## 2026-12-17 — EPA Component 1 read-only schema inventory and suitability review

- Original public Component 1 ACCDB was checked against its acquisition manifest: 59,506,688 bytes; SHA-256 `3a0a542b630cab09691b6514e696439e38d476410848d552bbd0cb2542faa171`.
- Jackcess 5.0.4 / Java 17 inventory opened the database read-only and identified 209 user tables, 1,010 field definitions, eight Access types and zero inventory errors.
- Useful context fields include process-unit throughput and steam demand; fired-heater heat input, operating hours and air preheat; boiler heat input / steam generation / pressure; cooling-water flow and make-up; and facility fuel-consumption categories.
- No database row values were exported. Schema review did not identify dedicated stream-level hot/cold HEN, exchanger-network or historian time-series tables.
- Added reproducible Java inspector, Python metadata validator, generated table/field inventories, schema summary and scientific-suitability review.
- Schema CI [49959125872](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959125872) and archive CI rerun [49959101862](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959101862) both SUCCESS.
- EPA ICR remains a public facility/unit/energy-context and selected feed-chemistry source, not a stream-level HEN benchmark or raw historian dataset. Component 3 full workbook and Component 4 companion spreadsheets remain unavailable; only nine selected public Component 3 facility records are transcribed.
