# EPA 2011 Petroleum Refinery ICR — public asset and access-boundary audit

**Audit date:** 2026-12-17  
**Repository:** `Japharzadeh/Refinery-heat-integration`  
**Scope:** Reconcile the current EPA landing page, the docket-item crosswalk, the committed binary manifest, and the scientific suitability of each public ICR component.  
**Disposition:** PUBLIC-ASSET INVENTORY RECONCILED; SOME COMPANION WORKBOOKS AND FACILITY SUBMISSIONS NOT ARCHIVED; NOT A STREAM-LEVEL HEN DATASET; NOT RAW HISTORIAN.

## 1. Primary-source verification

The current EPA landing page, *Comprehensive Data Collected from the Petroleum Refining Sector*, was opened on 2026-12-17. It states that the ICR was sent to U.S. petroleum-refining facilities in 2011 and had four components: process/control questionnaire, emissions inventory, distillation-feed sampling/analysis, and source testing for 88 selected emission sources. EPA makes non-CBI materials public and explicitly excludes material designated CBI from public access.

Official source: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector

The landing page lists:
- Component 1: non-confidential compiled ACCDB and its compilation memorandum.
- Component 2: revised all-pollutant ZIP and ACCDB, a separate HAP-only ACCDB, HEM input ZIP, aerial-map ZIP, and data-quality memorandum.
- Component 3: a non-CBI distillation-feed Excel workbook and a separate summary memorandum.
- Component 4: eight unit/source-specific memo-and-summary-spreadsheet pairs (FCC, delayed coker, catalytic reformer, hydrogen plant, sulfur recovery, cooling water, fuel gas, wastewater).
- Raw facility submissions: docket documents 0064–0069, organized by Facility ICR ID.

The EPA landing page was last updated 2026-09-21 according to its page metadata at the time of this audit.

## 2. Archive reconciliation

The repository's committed EPA acquisition manifest and dataset dossier identify 15 original binaries:
- 1 Component 1 non-CBI ACCDB;
- 3 Component 2 ZIP packages;
- 11 public docket memorandum PDFs (0074, 0076, 0078–0086).

The existing archive validator checks the 15 manifest-listed files for byte count, SHA-256, file signatures and ZIP integrity. The prior successful archive CI runs establish integrity of those committed files and the documented internal transcription checks; they do not establish completeness of all EPA-listed attachments.

### EPA-listed public assets not currently mirrored

| Asset | EPA listing | Current repository status | Scientific role / decision |
|---|---|---|---|
| Component 3 non-CBI Excel workbook | Explicitly listed beside docket item 0078 | Not mirrored; only selected 9 facility rows and aggregate Tables V-1 to V-3 transcribed from the memo PDF | Highest-value outstanding EPA workbook for feed chemistry; still not Cp, enthalpy, exchanger or historian data |
| FCC Component 4 summary spreadsheet | Listed with item 0086 | Memo PDF mirrored; companion spreadsheet not mirrored | Source-test/emissions context only |
| Delayed Coker Component 4 summary spreadsheet | Listed with item 0085 | Memo PDF mirrored; companion spreadsheet not mirrored | Source-test/emissions context only |
| Catalytic Reformer Component 4 summary spreadsheet | Listed with item 0084 | Memo PDF mirrored; companion spreadsheet not mirrored | Source-test/emissions context only |
| Hydrogen Plant Component 4 summary spreadsheet | Listed with item 0079 | Memo PDF mirrored; companion spreadsheet not mirrored | Source-test/emissions context only |
| Sulfur Recovery Component 4 summary spreadsheet | Listed with item 0080 | Memo PDF mirrored; companion spreadsheet not mirrored | Source-test/emissions context only |
| Cooling Water Component 4 summary spreadsheet | Listed with item 0083 | Memo PDF mirrored; companion spreadsheet not mirrored | Source-test/emissions context only |
| Fuel Gas Component 4 summary spreadsheet | Listed with item 0081 | Memo PDF mirrored; companion spreadsheet not mirrored | Source-test/emissions context only |
| Wastewater Component 4 summary spreadsheet | Listed with item 0082 | Memo PDF mirrored; companion spreadsheet not mirrored | Source-test/emissions context only |
| Component 2 all-pollutant ACCDB (569.78 MB) | Explicitly listed | Not mirrored; corresponding public ZIP is mirrored | Emissions database, not process heat data; size exceeds current repository single-file policy |
| Component 2 HAP-only ACCDB (220.07 MB) | Explicitly listed | Not mirrored; distinct scope from all-pollutant database | Emissions/risk-model context, not process heat data; size exceeds current repository single-file policy |
| Facility-level raw submissions, docket 0064–0069 | EPA explicitly identifies these docket items as individual facility submissions | Not screened and archived as a complete set | Must be reviewed item-by-item for public/non-CBI status; do not download, expose or reconstruct CBI |

