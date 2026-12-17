# Data acquisition and completion tracker

**Last reviewed:** 17 December 2026  
**Repository:** https://github.com/Japharzadeh/Refinery-heat-integration

This tracker separates data already present, public source material, and data requiring author/owner permission. A paper reporting a dataset does not mean its row-level file is present here.

## Priority items requested

| Requested item | Verified availability | Repository status | Next action |
|---|---|---|---|
| Preem Lysekil full-refinery workbook (`Pinch Analysis at LYR-Data`) | The 2013 Chalmers/CIT report describes the all-unit stream inventory and states the workbook/background material are administered by CIT. It is not attached to the report. | Not obtained; source/provenance record and request draft exist. A separate 2015 HCU subset transcription is present. | Send request 01 to CIT; ask for anonymized per-unit worksheets and source-quality flags. |
| INA/MOL Rijeka 61,170-point series | The 2025 Sensors paper reports 61,170 five-minute observations and says data are available from corresponding authors on request. | Only published descriptions/statistical summaries are present; raw chronological records are absent. | Send request 02; seek data dictionary and permission for deposit/derived publication. |
| 1,240-day refinery fouling/operation series | The 2020/2022 studies describe 1,240 daily plant measurements; a public row-level historian CSV has not been identified. 2022 publisher CSV controls exist for Table 3 and Table 4, not the full daily series. | Long time series not obtained. Existing model/geometry/parameter data remain separate from plant observations. | Obtain publisher Table 3/4 CSVs unchanged under CC BY-NC-ND 4.0; send request 03 for the 1,240-day series. |
| Swedish refinery 212 streams (122 hot, 90 cold) | The 2020 Energies article reports these counts and collection of temperatures/heat loads, but does not publish a machine-readable 212-row table. It cites the 2013 Preem LYR report as reference 44; a shared underlying CIT/Preem workbook is plausible but must be confirmed by stream-ID and operating-period crosswalk. Treat the Preem workbook as the first single-source request and do not count these publications as separate refinery datasets until compared. | Site-level totals and Table 1 targeting scenarios are present; row-level stream records are absent. Do not count as a separate independent plant dataset until its relation to the Preem LYR workbook is resolved. | Send request 06; request source workbook, unit mapping, source date, measurement/estimate status and reuse terms. |
| Original PDF/Excel source files | Several publisher/agency source pages are public, but binary files are not all mirrored. Some sources have non-commercial/no-derivatives or no explicit repository redistribution permission. | See `literature/PRIMARY-SOURCE-BINARY-REGISTER.md`; metadata and URLs are recorded where binaries are not held. | Retrieve directly from official source pages where permitted; preserve ND files unchanged; do not mirror confidential or unlicensed files. |
| Suez ADU detailed stream table (supplementary Table S1) | The article's data availability statement identifies plant data as confidential; no public Table S1 file has been verified. | Aggregate scenario results and source-conflict notes present; detailed stream table absent. | Send request 05; obtain plant-owner permission or a non-confidential/anonymized extract. |
| Azzawiya ARC CDU 2026 exergy case full-precision source inputs | Published six-match steady-state case, Table 1, Table 4 and Table 5; PAJE CC BY 4.0. The source article provides temperatures and scenario values but no raw historian export or full unrounded calculation workbook. | Six match intervals, derived Q/hot CP, Table 4/5 transcriptions and independent QA are archived; E-2 and Base/S1 Table 5 residuals are disclosed. Clarification request 09 is draft/not sent. | Obtain author clarification for E-2 full precision, Table 5 component sums, S2 heater-inlet state and any authorized non-confidential workbook; retain source values until resolved. |
| Aramco/Luberef Yanbu VDU B-1001 Table 1 and historian | Part 2 OGJ article embeds hot/cold Table 1 as an image; historian-based simulation is described, but raw time-series/stream export is not publicly archived. Part 1 provides narrative HEN temperatures. | 23 aggregate metrics, 6 unit-context rows and 43 narrative temperature observations transcribed; stream Table 1 still unavailable. Request 08 is a draft and has not been sent. | Obtain a readable authorized Table 1/machine-readable extract; request stream IDs, T endpoints, duty, Cp/flow, source flags and reuse terms. Do not infer missing rows from aggregate targets. |
| Complete pressure/composition/thermodynamic properties | Coverage is dataset-specific. Some case sources report CP, stream temperature and/or selected crude properties; many omit pressure, compositions, mass flow, Cp(T), density, viscosity, conductivity, enthalpy or phase. | Not a complete cross-case property dataset. Missing fields are intentionally blank and must not be inferred. | Request a source data dictionary with each dataset; populate only values directly reported or independently measured. |

