# Dataset acquisition status

Updated 17 December 2026.

## Successfully committed to GitHub

### New acquisition and quality-control work
- Canonical unit-normalized table committed at `datasets/normalized/core-streams-canonical-v1.csv` (168 normalized stream/segment records from 15 selected source files, including 19 Preem HCU appendix stream records; HCU CP is explicitly derived and not treated as an independent measurement).
- Row-level provenance-aware audit committed at `datasets/normalized/stream-energy-balance-audit-detail.csv`; summary v2 at `datasets/normalized/stream-energy-balance-audit-summary-v2.csv`.
- System-boundary reconciliation committed for Azzawiya and the 6H1C crude-feed case at `datasets/normalized/system-boundary-reconciliation.csv`.
- Data dictionary and conversion/validation rules committed in `datasets/normalized/unit-normalization-and-validation.md`; reproducible Python checker at `datasets/normalized/validate_normalized_streams.py`.
- External data-request drafts saved under `requests/`. **No requests/emails have been sent.**

### A. Refinery / petrochemical stream and equipment data
- **PINCHCO Case 23 – Bandar Imam:** 6 hot + 10 cold process streams, utility inputs and preliminary balance report. C10 remains unresolved (~13.044% relative mismatch).
- **PINCHCO Case 24 – Crude Fractionation:** 11 hot + 2 cold process streams, utilities and balance report. Rounded sensible-heat balances are consistent.
- **Zawia 2026 – catalytic naphtha reforming:** 3 hot + 4 cold streams with reported CP values, heat duties, pinch targets, area and cost results. Seven balances independently checked (max relative difference 0.00753%). CC BY-NC 4.0.
- **Kuwait CDU preheat train 2021:** 8 hot streams, four serial crude-feed temperature segments, 19 existing exchanger records, energy targets and retrofit economics. Derived crude CP and segment definitions are explicitly labelled. CC BY 4.0.
- **Canadian FCC 2012:** 15 equipment/service rows, utility targets, furnace efficiency, on-stream hours and energy prices. Process-to-process and process-to-utility services remain distinct. Non-commercial reproduction conditions documented.
- **Azzawiya CDU 2026:** six exchanger matches, hot/crude temperature intervals, crude CP, base/S1/S2 exergy destruction and system-level performance. Per-match duties and individual hot-side CP values are derived from published rounded data and labelled derived. CC BY 4.0.
- **Suez ADU 2023:** Table 3/4 scenario data and source-conflict register committed. Actual unit data were supplied by SOPC, but the source says the data are confidential and the supplementary Table S1 stream dataset was not obtained.
- **Aramco/Luberef Yanbu VDU 2022:** aggregate utility targets and retrofit economics saved. Table 1 is image-based and was not reliably transcribed.
- **Classic 6H1C preheat train:** CP, temperatures, exchanger duties/areas, utility prices, temperature segments and balance check. Source paper states it is adopted from earlier literature; not counted as a new independent plant.
- **Swedish refinery 2020:** site totals and Table 1 energy-target scenarios committed. Paper reports 212 streams (122 hot/90 cold); detailed stream rows are not supplied as a machine-readable file.
- **2020 fouling/cleaning industrial case:** nine exchanger sections with geometry and deposition/removal parameters, cleaning times/costs and economics.
- **2022 dynamic refinery fouling paper:** source/provenance and licence note committed. The publisher page provides original CSV downloads for its Tables 3 and 4; they were not copied because CC BY-NC-ND 4.0 prohibits derivatives. Its 1,240-day raw time series is not publicly downloadable.
- **2025 refinery fouling study:** published summary statistics for six process variables based on 61,170 observations each, crude properties and exchanger geometry. Raw time series not included.

### B. Other industrial process data (not refinery)
- **Oil treatment/stabilization OPSU 2026:** published Table 1 six-stream transcription and Tables 2–4 exchanger/energy transcriptions archived; automated CP/duty and area recalculation CI passed. It is an oil-field preparation/stabilization unit, not a refinery. Table 4 scale/arithmetic conflicts and Table 1 stream-4 notation remain flagged; Table 5 is not transcribed; raw supporting data remain available on request.

