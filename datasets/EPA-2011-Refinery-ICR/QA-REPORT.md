# EPA 2011 Petroleum Refinery ICR — dataset QA and acceptance report

**Review date:** 17 December 2026  
**Dataset ID:** `EPA-2011-REFINERY-ICR`  
**Disposition:** ACCEPTED AS A PUBLIC MULTI-REFINERY CONTEXT / FEED-CHEMISTRY SOURCE; NOT A COMPLETE STREAM-LEVEL HEN DATASET; NOT RAW HISTORIAN.

## 1. Scope and classification

The EPA 2011 Petroleum Refinery Information Collection Request (ICR) gathered facility questionnaire, emissions inventory, distillation-feed sampling and selected source-test information. Public release is limited to non-confidential material. EPA states that some submissions were claimed as confidential business information (CBI); this repository does not include, infer or reconstruct CBI.

The archive contains multiple data classes that must remain separate:

- Original public EPA binaries: Component 1 non-CBI database; Component 2 public ZIP packages; Component 1–4 docket memorandum PDFs.
- Published-source transcriptions: Component 3 selected facility-average tables and sector aggregate tables from docket item 0078.
- Metadata and crosswalks: docket item IDs, official source URLs, component, artifact type, download status and limitations.
- Not present: complete raw facility submissions, Component 3 workbook, separate Component 4 companion spreadsheets, two oversized Component 2 Access databases, and refinery historian time series.

## 2. Original binary archive — verified repository inventory

The repository tree and `datasets/raw-public-binaries/ACQUISITION-MANIFEST.csv` identify **15 original EPA files**:

| Group | Files | Contents |
|---|---:|---|
| Component 1 | 1 | Non-CBI compiled Access database |
| Component 2 | 3 | All-pollutant ZIP, HEM input ZIP, refinery aerial-map ZIP |
| Docket memoranda | 11 | Component 1–4 public memorandum PDFs, docket IDs 0074, 0076, 0078–0086 |

Original files are stored under `datasets/raw-public-binaries/EPA/`; the manifest records the original URL, byte count, SHA-256, HTTP result, reuse note and exact relative path. The files are preserved unchanged.

The dedicated validator checks every EPA manifest row against the repository file, verifies byte size and SHA-256, checks PDF signatures, runs ZIP integrity tests and checks the Microsoft ACE Access database signature. It also checks the docket crosswalk and runs the Component 3 transcription validator.

## 3. Component 3 — distillation-feed chemistry

Primary source: Bouchard (2012), *Summary of Distillation Feed Composition Analysis*, U.S. EPA, docket EPA-HQ-OAR-2010-0682-0078, 30 March 2012.

EPA describes 130 facility submissions and five workbook tabs. Thirty submissions claimed CBI; protected facility-specific values are not reproduced. The memo explains BDL, DLL and ADL qualifiers, and notes that quality assurance was still in progress at the time.

Archived public transcriptions:

| File | Records | Meaning |
|---|---:|---|
| `component3-feed-chemistry-selected-9-records.csv` | 9 | Selected public non-CBI facility-average examples, joined by printed ICR_ID from Tables IV-1A and IV-1B |
| `component3-sector-aggregates-table-v1.csv` | 16 | Table V-1 equal-weight facility-average summaries |
| `component3-sector-throughput-weighted-aggregates-table-v2.csv` | 16 | Table V-2 throughput-weighted summaries and annual throughput estimates |
| `component3-sector-facility-count-ranges-table-v3.csv` | 24 | Table V-3 facility counts across published analyte ranges |

The nine facility-level rows are a selected transcription, not the full set of 130 submissions. Tables V-1 to V-3 are aggregate published evidence. The companion Excel workbook is not in the repository.

## 4. Numerical and structural QA

The existing Component 3 validator checks:
- CSV column counts and row counts;
- absence of malformed extra/missing fields;
- unique ICR_IDs and unique component rows;
- Table V-1 mean values bounded by the reported minimum and maximum;
- Table V-3 facility-count totals for API gravity, sulfur, chlorine, mercury, lead and nickel;
- the expected number of distinct Table V-2 components.

The archive validator adds:
- 15 EPA source-manifest records and exact file existence;
- byte-size and SHA-256 equality for every archived EPA binary;
- PDF, ZIP and ACCDB file signatures/integrity;
- required docket memo IDs and explicit representation of files that remain unavailable.

These checks establish file integrity and internal transcription consistency only. They do not independently certify the underlying EPA laboratory measurements or reproduce the EPA's original QA.

## 5. Scientific suitability for the article

**Useful applications**
- refinery-level process/unit and control context from Component 1, subject to database schema inspection;
- emissions/source inventory context from Component 2;
- feed chemistry and selected physical properties (HHV, density, API gravity and trace analytes) from Component 3;
- selected unit/source-test context from Component 4 memoranda;
- potential facility cross-referencing with other public refinery evidence where identifiers and legal access permit.