**Important docket-link nuance:** The EPA landing page links each memo and its companion spreadsheet to the same docket item URL. A docket item can contain multiple attachments. The fact that the memo PDF is mirrored does not prove that the spreadsheet attachment is mirrored. The companion files must be verified at the attachment level, not inferred from the docket document ID.

## 3. Component-specific scientific audit

### Component 1 — process/control questionnaire
The public non-CBI ACCDB is archived. A read-only schema inventory identified 209 user tables and 1,010 field definitions. The inventory includes unit throughput/steam-demand context, heater heat-input and operating-hour fields, boiler/steam context and cooling-water flow/make-up fields. No dedicated exchanger, hot/cold stream, HEN-connectivity or timestamped historian tables were identified in the schema inventory. No database record values were exported in the existing review. This is facility/unit context, not an exchanger-level thermal dataset.

### Component 2 — emissions inventory
The three public ZIP packages are archived and their 248 file members were hashed and ZIP-CRC checked. The all-pollutant ZIP contains one large ACCDB member; the HEM archive contains 104 XLS files; the map archive contains 142 KMZ files and one XLSX. A read-only schema inventory of the all-pollutant ACCDB reported one table, 350,743 rows and 66 fields. The two standalone ACCDBs listed by EPA are not mirrored. Emissions and risk-model inputs do not supply HEN stream enthalpy, exchanger duty, U, pressure drop or fouling histories.

### Component 3 — distillation-feed sampling
The memo PDF is archived. It describes 130 facility submissions, five workbook tabs, and 30 submissions with CBI claims; protected facility-specific values are not to be reconstructed. The repository has a selected 9-record non-CBI facility-average transcription and aggregate Tables V-1, V-2 and V-3. The full public non-CBI workbook remains outstanding. EPA states that some values had not completed all quality checks. BDL, DLL, ADL and missing states must be preserved; HHV, density and API gravity are not substitutes for Cp, enthalpy or process-stream duty.

### Component 4 — selected source testing
All eight memo PDFs are archived, but the eight paired summary spreadsheets are not. These attachments may add source-test operating/emissions detail for selected equipment. They are not automatically process-stream or heat-exchanger datasets. Their value for this research is contextual unless an attachment explicitly contains a traceable thermal variable and its measurement basis.

### Facility submissions 0064–0069
EPA says these contain individual facility submissions organized by Facility ICR ID. They are not a single consolidated database. Every attachment requires public/non-CBI screening, source/identity mapping, and legal/provenance review before acquisition. Do not treat the docket range as blanket authorization to mirror every attachment. CBI material is excluded.

## 4. Corrected acquisition priorities

1. **Component 3 Excel workbook:** verify the actual attachment under docket 0078, then preserve the original bytes, record URL, attachment ID, size, date and SHA-256; extract to a separate normalized copy. Keep all EPA qualifiers and comments.
2. **Component 4 spreadsheets:** inspect all eight docket attachment lists; retrieve only the public non-CBI companion spreadsheets, one by one, and record their own attachment IDs and checksums. Do not infer the attachment from the memo PDF.
3. **Facility submissions 0064–0069:** enumerate docket attachments and screen each for CBI/public status before any download. Prioritize only submissions whose metadata indicates relevant process/utility information; do not assume they contain historian time series.
4. **Large Component 2 ACCDB files:** do not duplicate the already archived all-pollutant ZIP without a clear need. If row-level analysis is justified, use a reproducible external/read-only workflow or Git LFS policy and preserve the original hash; the HAP-only database remains a separate scope.
5. **Component 1 record-level analysis:** only if the question requires facility/unit context; perform a privacy-aware, read-only, non-CBI analysis and document field units, nulls and respondent coverage before exporting derived aggregates.

## 5. Acceptance and closure criteria

The EPA source audit can be considered closed for the public asset inventory when:
- every EPA-listed public file has a row in the crosswalk;
- each row has a verified attachment-level status (archived, unavailable, access-gated, or not relevant);
- every archived binary has original URL, byte count and SHA-256;
- companion spreadsheet attachments are not confused with memo PDFs;
- CBI exclusions and public/non-CBI boundaries are explicit;
- scientific suitability is recorded separately from file-integrity status.

The ICR may be closed as a **public refinery context and feed-chemistry evidence source** after this inventory is reconciled. It must remain excluded from counts of raw refinery Historian datasets and independent thermal/fouling validation sets.

## 6. Explicit unresolved items

- Component 3 Excel attachment not acquired.
- Eight Component 4 companion spreadsheet attachments not acquired.
- Facility submissions 0064–0069 not screened and acquired as a complete public/non-CBI set.
- Two standalone Component 2 ACCDBs not mirrored.
- Component 1 database row values not analysed in the current schema-only audit.
- No raw refinery Historian, exchanger-level HEN, or fouling/cleaning time series is supplied by this EPA ICR package.

No unavailable values, attachment identifiers, file checksums or CBI data are inferred in this report.
