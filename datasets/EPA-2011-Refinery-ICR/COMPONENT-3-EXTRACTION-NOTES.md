# EPA Component 3 – public distillation-feed extract and interpretation

## Primary public source
- EPA Technical Memorandum, Summary of Distillation Feed Composition Analysis, Andrew Bouchard, 30 March 2012.
- Official docket PDF: https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0078/content.pdf
- Docket: EPA-HQ-OAR-2010-0682, document 0078.
- Official component overview: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector

## What the EPA memo verifies
Component 3 requested triplicate distillation-feed samples and analyses for mercury, chlorine, sulfur, antimony, arsenic, beryllium, cadmium, chromium, cobalt, lead, manganese, nickel and selenium, plus higher heating value, density and API gravity. Samples could be collected before or after the desalter. EPA reports 130 facility submissions; 30 submissions claimed CBI, and those values are present only in a non-identifiable aggregate.

The companion Excel workbook is described as five worksheets:
1. Non-CBI Raw Data
2. Non-CBI Facility Avgs (No Sort)
3. Facility Info
4. Non-CBI Facility Avgs (Sort)
5. Aggregate CBI and Non-CBI Data

EPA calls tabs 3–5 the most useful for analysis. The memo warns that the data had not yet completed all quality checks. It also documents below-detection-limit categories:
- BDL: all facility samples below detection limit.
- DLL: a mixture of above- and below-detection-limit samples.
- ADL: all samples above detection limit.

Where all samples for an analyte were BDL, EPA assigned half the average BDL threshold. Some facility/analyte combinations have no numeric result and appear as #DIV/0!. These are source limitations, not missing values to be silently replaced.

## Extracted data
The file processed/component3-feed-chemistry-selected-9-records.csv contains nine facility-average rows transcribed from the paired published tables IV-1A and IV-1B in the EPA memorandum. The two tables were joined on the printed ICR_ID. Original units and detection-limit qualifiers are retained. The CSV is a selected 9-record transcription, not the complete Component 3 workbook or all 130 facility submissions.

The nine examples demonstrate that the public material contains useful feed-level properties and trace-element analysis. These include HHV, density, API gravity, Hg, Cl, S, Sb, As, Be, Cd, Cr, Co, Pb, Mn, Ni and Se. They do not provide per-stream Cp(T), enthalpy, process pressure, stream flow, exchanger duty, U-value, or time-resolved fouling observations. Feed chemistry is therefore supporting context for refining properties, not a substitute for stream-level thermal data.

## Transcription and QC rules
- Values are transcribed as printed in the EPA memo tables; no facility identity is inferred from ICR_ID.
- ICR_ID is preserved exactly as the public pseudonymous/facility-submission identifier in the source.
- Detection-limit qualifiers are retained in separate columns from the numerical values.
- No CBI-specific value is included. Only the public non-CBI facility averages in Tables IV-1A and IV-1B are used.
- EPA warns that its facility-average calculations and quality checks were not final. Treat these values as source-reported screening data, not certified laboratory truth.
- Do not interpret BDL or DLL as zero.
- Do not impute values from other refineries or derive Cp from HHV/density/API gravity.

## Remaining EPA acquisition work
The original public Component 1 non-CBI ACCDB, three Component 2 ZIP packages and eleven docket memorandum PDFs are archived unchanged under datasets/raw-public-binaries/EPA/. Their byte sizes, SHA-256 values and file integrity are checked by validate_epa_icr_archive.py. The Component 3 companion Excel workbook is still not mirrored; this table extract is from the public PDF memorandum, not a complete workbook extraction. Use COMPONENT-REGISTER.md and EPA-DOCKET-ITEM-CROSSWALK.csv for the current archive boundary.

## Citation
Bouchard, A. (2012). Summary of Distillation Feed Composition Analysis. U.S. Environmental Protection Agency, EPA-HQ-OAR-2010-0682-0078, 30 March 2012.

## Additional verified public aggregates (15 December 2026)
The nine facility-level examples in the selected CSV were checked against the corresponding printed ICR_ID rows in Tables IV-1A and IV-1B of the official PDF. Three further CSVs now hold direct transcriptions of the non-CBI sector summaries:
- Table V-1: unweighted facility-average mean, median, minimum and maximum for 16 feed components.
- Table V-2: throughput-weighted values and estimated sectorwide annual throughput for 13 analytes, plus HHV, density and API gravity in their own units.
- Table V-3: facility counts in published analyte ranges for API gravity, sulfur, chlorine, mercury, lead and nickel.

See `COMPONENT-3-PUBLIC-AGGREGATES.md` for interpretation and limitations. The values in these tables are not refinery process-stream Cp, pressure, composition, enthalpy or historian records.


## Archive-state correction — 17 December 2026

The earlier “Remaining EPA acquisition work” paragraph above is superseded for the original public binary packages and memorandum PDFs: the current GitHub tree and `datasets/raw-public-binaries/ACQUISITION-MANIFEST.csv` confirm that the Component 1 non-CBI ACCDB, three Component 2 ZIP packages and all eleven linked docket memorandum PDFs are committed unchanged. The Component 3 companion Excel workbook is still not mirrored. The nine facility rows and Tables V-1 to V-3 remain PDF-derived transcriptions, not a complete workbook extraction. A dedicated archive integrity validator and CI workflow now cover the committed files.