## Additional source now transcribed: Preem HCU (2015)
Cristina Murcia Mayo's Chalmers Master's thesis reproduces a Preem-provided HCU dataset in Appendix 9.1:
- 19 stream rows from Table 9.1.
- 32 temperature measurements with lower/upper bounds from Table 9.2.
- This is a partial HCU case, not the full Preem site workbook and not a time series.
- The printed FCP unit label conflicts with the thesis notation; source labels are preserved and derived numerical mCp is kept separately.
- Two stream names appear cut off in the available text extraction; no guessed expansion is applied.
- The thesis says some highlighted temperatures are estimates. The text extraction did not preserve highlighting, so row-level estimate flags remain unresolved.

Files: `datasets/Preem-LYR-HCU-2015-transcription/`.

## Public EPA refinery ICR
The official US EPA page lists public non-CBI Components 1–4 and docket materials. Component 1 non-CBI database, three Component 2 ZIPs and eleven docket memo PDFs are already mirrored under `datasets/raw-public-binaries/EPA/`. Component 3 selected/aggregate PDF transcriptions and the original EU28 workbook are also archived separately. The Component 3 companion XLSX and eight Component 4 summary spreadsheets remain uncollected because the regulations.gov attachment endpoints returned HTTP 403. The two large Component 2 ACCDB files (569.78 MB and 220.07 MB) remain uncollected/invalid at the attempted endpoints. The EPA files support refinery/facility context and selected feed-property/regulated-unit analyses; they are not verified as a complete stream-by-stream HEN dataset. Do not merge aggregate or CBI-suppressed fields into plant-specific stream records.

## Contact/request status
Drafts exist for Preem LYR, Rijeka, the 1,240-day fouling series, EPA field crosswalk, Suez and OPSU 2026 source data (request 12). Request 06 covers the Swedish 212-stream source. **No emails have been sent and no third-party data access has been granted.**

## Research integrity rules
- Keep original source values in transcription/raw files; add normalized and derived fields separately.
- Never fabricate missing historian rows from plots, summary statistics, interpolations or model outputs.
- Mark all generated scenarios as synthetic/modelled and keep them outside measured datasets.
- Retain source units even when suspect; add a separate documented conversion/interpretation field.
- Every deposited file needs provenance, data dictionary, source locator, licence and a validation report.


## Normalized HCU integration status
The 19 HCU stream records from the 2015 appendix transcription and 22 Nynas 2011 stream segments have been appended to datasets/normalized/core-streams-canonical-v1.csv. The canonical table now contains 190 stream/segment records from 16 selected source files. HCU heat-capacity flow values are explicitly derived from published Q and endpoint temperatures; Nynas heat-capacity flow is derived from published mass flow and specific heat. Neither is represented as a directly measured CP field.


## Consolidated acquisition review — 15 December 2026
The eight priority workstreams were rechecked. The current master table is datasets/ACQUISITION-STATUS-2026-12-15.md. The source-property completeness matrix is datasets/normalized/THERMOPHYSICAL-PROPERTY-COVERAGE-MATRIX.csv, and original source URLs plus binary-mirror status are in literature/SOURCE-BINARY-DOWNLOAD-INDEX.csv.

A public EPA Component 3 extract has now been added: datasets/EPA-2011-Refinery-ICR/processed/component3-feed-chemistry-selected-9-records.csv. It contains nine source-paired non-CBI facility-average records from the public 2012 EPA memorandum, with the detection-limit flags preserved. It is an intentionally selected partial extract, not the full Component 3 workbook.

The remaining blockers are unchanged in kind: full Preem, Rijeka 61,170-row series, Swedish 212 stream rows, 1,240-day daily historian data and Suez detailed stream table require data-owner/author access or permission. Public EPA original binaries and other source PDFs/CSVs are linked but were not successfully transferred to the repository in this runtime. Email requests remain drafts; no emails were sent.


