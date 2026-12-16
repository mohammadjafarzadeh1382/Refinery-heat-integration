# EPA Component 3 — additional public aggregate tables

## Primary source
Andrew Bouchard, U.S. EPA, *Summary of Distillation Feed Composition Analysis*, memorandum dated 30 March 2012, docket item EPA-HQ-OAR-2010-0682-0078.

- Official memorandum: https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0078/content.pdf
- Official EPA ICR landing page: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector
- EPA landing page checked: 15 December 2026.

## Files in this folder
- `processed/component3-feed-chemistry-selected-9-records.csv`: nine selected facility-average examples paired by ICR_ID from published Tables IV-1A and IV-1B. The values were cross-checked against the published memo.
- `processed/component3-sector-aggregates-table-v1.csv`: direct transcription of Table V-1 (equal-weight facility-average mean, median, minimum and maximum).
- `processed/component3-sector-throughput-weighted-aggregates-table-v2.csv`: direct transcription of Table V-2 (throughput-weighted values and estimated sector throughput).
- `processed/component3-sector-facility-count-ranges-table-v3.csv`: direct transcription of Table V-3 (facility counts by reported analyte ranges).

## Interpretation
These are distillation-feed chemistry and physical-property data, not process-stream data for heat-integration synthesis. They do not contain individual exchanger inlet/outlet conditions, stream pressure, full stream composition, Cp(T), enthalpy, flow histories, exchanger duties or HEN connectivity.

EPA states that the facility-average tables summarize non-CBI submissions. The memorandum reports 130 facility submissions overall; individual analyte counts in Table V-3 are lower because some facilities did not report numeric results or reported BDL without a numeric limit. Table V-2 uses throughput weighting and reports assumed annual sector throughput based on the stated 2010 operating-year basis. The chlorine result carries an EPA warning that combining samples collected before and after the desalter may have introduced error.

## Data-quality rules
- Preserve BDL, DLL, ADL and the original `#DIV/0!` values as source states; never convert them to zero.
- EPA says some facility submissions were corrected during follow-up, and further quality assurance was still in progress at the memorandum date. These are source-reported screening data, not final certified laboratory results.
- The combined CBI/non-CBI spreadsheet is not public. No CBI facility-level rows are present in these files.
- Do not use HHV, density or API gravity to infer Cp or enthalpy without a separate justified thermodynamic model and composition/basis data.

## Full public EPA files
The official landing page lists non-CBI Component 1, Component 2, Component 3 and Component 4 files. It also says facility-submitted raw source files for Components 1–4 are available through Regulations.gov docket documents 0064–0069. Those original Access/Excel/ZIP files have not been mirrored in this repository; URLs and status are kept in `COMPONENT-REGISTER.md` and `../../literature/SOURCE-BINARY-DOWNLOAD-INDEX.csv`.

## Citation
Bouchard, A. (2012). *Summary of Distillation Feed Composition Analysis*. U.S. Environmental Protection Agency, EPA-HQ-OAR-2010-0682-0078, 30 March 2012.

The full public-file acquisition route is indexed in `EPA-DOCKET-ITEM-CROSSWALK.csv`, including exact Component 1, 2 and 4 docket item IDs. The index does not claim that the original binaries were downloaded.


## Archive-state correction — 17 December 2026

The earlier “Full public EPA files” paragraph is superseded with respect to the Component 1 and Component 2 binaries and the eleven linked docket memorandum PDFs: these 15 original EPA files are now confirmed in the GitHub tree and acquisition manifest. The Component 3 companion Excel workbook remains unmirrored, as do the separate Component 4 summary spreadsheets and two oversized Component 2 ACCDB files. The transcribed aggregate tables remain based on the published memorandum, not the unavailable workbook.
