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
- Component binaries have **not** been downloaded into this repository in the current acquisition pass.
- The docket document endpoint was listed by EPA, but direct binary acquisition was not completed.
- The repository therefore contains the source register, not copies of the ACCDB/ZIP/XLSX files.
- If the files are later obtained, preserve the original binary, record the exact URL/revision/date/size and checksum, then create a separately documented extraction/analysis copy. Never edit the original file in place.

## Relevance and boundaries
This is a valuable multi-refinery supporting source for process and emissions context, but it is not a replacement for Preem's 212/full-site stream tables, Rijeka's historian series or a plant-specific HEN dataset. EPA's public non-CBI release is not permission to infer or publish protected facility-level values.

## Contact
EPA page lists Brenda Shine for questions about the petroleum-refining sector: shine.brenda@epa.gov, +1 919-541-3608. The request draft for data-field/crosswalk clarification is requests/04_EPA_REFINERY_ICR_CROSSWALK_REQUEST.md.


## Component 3 table extraction (15 December 2026)
The official EPA technical memorandum in docket document 0078 was reviewed. It describes the five-tab Excel workbook, 130 submissions, 30 CBI claims aggregated so they cannot be traced to an individual refiner, and EPA's BDL/DLL/ADL conventions. A selected nine-record join of the publicly printed non-CBI facility-average Tables IV-1A and IV-1B has been transcribed to processed/component3-feed-chemistry-selected-9-records.csv. See COMPONENT-3-EXTRACTION-NOTES.md for the source, QC warnings and limitations. The full Excel workbook remains unmirrored; this extract is partial and is not the complete Component 3 dataset.