### C. Academic benchmark data
- PINCHCO Cases 6–10, 13–22, 25 and 26: 20 additional case folders and 173 process-stream rows (counting Case 8 once despite three stream-table variants). The original Case 23/24 directories add 29 rows.
- PINCHCO small HEN examples: ten distinct 2H/2C systems with 40 stream records. Duplicate/related examples are described in the folder README.
- PINCHCO literature problem examples: seven folders with 46 rows from the source tables, including Björk–Westerlund, Barbaro, Ziyatdinov and Ciric–Floudas; some mCp values are reported, others are derived and marked.
- OpenHENS: 18 CSV cases and one XLSX practice workbook; 213 stream records (123 hot, 90 cold).
- Imperial minimum-matches: 51 MUC input files, 54 derived MNM instances and 18 GAMS source files. Synthetic/random instances and derivative files are identified separately.

### D. Additional raw-data acquisition leads
- **Preem LYR whole-refinery inventory:** public 2013 report confirms stream rows for all PFD-identified process streams and per-unit worksheets; the detailed workbook is administered by CIT. Source register and request draft committed; workbook not obtained.
- **EPA 2011 refinery ICR:** 15 original binaries are committed under `datasets/raw-public-binaries/EPA/`: Component 1 non-CBI ACCDB, three Component 2 ZIPs, and all 11 linked docket memorandum PDFs (0074, 0076, 0078–0086). Component 3 has partial PDF-derived public transcriptions (nine selected facility examples and Tables V-1/V-2/V-3); the original companion Excel workbook is not mirrored. Separate Component 4 companion summary spreadsheets are not mirrored. The two large Component 2 ACCDB files exceed the GitHub single-file threshold. Raw facility submissions 0064–0069 have not been mirrored as a screened set. See `datasets/EPA-2011-Refinery-ICR/README.md` and `COMPONENT-3-EXTRACTION-NOTES.md`.
- **TUM continuous distillation mini-plant:** the original 3.56 MB Zenodo ZIP is committed under `datasets/raw-public-binaries/Ancillary-lab-data/` (28 lab experiments, approximately 630 h at 30-second intervals, CC BY 4.0). It is not refinery/fouling data.

### D. Industrial engineering summaries and wider energy context
- **EU28 Industrial Process and Waste Heat (Mendeley 2020):** original `Dataset_Industrial_Process_and_Waste_Heat.xlsx` is archived unchanged at `datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx` (83,341 bytes; SHA-256 `c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e`). Two worksheet cell-grid exports, 213 source rows, 62 process groups, sector reconciliations and QA are stored under `datasets/EU28-industrial-waste-heat-2020/`. Refinery subset: 34 rows across 9 groups; sector aggregates only, not a stream-level HEN dataset.
- IndustryHeat-EU 2026: pinned v1.2.0 archive extracted; 56 CSVs, 28 geographic regions and 313 process mappings verified by successful CI. Macro sector-level context only, no refinery-specific HEN streams.
- OIL-019 synthetic refinery sample: all 8 CSVs / 210,820 rows archived from pinned HF revision; independent structural QA passed. One physically impossible conversion_pct value (102.17%) is flagged. Synthetic CC-BY-NC-4.0 only; exclude from measured industrial data and model validation.
- Swedish refinery detailed 212-stream source table: not obtained.
- Suez CDU supplementary Table S1: mentioned by the paper as containing flow, temperature, duty and CP data, but the data availability statement says confidential; not obtained.
- Zawia/Azzawiya source PDF binaries are not in the 22-file archive; structured data/metadata are stored from accessible article text and tables.