**Not supported by this archive**
- complete hot/cold process-stream tables;
- stream-by-stream supply/target temperatures, CP, mass flow and enthalpy;
- exchanger-level duties, areas, U-values, pressure drops or HEN connectivity;
- timestamped process historian or fouling/cleaning series;
- independent measured energy-balance validation.

HHV, density and API gravity must not be used as substitutes for heat capacity, enthalpy or stream duty. BDL/DLL/ADL and source missing values must remain explicit; they must not be converted to zero or imputed from other refineries.

## 6. Acquisition gaps and access boundary

| Item | Status |
|---|---|
| Component 1 non-CBI ACCDB | Archived; read-only schema inventory completed (209 tables / 1,010 fields); database row values not exported or analysed |
| Component 2 public ZIP packages | Archived; not thermal stream data |
| Component 2 all-pollutant ACCDB (569.78 MB) | Not mirrored; exceeds repository single-file policy |
| Component 2 HAP-only ACCDB (220.07 MB) | Not mirrored; exceeds repository single-file policy |
| Component 3 companion Excel workbook | Not mirrored; PDF-derived partial transcription only |
| Component 4 companion summary spreadsheets | Not mirrored; corresponding memo PDFs are archived |
| Facility submissions 0064–0069 | Not mirrored; each item requires public/non-CBI screening |
| Raw historian data | Not part of this public ICR archive |

A draft EPA crosswalk clarification request is stored under `requests/`; it is not represented as sent. Do not access or publish CBI.

## 7. Acceptance decision

| Criterion | Result |
|---|---|
| Official EPA source and component scope documented | PASS |
| Docket item crosswalk maintained | PASS |
| Original public EPA binaries archived | PASS — 15 files |
| SHA-256 and byte-size verification implemented | PASS — dedicated validator |
| PDF/ZIP/ACCDB integrity checks implemented | PASS — dedicated validator |
| Component 3 selected and aggregate transcriptions documented | PASS |
| Component 3 structural/arithmetic QA implemented | PASS |
| Dedicated path-filtered archive GitHub Actions workflow | PASS — run 49936085138 SUCCESS |
| Component 1 read-only schema inventory | PASS — 209 tables, 1,010 fields, 0 inventory errors; no row values exported |\n| Full Component 3 Excel workbook acquired | NOT AVAILABLE |
| Component 4 companion spreadsheets acquired | NOT AVAILABLE |
| Full facility-level non-CBI source submissions screened | NOT COMPLETE |
| Complete stream-level HEN data acquired | NO |
| Raw refinery historian/fouling data acquired | NO |

**Final disposition:** The EPA ICR is accepted as a public supporting source for multi-refinery context and feed chemistry. It is not accepted as a stream-level HEN benchmark or raw historian validation dataset. The absence of thermal stream variables is an evidence boundary, not permission to infer or fabricate them.

## 8. Verified CI execution

Dedicated workflow: `.github/workflows/validate-epa-icr.yml`

- GitHub Actions run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49936085138
- Tested commit: `0d5958d99c306dda103f96d7c6b57028b8fabdab`
- Result: **SUCCESS**
- The run verified all 15 manifest-listed EPA binaries against their exact byte counts and SHA-256 hashes; checked the PDF, ZIP and ACCDB signatures/integrity; checked the docket crosswalk; and ran the Component 3 transcription validator.
- The ACCDB check uses the Microsoft ACE database header (`00 01 00 00` followed by `Standard ACE DB`), not an OLE compound-file signature.

A passing CI run establishes integrity of the committed files and internal transcription checks only. It does not remove the data-availability limits in Sections 5–6.


## 9. Component 1 read-only schema inventory — 17 December 2026

**Result: PASS — schema inventory complete; database record-value analysis not performed.**

- Source: `datasets/raw-public-binaries/EPA/Component-1/non-cbi-component1.accdb`.
- Size: 59,506,688 bytes; SHA-256 `3a0a542b630cab09691b6514e696439e38d476410848d552bbd0cb2542faa171`, matching the acquisition manifest.
- Reader: Jackcess 5.0.4 / Java 17; source opened read-only.
- 209 user tables, 1,010 field definitions, eight Access field types, zero table inventory errors.
- Selected contextual tables include process_units (5,067 rows), process_heaters (3,168), generation_units (1,774), cooling_water_systems (779), cooling_water_system_process_units (2,361), fuel_consumption (59), hydrogen_plant_vents (89), catalytic_cracking_units (115), catalytic_reforming_units (160), delayed_coking_units (75) and facility_information (146).
- Relevant schema fields include process-unit throughput capacity / actual throughput / steam demand; process-heater rated heat-input capacity / average heat-input rate / operating hours / air-preheat temperature; boiler heat-input and steam-generation capacity / steam pressure; cooling-water flow / make-up rates; and facility fuel-consumption categories.
- No obvious dedicated exchanger, hot/cold stream, HEN-connectivity or timestamped historian tables were identified from the schema inventory. These contextual fields do not establish exchanger duty, stream Cp, enthalpy, U-value, pressure drop or fouling behaviour.
- No record values, facility identifiers or sample rows were exported. Table row counts and schema names alone do not certify representativeness, field units, measurement provenance or completeness.
- Generated outputs: `component1-schema/generated/`; scientific-suitability review: `component1-schema/SCIENTIFIC-SUITABILITY-REVIEW.md`.
- Schema workflow: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959125872 — SUCCESS.
- Archive validator rerun: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959101862 — SUCCESS.
- Generated inventory commit: `3b2e0c6318211740244cf587f2924b12340de0d8`.

