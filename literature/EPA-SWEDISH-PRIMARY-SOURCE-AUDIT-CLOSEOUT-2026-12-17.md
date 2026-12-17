# EPA 2011 ICR and Swedish refinery 2020 — primary-source audit closeout

Audit date: 2026-12-17  
Branch: main  
Disposition: AVAILABLE-SOURCE REVIEW CLOSED; EPA ATTACHMENT ARCHIVE INCOMPLETE; SWEDISH AGGREGATE QA CLOSED; 212-ROW STREAM TABLE NOT PUBLICLY AVAILABLE.

## Executive result

The review of primary-source material actually present and publicly readable is complete. This does not mean every EPA-listed attachment or the Swedish 212-row stream workbook has been obtained.

| Source | Available-source review | Missing source material | Accepted use |
|---|---|---|---|
| EPA 2011 ICR | Closed for archived binaries, docket memoranda, schemas, archive checks and published Component 3 transcriptions | Component 3 workbook; eight Component 4 spreadsheets; two standalone Component 2 ACCDBs; facility submissions 0064–0069 not screened as a complete attachment set | Facility/unit/emissions/feed-chemistry context only |
| Swedish refinery 2020 | Closed for full published article/PDF, Table 1 transcription, aggregate totals, utility metadata and arithmetic checks | Complete 212-row stream table / underlying 2008 workbook | Aggregate site-wide energy targeting only |

## 1. EPA 2011 Petroleum Refinery ICR

### Official scope and confidentiality
The current EPA landing page states that the ICR was issued on 1 April 2011 and had four components: process/control questionnaire, emissions inventory, distillation-feed sampling/analysis, and source testing for 88 selected emission sources. EPA publishes non-CBI material and keeps CBI material outside public access. EPA identifies docket documents 0064–0069 as individual facility submissions; these are not treated as a blanket public download set.

Primary source: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector

### Component 1 — public non-CBI ACCDB
The archived database was inspected read-only. File size: 59,506,688 bytes. SHA-256: 3a0a542b630cab09691b6514e696439e38d476410848d552bbd0cb2542faa171. Inventory: 209 user tables, 1,010 field definitions, eight Access field types, zero table-inventory errors. Schema fields include process-unit throughput/steam demand, heater heat-input and operating hours, boiler/steam generation, cooling-water flow and facility fuel consumption.

No dedicated exchanger, hot/cold stream, HEN-connectivity or timestamped historian tables were identified. No record values were exported in the existing schema review. Accepted as facility/unit/energy context only; not suitable for stream-level duty reconstruction, U/fouling analysis or independent thermal validation.

Detailed evidence: datasets/EPA-2011-Refinery-ICR/component1-schema/SCIENTIFIC-SUITABILITY-REVIEW.md and component1-schema/generated/.

### Component 2 — emissions inventory
Three public ZIP packages are archived: all-pollutant inventory, HEM inputs and refinery aerial maps. Their member audit records 248 files, 9 directory entries and 695,910,325 uncompressed file bytes; member hashes and ZIP CRC checks are recorded. The all-pollutant ZIP contains one 597,458,944-byte ACCDB member. Its read-only schema inventory found one user table, 350,743 rows, 66 fields and 13 indexes.

The fields describe emissions, release points, stack conditions, facility/source identifiers and defaults. Exit-gas temperature/flow are stack-release fields, not hot/cold process-stream measurements. Annual emissions are not heat duties. The schema does not provide Cp, enthalpy, exchanger area/U, HEN connectivity or historian trajectories. No row values were exported or used in the existing review.

Two standalone EPA-listed databases remain unmirrored: the 569.78 MB all-pollutant ACCDB and the distinct 220.07 MB HAP-only ACCDB. The archived all-pollutant ZIP does not mean the separate HAP-only file has been acquired.

Detailed evidence: component2-schema/SCIENTIFIC-SUITABILITY-REVIEW.md, component2-schema/generated/ and validation/component2-zip-member-inventory.csv.