## Validation / data-quality flags
- Case 23 C10: ~13.044% preliminary energy-balance mismatch. Preserve source value; do not treat as validated.
- Case 24: stream duties agree with rounded mCp·ΔT.
- PINCHCO benchmark transcriptions: validation table is `datasets/PINCHCO-Benchmarks/validation/energy-balance-summary.csv`. Some source tables omit mCp, and isothermal/phase-change streams are excluded from sensible-heat checks.
- Case 6 MAGNETS: source Table 6.1 labels heat and U*f in MW-based units, while the narrative/results are kW-scale; unresolved source-unit conflict.
- Case 15: the original heat column unit header appears inconsistent with reported mCp; review against primary source.
- Case 25: utility costs are exceptionally high and their origin is stated as unclear in the source.
- Case 26 Example 1: phase-change streams are not checked with sensible mCp·ΔT.
- Case 9 Castillo nitric-acid: corrected BFW duty for C4 is 493.21 kW in the enriched source transcription; H4/H5/C4/C5 include utility-related services and must not be blindly treated as process streams.
- Azzawiya 2026 exergy case: hot-side CP and individual Q values are derived from Table 1 temperature intervals and the reported crude CP; source assumptions include constant CP, negligible heat loss and pressure drop.
- Kuwait refinery: crude-feed stages are sequential intervals along one physical feed, not independent crude streams.
- Canadian FCC: equipment table includes process-to-utility and utility-to-process rows; maintain classifications.
- Suez ADU: Table 3/4 and article prose have numerical discrepancies for some base/target cold and hot duties; see `source-consistency-notes.csv`. Do not collapse these into one unique target without resolving the source.

## Missing source binaries / data that were not downloaded
- PINCHCO Case 23/24 PDFs and other PINCHCO PDFs: public links documented, source binary not mirrored.
- EU28 Mendeley 2020 workbook: `Dataset_Industrial_Process_and_Waste_Heat.xlsx`, 81.4 kB, CC BY 4.0; public file preview read, binary transfer unavailable.
- IndustryHeat-EU 2026 ZIP: `industry_heat_eu_v1.2.0.zip`, 79.5 kB, CC BY 4.0; metadata only.
- Swedish refinery 212-row table: paper says 212 streams, no verified public machine-readable table.
- 2020 refinery fouling 1,240-day row-level measurement series: described/figured, not published as downloadable rows.
- 2022 dynamic model paper: publisher page shows a CSV download control for Table 3; Table 4 is displayed as HTML and a separate CSV export was not verified. Preserve any obtained source file unmodified (CC BY-NC-ND 4.0).
- 2025 fouling study 61,170-row time series: authors provide on request.
- OPSU field oil preparation/stabilization stream table: image-based, supporting data available on request; aggregate result only.
- Aramco/Luberef Yanbu VDU B-1001 Table 1: source confirms real historian-based hot/cold stream extraction, but the table is a low-resolution image that could not be reliably transcribed. Aggregate utility and retrofit numbers are stored.
- Zawia/Azzawiya source PDF binaries are not mirrored; structured data/metadata are stored from accessible article text and tables.
- Suez CDU Table S1: article refers to supplementary hot/cold stream data but states “The data that has been used is confidential”; no public file was verified.

## No-fabrication rule
Do not synthesize missing raw records from summary statistics, graphs or incomplete figures. Future stochastic fouling/operating scenarios must be labelled synthetic and placed in a separate `scenarios/` or `synthetic/` folder.


## New source verification and acquisition work (15 December 2026)

### Publicly accessible HCU appendix transcription
- A 2015 Chalmers thesis by Cristina Murcia Mayo reproduces a Preem-provided Hydrocracker Unit data appendix. The repository now includes a literal transcription of Table 9.1 (19 stream rows) and Table 9.2 (32 temperature measurements with lower/upper bounds) under `datasets/Preem-LYR-HCU-2015-transcription/`.
- This HCU subset is not the 2013 full-refinery workbook and must not be counted as the same scope or as a time series.
- The FCP source unit label is internally inconsistent (`[MJ/Kg]` in the tables versus heat-flow-capacity notation in the thesis); it is preserved verbatim. The separately derived Q/|Ttarget−Tstart| value is labelled derived.
- Multiple measurement readings remain literal source strings. The source says highlighted readings are estimates, but the extraction did not preserve highlighting; no row-level estimate label is invented.
- Two stream-name strings appear truncated in text extraction and are flagged for visual verification.

