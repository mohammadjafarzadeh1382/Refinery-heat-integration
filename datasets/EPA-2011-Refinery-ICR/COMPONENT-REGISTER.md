# EPA 2011 Petroleum Refinery ICR – public component register

**Official source page:** https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector  
**EPA docket:** EPA-HQ-OAR-2010-0682  
**Page last updated by EPA:** 21 September 2026 (verified 15 December 2026)

EPA states that the ICR was sent to U.S. petroleum-refining facilities in 2011 and that public non-CBI files are provided. CBI material is held separately by EPA and is not public; do not seek or reconstruct it.

## Public component inventory

| Component | Official file(s) listed by EPA | Size stated by EPA | Potential use in this project | Limitation |
|---|---|---:|---|---|
| 1 – process/control questionnaire | Non-confidential compiled database (ACCDB); compilation of non-confidential responses in docket | 56.75 MB ACCDB | Facility process/unit context and control information | Not a guaranteed stream-by-stream thermal HEN table |
| 2 – emissions inventory | Revised non-CBI all-pollutant ZIP and ACCDB; separate HAP-only ACCDB; HEM input files and refinery maps | 31.88 MB ZIP; 569.78 MB ACCDB; 220.07 MB HAP ACCDB; 21.09 MB HEM ZIP; 4.83 MB map ZIP | Unit/source inventory and emissions context; potential joins to other public records via facility IDs | Not stream thermal data; large files; HAP-only database has a distinct scope |
| 3 – distillation-feed sampling | Non-CBI distillation-feed composition spreadsheet plus an aggregate summary incorporating protected information without identifying specific facilities | EPA page does not state spreadsheet size | Feed chemistry context and selected crude/feed property proxies | Facility-specific CBI results are not exposed; this does not supply full stream Cp(T), pressure, enthalpy or HEN duties |
| 4 – emissions source testing | Unit-specific memoranda and spreadsheets (FCC, delayed coker, catalytic reformer, hydrogen plant, sulfur recovery, cooling water, fuel gas, wastewater) | Individual files | Unit operating/emissions context and selected source-test conditions | Emission-source test data are not an exchanger stream inventory |

## Raw facility submissions
EPA says original facility ICR submissions for Components 1–4 are indexed in the federal docket by Facility ICR ID. Its page directs users to docket documents 0064–0069 in EPA-HQ-OAR-2010-0682. Facility-level files may contain CBI or other restrictions; use only publicly released non-CBI material.

## Download and archival status
- The official EPA page and file list have been verified.
- Four public EPA binary packages are now mirrored: Component 1 non-CBI ACCDB; Component 2 revised all-pollutant ZIP, HEM inputs ZIP and refinery maps ZIP.
- All eleven linked Component 1–4 docket memorandum PDFs (0074, 0076, 0078, and 0079–0086) have also been downloaded unchanged and mirrored under `datasets/raw-public-binaries/EPA/Docket/`.
- The Component 3 Excel spreadsheet and separate Component 4 summary spreadsheets are still not mirrored. The two large Component 2 ACCDBs (569.78 MB and 220.07 MB) exceed the GitHub single-file threshold used for this repository and were not committed.
- Facility-specific raw submissions (0064–0069) have not been mirrored; use only public non-CBI records and review each docket file before adding it.
- If the files are later obtained, preserve the original binary, record the exact URL/revision/date/size and checksum, then create a separately documented extraction/analysis copy. Never edit the original file in place.

## Relevance and boundaries
This is a valuable multi-refinery supporting source for process and emissions context, but it is not a replacement for Preem's 212/full-site stream tables, Rijeka's historian series or a plant-specific HEN dataset. EPA's public non-CBI release is not permission to infer or publish protected facility-level values.

## Contact
EPA page lists Brenda Shine for questions about the petroleum-refining sector: shine.brenda@epa.gov, +1 919-541-3608. The request draft for data-field/crosswalk clarification is requests/04_EPA_REFINERY_ICR_CROSSWALK_REQUEST.md.


## Component 3 table extraction (15 December 2026)
The official EPA technical memorandum in docket document 0078 was reviewed. It describes the five-tab Excel workbook, 130 submissions, 30 CBI claims aggregated so they cannot be traced to an individual refiner, and EPA's BDL/DLL/ADL conventions. A selected nine-record join of the publicly printed non-CBI facility-average Tables IV-1A and IV-1B has been transcribed to processed/component3-feed-chemistry-selected-9-records.csv. See COMPONENT-3-EXTRACTION-NOTES.md for the source, QC warnings and limitations. The full Excel workbook remains unmirrored; this extract is partial and is not the complete Component 3 dataset.

## Exact EPA public docket-item crosswalk

The current EPA landing page was opened and each Component 4 link was followed to capture its docket document identifier. The crosswalk is stored in `EPA-DOCKET-ITEM-CROSSWALK.csv`.

| Component | Docket item | EPA artifact |
|---|---:|---|
| 1 | 0074 | Non-confidential Component 1 compilation memorandum |
| 2 | 0076 | Emissions Data Quality Memorandum and Development of the Risk Model Input File |
| 3 | 0078 | Summary of Distillation Feed Composition Analysis |
| 4 | 0086 | Fluid Catalytic Cracking Unit memo and summary table |
| 4 | 0085 | Delayed Coker Unit memo and summary table |
| 4 | 0084 | Catalytic Reformer Unit memo and summary table |
| 4 | 0079 | Hydrogen Plant memo and summary table |
| 4 | 0080 | Sulfur Recovery Unit memo and summary table |
| 4 | 0083 | Cooling Water memo and summary table |
| 4 | 0081 | Fuel Gas memo and summary table |
| 4 | 0082 | Wastewater memo and summary table |
| 1–4 | 0064–0069 | Individual facility submissions organized by Facility ICR ID |

