# US EPA 2011 Petroleum Refinery Information Collection Request (ICR)

## Official source and scope

U.S. Environmental Protection Agency, Comprehensive Data Collected from the Petroleum Refining Sector:

https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector

The 2011 ICR collected:
1. Facility questionnaire on processing characteristics and controls (Component 1).
2. Emissions inventories (Component 2).
3. Distillation-feed sampling and analysis (Component 3).
4. Selected emission-source testing memoranda and supporting spreadsheets (Component 4).

The EPA provides non-confidential public compilations. Some facility submissions were designated confidential business information (CBI); this repository does not include, infer, or attempt to reconstruct CBI.

## Verified public binaries already archived

The immutable original files are stored under datasets/raw-public-binaries/EPA/ and listed in datasets/raw-public-binaries/ACQUISITION-MANIFEST.csv.

| Component | Archived files | Count | Notes |
|---|---|---:|---|
| 1 — questionnaire/database | Non-CBI Access database | 1 | Schema reviewed read-only; no row values exported |
| 2 — emissions / supporting data | All-pollutant ZIP, HEM inputs ZIP, refinery aerial maps ZIP | 3 | ZIP members inventoried and hashed by the EPA validator |
| Docket memoranda | PDFs 0074, 0076, 0078–0086 | 11 | Public Component 1–4 memoranda |
| **Total** | | **15** | Original bytes and manifest SHA-256 verified |

The original Component 1 database is 59,506,688 bytes; SHA-256 3a0a542b630cab09691b6514e696439e38d476410848d552bbd0cb2542faa171.

The three archived Component 2 ZIP packages are:
- Revised non-CBI all-pollutant inventory (one embedded 597,458,944-byte ACCDB member).
- HEM risk-model input files (104 XLS members).
- Refinery aerial-map package (142 KMZ members and one XLSX).

Across the packages there are 248 file members, plus 9 directory entries, and 695,910,325 uncompressed file bytes. All member SHA-256 values are recorded; ZIP CRC passed, with no duplicate/unsafe paths, encrypted members or nested archives. The all-pollutant ACCDB has a temporary read-only schema inventory: one table, 350,743 rows, 66 fields, 13 indexes. No database row values were exported and the uncompressed binary is not committed. Inventory files are under datasets/EPA-2011-Refinery-ICR/validation/; the schema outputs are under component2-schema/generated/.

## Component 1 — facility and process-unit context

A reproducible read-only schema inventory of the public non-CBI ACCDB completed:
- 209 user tables and 1,010 field definitions.
- Eight Access field types; zero table inventory errors.
- Relevant context includes process-unit throughput/steam demand, heater heat-input and air-preheat parameters, boiler steam capacity/pressure, cooling-water flow/make-up, refinery unit descriptors and facility fuel consumption.
- No raw database row values or facility-level sample records were exported.
- No dedicated hot/cold HEN stream, exchanger-connectivity or timestamped historian tables were identified from the schema inventory.

Generated inventory: component1-schema/generated/. Interpretation: component1-schema/SCIENTIFIC-SUITABILITY-REVIEW.md.

**Disposition:** useful as public refinery/facility/unit/energy-system context. It is not a stream-level HEN dataset or a raw historian source.

## Component 3 — distillation-feed chemistry

Primary source: Bouchard (2012), Summary of Distillation Feed Composition Analysis, EPA docket EPA-HQ-OAR-2010-0682-0078, 30 March 2012.

The memorandum describes 130 facility submissions and five workbook tabs. Thirty submissions claimed CBI; protected facility-specific values are not reproduced. EPA documents BDL, DLL and ADL qualifiers and notes that quality assurance was still in progress at the time.

Archived public transcriptions:
- processed/component3-feed-chemistry-selected-9-records.csv: nine selected public non-CBI facility-average examples, joined by printed ICR_ID from Tables IV-1A and IV-1B.
- processed/component3-sector-aggregates-table-v1.csv: Table V-1 equal-weight facility averages.
- processed/component3-sector-throughput-weighted-aggregates-table-v2.csv: Table V-2 throughput-weighted values and annual throughput estimates.
- processed/component3-sector-facility-count-ranges-table-v3.csv: Table V-3 facility counts across published analyte ranges.