### Reconfirmed outstanding source access
- **Preem full LYR workbook:** request draft remains pending; CIT administers the source workbook. HCU appendix transcription does not complete this.
- **Rijeka 61,170-point series:** article states available from authors on request; raw rows remain absent.
- **2022/2020 1,240-day series:** daily-average measurements are described in the paper, but a downloadable row-level time series has not been identified. Publisher CSVs for 2022 Tables 3 and 4 are distinct from the daily historian series and must be retained unmodified under CC BY-NC-ND 4.0.
- **Swedish 212-stream table:** article reports 122 hot and 90 cold streams but no machine-readable row-level file. Request draft added as `requests/06_SWEDISH_212_STREAM_DATA_REQUEST.md`.
- **Suez Table S1:** still unavailable; the article states plant data are confidential.
- **EPA ICR:** official EPA page identifies public non-CBI Components 1–4. They remain to be downloaded and field-mapped. These files are supporting refinery data, not a verified 212-row HEN stream table. CBI material must not be sought or added.
- **PDF/Excel source binaries:** see `literature/PRIMARY-SOURCE-BINARY-REGISTER.md`. The current acquisition pass did not mirror the missing primary PDFs/XLSX/CSV binaries. Public source links, licenses and restrictions are recorded. No binary has been fabricated or substituted with metadata.

### Expanded property coverage requirements
- `DATA-DICTIONARY.md` now specifies flow, composition, pressure basis, phase, Cp(T), enthalpy, density, viscosity, conductivity, exchanger geometry/performance and time-series sensor/quality fields.
- Existing cross-case data remain incomplete; blank properties are intentionally retained. No pressure, composition or time-series rows are inferred from summary statistics.

**Contact status:** request drafts are stored in `requests/`; no emails have been sent and no third-party access has been granted.


## Additional public EPA extraction and transfer attempt (15 December 2026)
- Reviewed EPA's official Component 3 Technical Memorandum (docket document 0078). A selected nine-record non-CBI facility-average extract, cross-joined across Tables IV-1A and IV-1B, is committed at datasets/EPA-2011-Refinery-ICR/processed/component3-feed-chemistry-selected-9-records.csv. Definitions, source QA warnings, and scope limitations are documented in COMPONENT-3-EXTRACTION-NOTES.md.
- This EPA subset contains feed-level HHV, density, API gravity and trace-element analysis with detection-limit qualifiers. It does not provide complete process-stream Cp(T), pressure, enthalpy, flow or HEN connectivity.
- Direct binary transfers for public PDF/XLSX/ACCDB/ZIP files were attempted from the session environment but the file-transfer path failed. The source URLs remain documented; no binary has been falsely marked as downloaded.
- A consolidated eight-item status, including all author/plant-owner access blockers, is in datasets/ACQUISITION-STATUS-2026-12-15.md.

## Additional public-source deposits (15 December 2026)
- EPA Component 3 Tables V-1, V-2 and V-3 were transcribed from the official 30 March 2012 memorandum into three separate CSVs under `datasets/EPA-2011-Refinery-ICR/processed/`. Their units, weighting basis, count denominators, and data-quality limitations are documented in `COMPONENT-3-PUBLIC-AGGREGATES.md`.
- The nine example facility-average rows from paired Tables IV-1A/IV-1B were checked against the published PDF. They remain a selected nine-row extract, not a complete reproduction of the Component 3 workbook.
- A six-variable dictionary and a detailed raw-data intake/validation specification were added for the Rijeka study. Neither supplies or reconstructs the missing 61,170-observation series.
- A structure/count/grouping validator was added for EPA Component 3 CSVs.