The dataset is accepted for public refinery facility/unit and energy-context use, alongside the limited Component 3 feed-chemistry transcriptions. It is **not** accepted as a stream-level HEN benchmark or raw historian validation dataset.


## 7. Component 2 ZIP member-level audit — 17 December 2026

Three public ZIP packages were opened read-only and every file member was hashed separately. The original ZIP files remain unchanged.

| Package | ZIP member entries | Files | Directories | File bytes after decompression | Member types |
|---|---:|---:|---:|---:|---|
| Revised all-pollutant inventory | 1 | 1 | 0 | 597,458,944 | 1 ACCDB |
| HEM risk-model inputs | 113 | 104 | 9 | 93,224,448 | 104 XLS |
| Refinery aerial maps | 143 | 143 | 0 | 5,226,933 | 142 KMZ + 1 XLSX |
| **Total** | **257** | **248** | **9** | **695,910,325** | |

Results:
- All 248 file members have a SHA-256 recorded.
- All parent ZIP CRC checks pass.
- No duplicate member names, unsafe member paths, encrypted files or nested archive files were found.
- The all-pollutant ZIP contains one 597.46 MB ACCDB. The separate HAP-only ACCDB (220.07 MB) is a distinct EPA package and is still not mirrored.
- The HEM and refinery-map packages are risk-model/supporting geospatial materials, not thermal stream data.

Machine-readable outputs:
- validation/component2-zip-profile.csv
- validation/component2-zip-member-inventory.csv
- validation/epa-icr-deep-audit-summary.json

The ACCDB member is being prepared for a separate, temporary, read-only schema inventory. It will be extracted only to a CI temporary directory; the uncompressed binary will not be committed as a duplicate and no row values will be exported. A schema-level keyword screen is a discovery aid only, not proof of process measurement or HEN suitability.


## 8. Component 2 all-pollutants ACCDB schema inventory — 17 December 2026

The single ACCDB member inside the public all-pollutants ZIP was extracted only to a temporary CI path and opened with Jackcess 5.0.4 in read-only mode. It was never committed as a duplicate binary and no database row values were exported.

Verified schema:
- One user table: Actual_HAPs+CAPs+Other.
- 350,743 table rows, 66 fields, 13 indexes.
- Four Access types: 50 TEXT, 13 DOUBLE, 2 LONG and 1 BOOLEAN.
- Zero table-metadata read errors.
- Source member size: 597,458,944 bytes; SHA-256 matches the ZIP member inventory.
- Read-only metadata outputs are under component2-schema/generated/.

Fields of potential environmental-source interest include facility/emission-unit/process/release-point identifiers, pollutant codes and descriptions, emissions per year, start/end date, stack height/diameter, exit-gas temperature/velocity/flow rate, fugitive-source dimensions, coordinates and stack/location/data-source default flags.

The schema is not an exchanger or hot/cold stream dataset:
- Exit-gas temperature/velocity/flow rate are stack release-point fields, not process-unit supply/target stream values.
- Emissions_TPY is annual pollutant mass, not heat duty.
- The database schema contains no Cp, enthalpy, exchanger area/U-value, process-stream connectivity or time-series historian fields.
- Actual rows, unit conventions, default-flag distributions and measurement provenance remain unexamined. Therefore these schema names cannot yet be described as measured thermal operating data.

The table name itself carries the emissions context tag. The separate field-name screen is a discovery aid only; field-level names must not be interpreted without source metadata and row-level provenance. See component2-schema/SCIENTIFIC-SUITABILITY-REVIEW.md.


## 10. EPA landing-page attachment reconciliation — 17 December 2026

The current EPA landing page was re-opened and its Component 3, Component 4 and raw-submission sections were checked against the repository archive. EPA lists the Component 3 Excel workbook separately from its memo and lists eight Component 4 summary spreadsheets paired with eight memo PDFs. The repository has the memo PDFs but not the companion spreadsheet attachments. EPA directs users to docket documents 0064–0069 for individual facility submissions; those attachments have not been screened and archived as a complete public/non-CBI set. The two standalone Component 2 ACCDB databases also remain unmirrored.

This is an asset-completeness finding, not a failed binary-integrity test. The 15 archived files remain the verified archive subset. The Component 3 workbook and Component 4 sheets must be obtained and hashed individually; the shared docket URL does not establish that the attachment itself was downloaded. Do not include CBI material.

The full attachment-level crosswalk and scientific disposition are in EPA-DOCKET-ITEM-CROSSWALK.csv and EPA-PUBLIC-ASSET-AND-ACCESS-AUDIT-2026-12-17.md.