## Definitive acquisition result — latest verification (15 December 2026)
This section supersedes earlier provisional transfer notes in this file. GitHub Actions run [49498241712](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49498241712) completed successfully and pushed archive refresh commit `950439c`. The current Git tree was queried after the push and confirms **22 original binary files totalling 163,089,034 bytes** under `datasets/raw-public-binaries/`. The latest manifest contains **25 attempts: 22 downloaded and 3 failed**. The failures are the 2022 Taylor & Francis PDF (HTTP 403), the 2020 Imperial REF-X thesis PDF (HTTP 522), and the Mendeley EU28 workbook (HTTP 401; its public API download endpoint requires OAuth authorization). The EU28 workbook is not mirrored. Its public metadata page confirms the workbook is 81.4 kB and CC BY 4.0, but its refinery subset is reboiler/condenser heat aggregates, not full stream records.

The full Preem LYR workbook, Rijeka 61,170-row time series, Swedish 212-stream table, REF-X 1,240-day historian export and confidential Suez Table S1 remain unavailable without author/refinery-owner delivery and reuse approval. EPA Component 3 and Component 4 summary spreadsheets and the 569.78 MB / 220.07 MB Component 2 Access databases also remain unmirrored. Request drafts exist, but **no emails have been sent**. See `datasets/FINAL-ACQUISITION-RESULT-2026-12-15.md` for the detailed verified boundary and next steps.


## Latest verified additions and corrected archive status — 15 December 2026

### New refinery stream table added
The Nynas refinery distillation dataset is now transcribed from Gunnarsson and Magnusson (2011), Table 5, printed page 22:
- 22 published stream rows: 15 Hot and 7 Cold.
- Original table fields preserved: stream label/content, start/target temperatures, mass flow, heat capacity and signed duty.
- A separate derived duty-reconciliation screen is included. It flags a direction-label conflict in stream 9 and duty differences above 5% in rows 10C, 11A, 11B and 11C. The source values have not been edited.
- Files: `datasets/Nynas-refinery-2011/streams/published-stream-table.csv`, `duty-reconciliation.csv`, and the dataset README.
- This is a published-table transcription for the Nynas distillation section, not raw historian data, not a full-site inventory and not a licensed redistribution of the thesis.

### Preem / Swedish 212-stream provenance consolidated
The 2020 Swedish refinery paper cites Andersson et al. (2013), *Pinch Analysis at Preem LYR*, as reference 44. It reports 212 streams and process data collected in 2008. The 2013 Preem report says its detailed workbook is administered by CIT. The overlap is plausible but not yet proven identical. The correct sequence is one request for the CIT/Preem workbook, followed by a stream-ID/unit/date crosswalk against the 2020 paper. These publications must not be double-counted as independent plants before the comparison.

### Corrected binary archive counts
The earlier archive and recovery manifests are separate:
- `datasets/raw-public-binaries/`: 22 original binary files, 163,089,034 bytes, confirmed in the repository tree.
- `datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx`: an additional original XLSX, 83,341 bytes, SHA-256 `c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e`, successfully recovered and stored separately.
- Total confirmed binary objects across those two locations: 23, totalling 163,172,375 bytes. Do not interpret the separate recovery manifest's attempt count as the original archive manifest's count.

### Still genuinely blocked
The complete Preem LYR workbook, full 212-row Swedish source (until crosswalked to Preem), Rijeka 61,170-row time series, REF-X 1,240-day historian series, and Suez detailed confidential stream table have not been received. The EPA Component 3/4 spreadsheets remain linked on the official EPA page but their docket attachment downloads are blocked in the current acquisition route. No external email or data request has been sent; drafts are stored in `requests/`.


## Added public source version: Zawiya atmospheric-distillation Unit 10 (2026)

Nine published Table 1 stream records (six hot, three cold) have been transcribed and added to `datasets/normalized/core-streams-canonical-v1.csv` under `ZAWIYA_CDU_2026_SUPERSTRUCTURE`. The canonical table now contains **199 stream/segment records from 17 selected source files**. All nine source-table CP·ΔT arithmetic checks pass to the displayed precision.

This is not a new independent refinery dataset: the 2026 article explicitly says it analyzes the same Unit 10 CDU studied by Rahouma et al. (2022), and documents a 374.4 kW hot-utility-target difference. Keep the 2026 stream table as a separate version and reconcile the source data before combining them.