### Component 3 — distillation-feed chemistry
The primary EPA memorandum (Andrew Bouchard, 30 March 2012; docket 0078) and official landing-page description were reviewed. The memo describes 130 facility submissions, five workbook tabs and 30 CBI claims; CBI results were aggregated to avoid identifying facilities. Requested measurements include trace elements, higher heating value, density and API gravity. It documents BDL/DLL/ADL states, half-threshold handling for some all-BDL results, and #DIV/0! outcomes where numeric values were unavailable. EPA cautions that some data had not completed all quality checks.

The repository contains nine selected public non-CBI facility-average rows transcribed from Tables IV-1A/IV-1B and aggregate transcriptions of Tables V-1, V-2 and V-3. The original five-tab Excel workbook remains unmirrored. These extracts are not the complete 130-submission workbook. Do not treat BDL as zero, infer CBI values, derive Cp from HHV/density/API gravity, or claim that these data provide process-stream enthalpy, pressure, flow, exchanger duty or time series.

Primary source: https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0078/content.pdf  
Repository evidence: COMPONENT-3-EXTRACTION-NOTES.md, COMPONENT-3-PUBLIC-AGGREGATES.md and processed/component3-*.csv.

### Component 4 — source-test memoranda and spreadsheets
Eight public memorandum PDFs are archived for FCC, delayed coker, catalytic reformer, hydrogen plant, sulfur recovery, cooling water, fuel gas and wastewater. EPA separately lists a companion summary spreadsheet for each. The memo PDF being present under a docket item does not establish that its spreadsheet attachment was downloaded.

All eight companion spreadsheets remain unmirrored; attachment-level IDs, sizes and hashes have not been verified. Their expected role is selected emissions/source-test context. They are not presumed to contain process-stream HEN data.

### Facility submissions and EPA disposition
EPA identifies facility submissions under docket documents 0064–0069. The full attachment set has not been screened file-by-file for non-CBI status, identity, scope and reuse conditions. Only verified public non-CBI files may be considered.

The committed EPA archive contains 15 binaries: one Component 1 ACCDB, three Component 2 ZIPs and eleven docket memorandum PDFs (0074, 0076 and 0078–0086). Integrity evidence applies to this archived subset, not completeness of all EPA-listed public attachments.

EPA closeout: review of available archived primary-source evidence is closed. Acquisition remains open for the Component 3 workbook, eight Component 4 spreadsheets, two standalone Component 2 ACCDBs and screened public facility attachments. EPA is ancillary refinery/unit/emissions/feed-chemistry context; it is not a stream-level HEN dataset or raw Historian validation set.

## 2. Swedish refinery site-wide heat integration case (2020)

### Primary source and boundary
Svensson, Morandin, Harvey and Papadokonstantakis (2020), Energies, 13(4), 958, DOI https://doi.org/10.3390/en13040958. The full article PDF is archived at datasets/raw-public-binaries/Papers/Swedish-refinery-2020/516933_Fulltext.pdf. The refinery is anonymous, located on Sweden's west coast, with reported crude-processing capacity of 11.4 million tonnes/year, 16 process units and seven process areas.

The paper states that temperatures and heat loads for most refinery heat exchangers were collected in 2008 with process engineers. It identifies 90 cold and 122 hot streams, 212 total. The article does not publish the complete 212-row stream table as a machine-readable supplement in the accessible paper. No row-level values were fabricated or reverse-engineered from totals.

### Published aggregate data and arithmetic checks

| Quantity | Published value |
|---|---:|
| Cold-stream heat demand | 1,226 MW |
| Hot-stream cooling demand | 1,372 MW |
| Furnace heat supplied to process | 409 MW |
| Process heat supplied by steam network | 167 MW |
| Direct process-to-process heat recovery | 650 MW |
| HP steam from utility boilers | 25 MW |
| Current total hot utility | 434 MW |

Reconciliation:
1. 1,226 - 409 = 817 MW of process heat supplied by recovery and steam.
2. 650 + 167 = 817 MW, matching that remainder.
3. 409 + 25 = 434 MW, matching current total hot utility.
4. 1,372 - 1,226 = 146 MW is a difference between the separately summed hot- and cold-stream inventories. Without the full stream and utility/exchanger mapping it is not a closed-network energy-balance residual.