The EPA landing page pairs each Component 4 memo with a summary spreadsheet. Some component artifacts share the same docket record in the landing page. The CSV crosswalk now marks the memo PDFs and selected public EPA ZIP/ACCDB packages as mirrored where they exist in `datasets/raw-public-binaries/`. It separately marks the companion Excel summary spreadsheets, oversized ACCDBs and facility submissions that remain uncollected.

Official EPA landing page: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector


## Archive-state reconciliation — 17 December 2026

The repository tree and binary manifest were rechecked. The current committed archive contains 15 EPA binaries: Component 1 ACCDB (1), Component 2 ZIP packages (3), and public docket memorandum PDFs (11; IDs 0074, 0076 and 0078–0086). This confirms the “mirrored” statuses above. The original Component 3 Excel workbook, separate Component 4 summary spreadsheets and two oversized Component 2 ACCDB files remain unmirrored. Facility submissions 0064–0069 have not been screened and mirrored as a set; each must be checked for public/non-CBI status. See `QA-REPORT.md` and `validate_epa_icr_archive.py` for the reproducible archive check.


## Component 1 Access database — schema inventory (17 December 2026)

The archived public non-CBI ACCDB has now received a reproducible read-only schema inventory.

- Source file: `datasets/raw-public-binaries/EPA/Component-1/non-cbi-component1.accdb`, 59,506,688 bytes.
- SHA-256: `3a0a542b630cab09691b6514e696439e38d476410848d552bbd0cb2542faa171` (matches acquisition manifest).
- Result: 209 user tables, 1,010 field definitions, eight Access field types, zero table-inventory errors.
- Selected tables expose process-unit throughput and steam-demand context; fired-heater heat-input and air-preheat fields; boiler/steam-generation capacity and steam pressure; cooling-water flow and make-up rates; facility-level fuel consumption; and refinery unit descriptors.
- The inspection was read-only. No database record values or facility-level rows were exported.
- Reproducible outputs are in `component1-schema/generated/`; interpretation and limitations are in `component1-schema/SCIENTIFIC-SUITABILITY-REVIEW.md`.
- CI: schema run [49959125872](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959125872) and archive-validation run [49959101862](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959101862), both SUCCESS.

**Disposition:** useful as facility, unit and energy-system context. The metadata inventory did not identify dedicated exchanger / hot-cold stream / HEN-connectivity or time-indexed historian tables. Component 1 is therefore not a stream-level HEN dataset and must not be used to infer missing thermal duties, Cp, enthalpy, exchanger performance or fouling history.


## Component 2 ZIP internals — structural audit (17 December 2026)

The three archived Component 2 ZIPs contain 248 file members (plus 9 directory entries) and 695,910,325 uncompressed bytes:
- All-pollutant package: one ACCDB, 597,458,944 bytes uncompressed.
- HEM package: 104 XLS files, 93,224,448 bytes.
- Aerial-map package: 142 KMZ files plus one XLSX, 5,226,933 bytes.

All member SHA-256 values are stored under datasets/EPA-2011-Refinery-ICR/validation/component2-zip-member-inventory.csv. ZIP CRC checks pass; no duplicate member names, unsafe paths, encrypted members or nested archives were found. The all-pollutant ACCDB is being schema-inspected in a separate read-only CI step from a temporary extraction; its uncompressed binary is not copied into the repository.


## Component 2 public ACCDB schema — 17 December 2026

The all-pollutants ZIP contains one Access database member, uncompressed size 597,458,944 bytes. A temporary, read-only Jackcess inventory reports one user table (Actual_HAPs+CAPs+Other), 350,743 rows, 66 fields and 13 indexes, with no table-metadata errors. Its 66 field definitions are 50 TEXT, 13 DOUBLE, 2 LONG and 1 BOOLEAN.

Relevant schema names include facility/emission/process/release-point IDs, pollutants, emissions per year, stack height/diameter, exit-gas temperature/velocity/flow rate, fugitive dimensions and source/default flags. These are emissions-inventory/stack-source descriptors; they do not form process hot/cold streams, exchanger data or HEN connectivity. No row values were exported, and default/measurement provenance has not been assessed at row level.


## Attachment-level audit update — 17 December 2026

The current EPA landing page explicitly lists one Component 3 non-CBI Excel workbook and eight Component 4 companion summary spreadsheets. The current repository contains the corresponding memo PDFs but not those spreadsheet attachments. The same docket URL is used for each memo/spreadsheet pair; a mirrored memo PDF is not proof that the spreadsheet attachment has been acquired. The crosswalk now has separate rows for all eight Component 4 spreadsheets and retains the Component 3 workbook as not mirrored.

EPA also identifies individual facility submissions in docket documents 0064–0069. These are not treated as one freely downloadable public bundle: every attachment must be screened for non-CBI status and relevance before acquisition. The two large Component 2 ACCDB files remain separately unmirrored.

See [EPA-PUBLIC-ASSET-AND-ACCESS-AUDIT-2026-12-17.md](EPA-PUBLIC-ASSET-AND-ACCESS-AUDIT-2026-12-17.md) for the reconciled inventory, scientific disposition and acceptance criteria.