These deposits improve public-source coverage but **do not close** the outstanding acquisition items. The 61,170-row Rijeka historian data, 1,240-day refinery series, full Preem workbook, Swedish 212-stream table and Suez detailed stream table remain unavailable without author/owner approval. Original primary binary files remain unmirrored.

## EPA public-file docket IDs
The exact docket ID crosswalk for the linked Component 1–4 artifacts is maintained at `datasets/EPA-2011-Refinery-ICR/EPA-DOCKET-ITEM-CROSSWALK.csv`. It provides a retrieval route for public non-CBI artifacts; it does not imply the original binaries were downloaded. The Component 4 list includes FCC 0086, Delayed Coker 0085, Catalytic Reformer 0084, Hydrogen Plant 0079, Sulfur Recovery 0080, Cooling Water 0083, Fuel Gas 0081 and Wastewater 0082.

## Primary-source binary acquisition — additional checked sources
The public-binary acquisition workflow has completed a download/verification pass and successfully downloaded (HTTP 200, correct file signature, SHA-256 recorded) the following original files into a GitHub Actions artifact:
- EPA Component 1 non-CBI Access database (59,506,688 bytes).
- EPA Component 2 all-pollutant non-CBI ZIP (33,427,290 bytes), HEM inputs ZIP (22,115,284 bytes) and refinery aerial maps ZIP (5,064,971 bytes).
- Preem LYR 2013 report PDF (30 pages) and Preem HCU 2015 thesis PDF (81 pages).
- Swedish refinery 2020 paper PDF (29 pages), 2020 refinery fouling paper PDF (33 pages), and Suez ADU 2023 paper PDF (10 pages).
- TUM continuous-distillation mini-plant ZIP (3,563,071 bytes; MD5 matches Zenodo record). This is ancillary laboratory data, not refinery data.

The verified archive is 88,709,758 bytes and its manifest records SHA-256 for each downloaded source. The workflow's first repository push hit a stale-branch race because a separate documentation commit advanced `main` during the download. The next workflow run is configured to rebase and retry before pushing; until that succeeds, the above files are preserved as a workflow artifact rather than represented as already committed in the repository.

Final acquisition corrected the earlier transfer failures: all 11 EPA docket PDFs and the Rijeka and Suez article PDFs are now mirrored. Only two source PDFs remain failed in the manifest: the 2022 Taylor & Francis article PDF (HTTP 403) and the Imperial 2020 REF-X thesis (HTTP 530/rate limit). The 569.78 MB and 220.07 MB EPA Component 2 ACCDB files exceed the GitHub 99 MB per-file threshold and were intentionally not included.

## Final verified binary mirror — 15 December 2026
The public source-binary archive has now been pushed to `main` and independently verified from the repository tree:
- 22 original binary files, 163,089,033 bytes.
- 15 EPA files: four public data packages and eleven docket memorandum PDFs (Component 1 0074, Component 2 0076, Component 3 0078, and Component 4 unit memos 0079–0086).
- Six refinery research PDFs: Preem 2013 report, Preem HCU 2015 thesis, Swedish refinery 2020 article, refinery fouling 2020 article, Rijeka 2025 article and Suez ADU 2023 article.
- One ancillary TUM continuous-distillation laboratory ZIP.
- Manifest: 24 attempts, 22 downloaded and two failed. All successful entries have source URL, byte count, SHA-256 and HTTP status.
- The full-size 569.78 MB and 220.07 MB EPA Component 2 ACCDB files are excluded due the repository's per-file limit. EPA Component 3 Excel and separate Component 4 source-test summary spreadsheets remain missing.
- The 2020 Imperial PhD thesis binary (HTTP 530/rate limit) and 2022 Taylor & Francis PDF (HTTP 403) are not archived; their public pages remain referenced in the source index.

This corrects the older transfer-status paragraphs above: the 22 verified binaries are committed, not merely held as workflow artifacts.