The five checks are preserved in validation/aggregate-reconciliation.csv; arithmetic/count checks pass and the 146 MW difference is correctly marked diagnostic-only.

### Targeting scenarios and steam-system metadata
The Table 1 transcription contains 28 scenario rows across seven process-to-process aggregation cases and four Delta-T-min values (0, 10, 20 and 30 C). Unrestricted site-wide hot-utility targets are 116, 162, 194 and 224 MW. These are optimization outputs, not measured operating values or individual stream observations.

The utility metadata records HP/IP/MP/LP header pressures of 40, 22.4, 11.6 and 4.6 bar(a). Turbine-admission superheat is reported for HP (390 C) and IP (300 C); separate MP/LP superheat values are not reported and remain blank. The model uses a linear-programming calculation framework implemented in MATLAB R2019b and explores 97 optimization problems. Stream data are model inputs; scenario targets are model results.

### Preem lineage and independence risk
The 2020 paper cites both the 2013 Pinch Analysis at Preem LYR report and the 2014 Part II modifications report. The 2014 report describes Part I source screenshots dated 23 April 2010 and publishes a 31-row subset (19 ICR 810 and 12 MHC 240 rows). The 2020 paper states that most of its 212 stream temperatures/loads were collected in 2008. The refinery/source family is linked, but the public evidence does not establish exact row-level identity, common stream IDs or identical time basis.

Keep the 212-stream cohort separate from the 31 Part II rows and the full Part I workbook until an authorized row-ID/date/unit/process-area crosswalk is obtained. Do not count the same underlying refinery information as multiple independent validation campaigns.

Swedish closeout: available-source review is closed for the full published article, archived PDF, aggregate values, Table 1 scenario transcription, utility metadata, source lineage and arithmetic reconciliation. The 212-row stream table remains unavailable. Accepted for aggregate site-wide energy-targeting and system-aggregation comparisons only; not accepted for individual stream CP/Q reconstruction, exchanger-level fouling analysis, chronological forecasting or independent Historian validation.

## 3. Remaining acquisition actions

1. Retrieve the EPA Component 3 non-CBI Excel workbook and record attachment ID, size, SHA-256, sheets, formulas/comments and non-CBI boundary.
2. Retrieve each of the eight EPA Component 4 companion spreadsheets separately; verify attachment-level IDs, file signatures, workbook sheets, units and whether relevant thermal data exist.
3. Evaluate the two standalone Component 2 ACCDBs only if there is a specific emissions-context need; they are not HEN datasets.
4. Screen docket 0064–0069 attachments individually for non-CBI/public status before acquisition.
5. Request the authorized 212-row Swedish/Preem stream source from the data custodian; do not infer missing rows from the article.
6. If supplied, crosswalk stream IDs, units, 2008 basis, process units and source lineage against Preem Part I/II before declaring independence.

## Reproducibility and claim restrictions

- Keep original binaries immutable; record size and SHA-256 before processing.
- Keep source-reported aggregates, transcribed values, calculated reconciliations and optimization outputs separate.
- Preserve BDL/DLL/ADL and missing states; do not silently impute.
- Do not reconstruct CBI values or publish screened facility-specific information.
- Do not generate synthetic 212-row Swedish streams or represent EPA emissions fields as process thermal measurements.
- No raw refinery Historian export, full 212-row Swedish stream table or independent cross-refinery validation is claimed.
- This documentation-only closeout does not claim a new GitHub Actions run. Historical successful runs apply only to the exact earlier archive/schema workflows documented in the dataset QA files.

## Primary references

1. U.S. EPA, Comprehensive Data Collected from the Petroleum Refining Sector: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector
2. Bouchard, A. (2012), Summary of Distillation Feed Composition Analysis, EPA-HQ-OAR-2010-0682-0078: https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0078/content.pdf
3. Svensson, E., Morandin, M., Harvey, S. & Papadokonstantakis, S. (2020), Studying the Role of System Aggregation in Energy Targeting: A Case Study of a Swedish Oil Refinery, Energies 13(4), 958: https://doi.org/10.3390/en13040958
4. Chalmers University repository full-text copy: https://research.chalmers.se/publication/516933/file/516933_Fulltext.pdf