It remains a published table transcription, not a historian export. The missing full Preem, Rijeka, REF-X and Suez data remain access-gated; the EPA companion spreadsheets remain uncollected through the currently blocked docket attachment endpoints.


## Added public refinery cases

- **Zawiya Unit 10 CDU (2026):** 9 published streams added. This is a second published data version of the same CDU studied by Rahouma et al. (2022), not an independent refinery. All 9 CP·ΔT arithmetic checks pass at printed precision; C-1/C-2 rounding residuals are 0.006/0.008 kW. Keep the two versions separate pending reconciliation.
- **Shiraz distillation preheat section (2016):** 7 published process streams and 6 existing exchanger records added. The authors calculate Q from operating temperatures/flow data; the canonical data and audit mark all seven Q values as non-independent/derived, not direct duty measurements.

The normalized canonical table now contains **206 stream/segment records from 18 selected source files**. These additions increase the amount of machine-readable published refinery evidence but do not close the access-gated historian-data gaps.


## Added public refinery dataset — Kaduna VDU (2021)

Eight Table 1 streams (four hot, four cold) from Kaduna Refinery and Petrochemical Company's vacuum distillation unit have been transcribed and unit-normalized into `datasets/Kaduna-refinery-VDU-pinch-2021/`. This adds eight records to the canonical table, bringing it to **223 stream/segment records from 20 selected source files**.

The source writes enthalpy change as CP multiplied by the temperature difference, so all eight duties remain formula-derived and are not counted as independent measured-Q checks. Original source units and shifted temperatures are retained.


## Current snapshot — 15 December 2026

- Canonical stream table: **223 stream/segment records from 20 selected source datasets** in `datasets/normalized/core-streams-canonical-v1.csv`. The count includes multiple versions/segments from the same refinery and must not be interpreted as 20 independent refinery sites.
- Most recent normalization/profile workflow: successful run [49615442546](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49615442546).
- Most recent non-destructive screening workflow: successful run [49615442465](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49615442465).
- Newly indexed/normalized stream cases include Nynas (22 published rows), Shiraz (7), Kaduna VDU (8), Zawiya 2022 and 2024/2026 publication versions (9 rows each for the 2022 and 2026 versions; 2024 is retained as provenance comparison), and the existing Azzawiya ARC 2026 six-exchanger match set (12 hot/cold segments). These are published table transcriptions/derived segments, not raw historian files.
- Original binary archive: 22 files / 163,089,034 bytes under `datasets/raw-public-binaries/`, plus the recovered EU28 XLSX (83,341 bytes) under `datasets/recovered-public/`: **23 binaries total**.
- Still missing: full Preem/CIT workbook, chronological Rijeka 61,170-row series, REF-X 1,240-day raw measurements, Suez detailed stream table, EPA Component 3/4 spreadsheets and large Component 2 Access databases. Swedish 212-row data may share lineage with Preem and remain un-crosswalked.
- External requests remain drafts. No emails have been sent and no third-party permissions have been received.


## Added published refinery case — Canadian FCC (2012), 16 December 2026

Natural Resources Canada / CanmetENERGY, *Energy Recovery at a Fluid Catalytic Cracking (FCC) Unit* (2012) has been reviewed and archived as a published industrial case-study, not as raw Historian data. The dataset folder now contains 15 Table 1 equipment-service rows, Table 2 utility segments, Table 3 selected DeltaTmin values, Table 4 utility targets, Table 5 cross-pinch rows, selected retrofit outcomes, source/availability/licence reviews and deterministic QA files.

Key missing items remain missing: mCp, mass flows, Cp, U/area, pressure/composition, fouling and cleaning records, pressure drop, equipment tags and time-series Historian. The publication does not state per-row measured/test/simulation/design provenance. Do not add these service rows blindly to the canonical stream table or infer missing heat-capacity-flow values.

Source-internal label differences and 0.1 MW scope/rounding residuals are archived in the dataset validation folder. Crown copyright is recorded; no CC BY/OGL licence is assumed. The request to clarify rights for adapted CSV transcriptions is REQ-11, draft/not sent. This addition does not close the outstanding Historian acquisition blockers elsewhere in the project.