## Definitive acquisition result — latest verification (15 December 2026)
This section supersedes earlier provisional transfer notes in this file. GitHub Actions run [49498241712](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49498241712) completed successfully and pushed archive refresh commit `950439c`. The current Git tree was queried after the push and confirms **22 original binary files totalling 163,089,034 bytes** under `datasets/raw-public-binaries/`. The latest manifest contains **25 attempts: 22 downloaded and 3 failed**. The failures are the 2022 Taylor & Francis PDF (HTTP 403), the 2020 Imperial REF-X thesis PDF (HTTP 522), and the Mendeley EU28 workbook (HTTP 401; its public API download endpoint requires OAuth authorization). The EU28 workbook is not mirrored. Its public metadata page confirms the workbook is 81.4 kB and CC BY 4.0, but its refinery subset is reboiler/condenser heat aggregates, not full stream records.

The full Preem LYR workbook, Rijeka 61,170-row time series, Swedish 212-stream table, REF-X 1,240-day historian export and confidential Suez Table S1 remain unavailable without author/refinery-owner delivery and reuse approval. EPA Component 3 and Component 4 summary spreadsheets and the 569.78 MB / 220.07 MB Component 2 Access databases also remain unmirrored. Request drafts exist, but **no emails have been sent**. See `datasets/FINAL-ACQUISITION-RESULT-2026-12-15.md` for the detailed verified boundary and next steps.


## Verified update — 17 December 2026

- IndustryHeat-EU v1.2.0 acquisition/inventory CI: [49939128053](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49939128053) — SUCCESS.
- OIL-019 acquisition, integrity, structural QA and row-level physical-domain flag CI: [49948623540](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49948623540) — SUCCESS. The source remains explicitly synthetic.
- OPSU 2026 published stream/exchanger transcription recalculation CI: [49948574169](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49948574169) — SUCCESS. Table 2/3 exchanger area calculations reproduce within 2%; source discrepancies remain open.
- No raw Historian or author workbook was acquired in these three additions. Preem, Rijeka, 1,240-day fouling, Swedish 212-stream and Suez detailed stream-data blockers remain open. No external requests have been sent.


### OpenHENS mixed-sector benchmark archive — 17 December 2026
- Independent CI run [49949351813](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49949351813) — SUCCESS.
- Verified 18 immutable CSV cases / 213 process streams (123 hot, 90 cold), plus one XLSX practice workbook; 16 semicolon and 2 comma delimiters.
- Canonical derived stream view, case-level profiles, SHA-256 file inventory and QA report committed. Zero structural/temperature-direction flags.
- Mixed-sector algorithmic benchmark, not refinery-only. The upstream MIT software licence does not automatically license the underlying third-party benchmark data.


### Brazil — separate industrial fouling publication families (2023 and 2025)
- **Soares et al. (2025), southeastern-Brazil 25-exchanger refinery:** source reports seven branches, 25 shell-and-tube exchangers, 57,225 records and period 2014-09-01 to 2021-07-25. Raw CSV is not publicly available; confidentiality is stated. The 45-row evidence ledger, corrected README, QA report and detailed literature audit are stored under `datasets/industrial-refinery-fouling/BRAZIL-CDU/` and `literature/BRAZIL-2025-25-EXCHANGER-INDUSTRIAL-DATASET-AUDIT-2026-12-17.md`.
- **Apio et al. (2023), constrained-EKF CDU HEN case:** separate publication DOI 10.1080/00986445.2023.2202316. Public metadata/abstract confirms a real CDU preheat-train case and constrained Kalman filtering/smoothing for unavailable measurements and fouling resistance. Plant identity, exchanger count, row count, cadence and raw data are not disclosed. Separate source-evidence folder created at `datasets/industrial-refinery-fouling/BRAZIL-CDU/APIO-2023/`.
- **Lineage rule:** do not merge the two papers or assume they describe the same refinery/asset/historian rows. No raw CSV from either source has been acquired.