These are PDF-derived partial transcriptions, not the complete Component 3 source workbook or all 130 facility submissions. The original workbook remains unmirrored. BDL/DLL/ADL and printed missing-value conditions are retained; BDL and DLL must not be changed to zero. HHV, density and API gravity are not substitutes for stream Cp, enthalpy or heat duty.

See COMPONENT-3-EXTRACTION-NOTES.md and COMPONENT-3-PUBLIC-AGGREGATES.md.

## Component 4 — selected source-test memoranda

The 11 archived PDFs include:
- FCC (0086), delayed coker (0085), catalytic reformer (0084).
- Hydrogen plant (0079), sulfur recovery (0080), fuel gas (0081), wastewater (0082), cooling water (0083).
- Component 1 and Component 2 overview/quality memoranda (0074 and 0076), plus Component 3 feed-analysis memorandum (0078).

The separate Component 4 companion summary spreadsheets are not mirrored. Emission-source test conditions and pollutant data are not an exchanger stream inventory.

## Explicitly not archived / access boundary

| Item | Status |
|---|---|
| Component 1 non-CBI ACCDB | Archived; schema-only review complete |
| Three Component 2 public ZIP packages | Archived; member inventory and hashes validated |
| Eleven linked docket memorandum PDFs | Archived unchanged |
| Component 3 companion Excel workbook | Not mirrored; partial PDF transcription only |
| Component 4 companion summary spreadsheets | Not mirrored; memo PDFs are archived |
| Component 2 all-pollutant ACCDB (569.78 MB) | Not mirrored; exceeds the repository single-file policy |
| Component 2 HAP-only ACCDB (220.07 MB) | Not mirrored; distinct scope and exceeds repository single-file policy |
| Facility submissions 0064–0069 | Not mirrored as a set; each individual item requires public/non-CBI screening |
| Raw refinery Historian / fouling time series | Not part of this public ICR package |

No CBI values are present or reconstructed. No emails or third-party access requests have been sent; the crosswalk clarification request remains a draft under requests/.

## Suitability for refinery heat-integration research

Useful for refinery facility/unit mapping, process configuration context, feed chemistry, emissions/source inventory and some control/utility context.

Not sufficient for:
- complete hot/cold process-stream tables;
- exchanger-level duties, areas, U-values, pressure drops or HEN connectivity;
- timestamped process historian or fouling/cleaning histories;
- independent measured energy-balance validation.

The ICR is therefore accepted as a **public multi-refinery context and feed-chemistry source**, not as a stream-level HEN benchmark or raw refinery Historian dataset.

## Reproducible QA

- Dataset QA and acceptance report: QA-REPORT.md.
- Exact public docket crosswalk: EPA-DOCKET-ITEM-CROSSWALK.csv.
- Binary manifest: datasets/raw-public-binaries/ACQUISITION-MANIFEST.csv.
- Validator: validate_epa_icr_archive.py.
- CI: .github/workflows/validate-epa-icr.yml.

The CI checks original manifest byte counts and SHA-256, PDF/ZIP/ACCDB signatures, ZIP CRC and member inventory, Component 1 schema output consistency, the docket crosswalk and Component 3 transcription arithmetic. These checks establish file integrity and internal transcription consistency only; they do not certify EPA laboratory measurements or establish missing stream-level thermal evidence.


## EPA public-asset reconciliation — 17 December 2026

The current EPA landing page was rechecked against the committed manifest and docket crosswalk. It explicitly lists the Component 3 non-CBI Excel workbook and eight separate Component 4 companion summary spreadsheets, in addition to the memo PDFs. The PDFs are archived, but the companion spreadsheets and Component 3 workbook are not. EPA also directs users to individual facility submissions in docket documents 0064–0069; these have not been screened and archived as a complete public/non-CBI set. Two standalone Component 2 ACCDB files remain unmirrored. See [EPA public asset and access-boundary audit](EPA-PUBLIC-ASSET-AND-ACCESS-AUDIT-2026-12-17.md) and the expanded [docket crosswalk](EPA-DOCKET-ITEM-CROSSWALK.csv).

**Scientific disposition unchanged:** these materials provide facility/unit, emissions/source-test and feed-chemistry context. They do not provide a complete exchanger-level HEN or raw fouling/Historian time series. CBI material is excluded.