### Canadian FCC final CI verification — 16 December 2026
The dedicated validation workflow completed successfully: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49678331183. The tested commit is 1524373066f5e9de0e7d451c43875927dc08292f; QA log artifact ID 16944232382 is archived at https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49678331183/artifacts/16944232382. The workflow confirms deterministic source transcription and internal arithmetic checks, not historian validation. The next dataset in alphabetical directory order is continuous-distillation-miniplant-2025.


## Continuous distillation mini-plant — archive and row-level QA (17 December 2026)

- The original Zenodo ZIP is committed once under `datasets/raw-public-binaries/Ancillary-lab-data/TUM-continuous-distillation-2025/ContinuousDistillationData.zip`; 3,563,071 bytes; MD5 and SHA-256 verified; ZIP CRC passed.
- Inventory: 98 members, 45 CSVs, 28 YAMLs (all parse), 69,817 CSV rows; 28 time-series files / 69,528 timestamped records; 37 YAML anomaly events.
- Time coverage: 69,528 rows at 30 seconds = 579.4 hours; summed first-to-last timestamps = 579.156 hours. This agrees with the 2026 paper's approximately 580 hours, while the Zenodo description/2025 preprint say 630 hours. Preserve the discrepancy.
- Time-grid checks: 38,434 precise intervals exactly 30 seconds; 15 near 30 seconds; 3 longer non-nominal intervals; one repeated second-precision timestamp; zero out-of-order transitions. 31,047 intervals remain unresolved because of minute-only timestamp precision.
- Six exact whole-row duplicates and one invalid advanced hard-fault label value 0.5 are preserved; no raw values changed.
- All 37 YAML events map to paired CSV clock-window candidate rows. Calendar alignment: 23 clock-only, 8 single-day candidates, 5 multi-day ambiguities and one with no candidate day. Three complete perturbation windows contain candidate advanced codes 1→2→3. This is a label-window consistency test, not causal/physical validation.
- CI [49959864487](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959864487) SUCCESS. Outputs are under the dataset's `validation/` directory.
- Scientific boundary: measured laboratory mini-plant data only; not refinery HEN, refinery Historian or fouling/degradation evidence. No canonical refinery stream rows were added.
- Remaining: sensor-range/calibration QA, process material-balance closure, source clarification for the 0.5 label and exact duplicate rows, and calendar-day crosswalk for ambiguous/clock-only events.

## Closed literature case — Crude preheat train 6H1C

- Source: Osman and Mirghani (2022), *Processes* 10(12), 2541, DOI 10.3390/pr10122541; article adopts the case from earlier literature and notes Ibrahim (2013) already studied the same data.
- Reference [20] crosswalk: Panjeshahi and Tahouni (2008), DOI 10.1016/j.energy.2007.09.013. All seven CP values reproduce from that source's flow × Cp; a material BPA shell-side h discrepancy (+59.6 W/m²K) remains explicitly REVIEW.
- Archive: base streams/services, crude heating segments, utilities, source lineage, eleven utility paths, five combined options, 80 process HRAT rows, 80 utility HRAT rows and 160 reconciliation records.
- QA: base CP×DeltaT and heat balance re-run; process and utility appendix residuals and infeasible negative duties are retained; chart-derived economics labelled approximate.
- CI run https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49879451515 SUCCESS; tested commit 38e6a8a8d8d1ca73f9e45cad3622ec64328291bd; artifact 17037643252.
- Disposition: literature-case reproduction/HRAT regression only; not a new independent refinery and not raw Historian/fouling data.
- Next directory in alphabetical order: EPA-2011-Refinery-ICR.


## Verified additions and corrections — 17 December 2026

### IndustryHeat-EU v1.2.0
- CI run 49939128053 succeeded. The pinned v1.2.0 archive contains 56 CSV tables, 28 geographic regions and 313 process-to-energy-group mappings.
- Archive integrity and ZIP/MD5/SHA-256 checks passed. A version/DOI metadata discrepancy inside the archive is documented.
- Classification: macro industrial energy-context data only. It is not refinery-specific and contains no stream-level HEN or exchanger measurements. Keep outside the canonical refinery stream table.

### OIL-019 XpertSystems synthetic refinery sample
- Pinned source revision: a57667616d96ded1ea754097b08ae5c0871013b8; CC-BY-NC-4.0.
- Eight CSVs / 210,820 rows / 30 refinery IDs / 360 units / 14,750,463 raw CSV bytes archived under datasets/synthetic-refinery-data/OIL-019-XpertSystems/.
- Independent CI structural checks pass: schemas/row counts, unit foreign keys, 300 control snapshots per unit, 120 HX records per unit, cooling temperature direction, one label per unit and timestamp parsing.
- One physically impossible value was identified: cracking conversion_pct = 102.17% at source row 4953 (unit REF_0011_UNIT_003). Original source row is preserved; it is flagged and must not be silently corrected.
- Publisher disclosures also make this unsuitable for meaningful supervised label prediction, fouling-progression modelling, tray-profile physics validation or independent industrial validation. Keep only as a synthetic software/pipeline test fixture; the CC-BY-NC-4.0 licence is non-commercial.

### Oil-field treatment/stabilization OPSU 2026 — published table transcription
- Kaldybayeva et al. (2026), Energies 19(3), 685, DOI 10.3390/en19030685. This is an oil-field preparation/stabilization unit, not a refinery.
- The publisher-indexed HTML text made Table 1's six process streams and the published Tables 2–4 accessible. Transcriptions are now archived in datasets/Oilfield-treatment-stabilization-2026/streams/ and processed/.
- Reproducible CI recalculates CP = mass flow × Cp / 3.6 and exchanger areas A = Q/(LMTD×K×0.9). All Table 2/3 exchanger areas reproduce within 2%.
- Source caveats: Table 1 stream 4 duty printed as “15.373” is interpreted as 15,373 kW from CP×ΔT but awaits author workbook confirmation; Table 4 utility capacities appear scaled by ×10; Table 4 annual cost arithmetic differs by USD 60; the reported project utility target differs by about 5 kW depending on the section/table used; Table 5 remains image-only. Source values are preserved.
- Supporting data remain available from the corresponding author upon request. This is a published engineering benchmark, not raw historian data or time-series fouling validation.

### Current acquisition boundary
The three additions above do not close the outstanding raw-data requests. Preem LYR, Rijeka 61,170-point series, the 1,240-day fouling series, Swedish 212-stream table and Suez detailed stream table remain unavailable pending author/owner delivery and reuse permission. No emails have been sent. Do not mark the overall collection or independent industrial validation as complete.


### OpenHENS benchmark archive — 17 December 2026
- Upstream HEAD matched pinned revision 5081babe185e2b9c415970de7d269849ac02300b.
- Independent CI run 49949351813 succeeded: 18 CSV cases, 213 process streams (123 hot/90 cold), one XLSX workbook, 16 semicolon-delimited and 2 comma-delimited CSVs; zero QA flags.
- Derived canonical view, case profiles, SHA-256 file inventory and non-destructive QA report are archived under datasets/OpenHENS-benchmarks/processed/.
- Mixed-sector academic/industrial benchmark archive; not refinery-only. The upstream MIT software licence does not automatically grant data rights for all third-party literature cases.


### Minimum-matches MUC/MNM benchmark archive — 17 December 2026
- Independent audit CI [49953349492](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49953349492) completed successfully.
- 51 original MUC files / 1,537 parsed records, 54 derived MNM instances, 18 GAMS files; SHA-256 inventory covers 123 files.
- 1,750 temperature-interval residual recurrences checked; zero failures. Zero MIP structural errors and zero critical flags.
- All 51 same-name raw/MNM pairs are dimension-compatible when MNM is allowed to omit unused utility streams (6 cases).
- Three MNM large-scale files (4–6) were confirmed in the upstream generator source; their generated MUC snapshots are not archived. The generator method and source revision are documented under datasets/min-matches-benchmarks/.
- Review flags: reversed hot utility temperature direction in Furman–Sahinidis 6sp1; two extra numeric fields in 7sp4; four GAMS parameter scripts use clock-based seeds. Raw values remain unchanged.
- This is an algorithmic benchmark archive, not refinery historian evidence. No solver compilation/run was performed.


## EPA 2011 Refinery ICR — verified Component 2 archive and schema (17 December 2026)

- 15 original public binaries are now checked against the acquisition manifest: one Component 1 ACCDB, three Component 2 ZIPs and eleven docket PDFs (0074, 0076, 0078–0086).
- Three Component 2 ZIPs contain 248 file members plus 9 directory entries, 695,910,325 uncompressed bytes. All member SHA-256 values are recorded; CRC, duplicate names, unsafe paths and encryption checks pass.
- The all-pollutants ZIP embeds one ACCDB member (597,458,944 bytes). It was extracted only to a temporary CI path and opened read-only with Jackcess. Schema: one table, 350,743 rows, 66 fields, 13 indexes, four Access field types; zero table metadata errors; no row values exported.
- Field names include facility/emission-unit/process/release-point IDs, pollutants, emissions per year, exit-gas temperature/velocity/flow rate, stack dimensions and source/default flags. These are emissions/stack-source descriptors, not process hot/cold stream or HEN data. Row-level measurement/default provenance remains unreviewed.
- Component 1 schema: 209 tables / 1,010 fields, no row values exported. Component 3 remains a partial PDF-derived transcription; the original workbook is not mirrored. Component 4 companion summary spreadsheets are not mirrored.
- CI: EPA archive/member audit [49962011794](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49962011794) success; Component 2 schema [49961782408](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49961782408) success; latest keyword-screen regeneration CI is [see current workflow runs].
- Disposition: public multi-refinery facility/emissions context and selected feed chemistry only; not a complete stream-level HEN, exchanger inventory or refinery Historian dataset. CBI is excluded. No row-level database data exported.


## PINCHCO Case 24 — source extraction and data boundary (17 December 2026)

- Source PDF is publicly reachable from PINCHCO at https://www.pinchco.com/images/site/case24-benchmarksolutionsforacrudefractionationunit.pdf; the 21-page source itself is linked, not committed as a binary.
- Table 24.1 process stream/utility rows and Tables 24.2–24.4 plus Figure 24.5 numeric results have been transcribed into the repository. The source QA report and dedicated CI are under `datasets/PINCHCO-Case-24-Crude-Fractionation/validation/`.
- This case is a steady-state published HEN benchmark; it is not a historian time series and contains no fouling/cleaning observation series.
- Source-transcription arithmetic and aggregate energy/cost checks pass. The independent HEN synthesis and match-level reproduction remain open under P7-02.
- Explicit reuse licence for the source PDF/transcribed numerical tables was not established in this audit. Preserve citation; do not infer open redistribution rights from public URL availability.


## Additional industrial Historian sources — audit 17 December 2026

| Source | Upstream evidence | Repository state | Next action |
|---|---|---|---|
| Motor Oil Greece compressor 2022 | DCS; 25 sensors; ~35,036 readings/sensor; 11.1 MB XLSX; Zenodo 14866092 | Dossier only; not mirrored; licence verification pending | Verify licence/checksum; acquire only if absent |
| Arab Potash centrifuge 2022–23 | ABB 800xA DCS/Historian; 525,600 one-minute rows; XLSX/CSV; Zenodo 17885723 | Dossier only; not mirrored | Verify record licence and checksums; preserve both source formats |
| Aker BP Valhall | Live time series, maintenance, P&IDs via Cognite | Access-gated; no static raw export | Register and export permitted tag/time subsets |
| Petrobras 3W v2 | Parquet; real and simulated/drawn well instances; CC BY 4.0; ~1.74 GB | Upstream only; not mirrored | Pin release and real-only manifest; do not mirror entire large archive |
| Equinor Volve | ~40,000 field files | Official source only; not mirrored | Select operational series and create file manifest |
| Zhejiang boiler | DCS; 86,400 samples, 30 variables, 5 s; raw/incomplete and imputed variants | Dossier only; not mirrored; licence verification pending | Verify Figshare licence; acquire raw/incomplete variant first |
| Gelfilter | Chemical-plant differential-pressure run-to-failure ZIP/CSV | Dossier only; Historian origin/redistribution terms unverified | Review terms; classify as ancillary RUL data |
| TUM mini-plant | Original Zenodo ZIP already committed once; hash/ZIP/CSV/YAML QA completed | **Already archived; intentionally not downloaded again** | No acquisition action |

This update records source dossiers and next actions; it does not mark the seven new source binaries as locally acquired. See `datasets/open-industrial-historian/ACQUISITION-REGISTER.csv`.
