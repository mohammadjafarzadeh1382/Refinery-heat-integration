# Raw refinery data acquisition register — 15 December 2026

This register separates true raw refinery data from published aggregates, laboratory datasets, derived values and access-gated historian files. It is intentionally conservative: no synthetic or reverse-engineered rows are counted as raw refinery observations.

## Highest-value newly confirmed public route: EPA Component 3

The US EPA's 2011 Petroleum Refinery Information Collection Request includes a Component 3 distillation-feed spreadsheet. The EPA's technical memorandum reports 130 facility submissions. The workbook contains five tabs, including **Non-CBI Raw Data**, facility averages, facility information and aggregate data. The raw tab is a compilation of facility-submitted sample results. Thirty CBI submissions are represented only in an anonymized aggregate, not as identifiable refinery records. The memo says some values were not fully quality-checked and should be treated as representative of industry submissions rather than final validated values.

This is genuine refinery-derived sample data and is valuable for crude/feed characterization, but it is **not** a hot/cold process-stream table: it does not by itself provide stream supply/target temperatures, exchanger duties or HEN matches. The public spreadsheet is referenced from the official EPA page/docket but was not present in the existing 22-file binary archive. Do not mark it downloaded until the actual XLSX is retrieved and its hash verified.

Primary evidence:
- EPA landing page: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector
- EPA Component 3 memo: https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0078/content.pdf
- Docket: https://www.regulations.gov/docket/EPA-HQ-OAR-2010-0682/document

## EPA data already archived

The repository already contains 15 EPA binaries (Component 1 non-CBI database, Component 2 ZIP/HEM files, aerial maps and Component 1–4 docket memoranda). The Component 1 database and Component 2 inventories are operational/process/emissions context, not raw thermal stream tables. The Component 4 PDFs describe selected source tests; the corresponding summary spreadsheets still need acquisition and schema review. EPA identifies facility-submitted raw Component 1–4 documents in docket records 0064–0069.

## Additional public dataset discovered

Ma et al. (2024) deposited global refinery plant-level process-unit carbon-emissions/decarbonization workbooks on Zenodo. The record lists seven XLSX files, including a plant-level, process-unit-based carbon-emissions workbook. These are useful for refinery/unit context and emissions analysis, but they are **not** raw temperatures, mass flows, heat capacities or exchanger duties and must not be used as HEN stream data.

Zenodo record: https://zenodo.org/records/14059681

## Status of raw data that remain access-gated

- Preem LYR full stream workbook: CIT/Preem access required.
- Rijeka CDU 61,170-row five-minute historian data: corresponding-author request required.
- Swedish refinery 212-row stream table: author/refinery-owner request required.
- REF-X 1,240-day, 22-channel historian data: author/refinery-owner request required.
- Suez ADU detailed stream table: owner permission required.
- EU28 XLSX: public dataset, but previous API download attempt returned HTTP 401; its refinery values are reboiler/condenser aggregates, not complete stream data.

## Exact distinction required in all downstream analysis

1. **Raw measurements/submissions:** source-provided facility observations; preserve unchanged and retain source IDs/flags.
2. **Published transcriptions:** exact values manually transcribed from a paper/table; not raw instrument files.
3. **Aggregates:** facility or sector totals; never expand into invented stream rows.
4. **Derived values:** calculated CP, duty, properties or normalized values; retain formulas and source fields.
5. **Synthetic/benchmark data:** useful for algorithm testing only; never claim industrial validation.

The machine-readable companion is `RAW-REFINERY-DATA-PRIORITY-REGISTER.csv`.


## Follow-up recovery result

A second public-endpoint retry successfully recovered the original EU28 industrial process/waste-heat workbook:
- File: `datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx`
- HTTP: 200
- Size: 83,341 bytes
- SHA-256: `c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e`
- The XLSX signature was validated by the acquisition runner and the hash matches the publisher-reported hash.
- This improves the public archive, but the refinery subset remains reboiler/condenser heat aggregates, not full hot/cold process-stream rows.

The same recovery run did **not** obtain the EPA Component 3 workbook or Component 4 summary spreadsheets: the guessed `downloads.regulations.gov/.../content.xlsx` endpoints returned HTTP 403. The EPA landing page confirms that these spreadsheets exist, but its link resolves to the docket memorandum document, not a directly exposed spreadsheet URL. The EPA Component 3 memo says the workbook has five tabs and contains non-CBI raw distillation-feed sample results; it reports 130 facility submissions, of which 30 CBI submissions are included only in non-identifying aggregate form. The public raw tab is refinery-derived feed-characterization data, not a HEN stream table.

No full Preem, Rijeka, Swedish 212-stream or REF-X historian file was received in this session. These remain access-gated. No confidential records were bypassed, and no data were synthesized to fill the gaps.

**Updated completion decision:** the EU28 public workbook is now archived. The primary raw refinery operating/stream datasets remain incomplete. The next step requiring external access is obtaining the original EPA docket spreadsheet/document attachments and receiving the author/owner data packages for the named refinery cases.


## Follow-up public-source recovery — Nynas refinery stream table

A further public refinery source has now been converted into a traceable machine-readable transcription:

- Dataset: `datasets/Nynas-refinery-2011/`
- Source: Gunnarsson & Magnusson (2011), Chalmers University of Technology, *Pinch analysis of Nynas refinery — an energy efficiency study*.
- Exact source location: Table 5, printed page 22.
- Archived: all 22 published stream rows (15 Hot, 7 Cold) with stream labels, start/target temperatures, mass flow, heat capacity and signed published duty.
- An independent (\dot m C_p\Delta T) screening file is included. It flags the Cold/temperature-direction conflict in stream 9 and relative-duty discrepancies above 5% in rows 10C, 11A, 11B and 11C; source values have not been changed.
- Boundary: this is a published transcription for the Nynas distillation section, not raw historian data or a full-refinery stream inventory. It does not resolve any access-gated dataset below.

The following primary gaps remain unresolved because the underlying data are not openly downloadable or require permission:
- Preem LYR full-site stream workbook (CIT/Preem-held).
- Swedish 212-row refinery stream table (not in the paper or a verified public supplement).
- Rijeka CDU 61,170-row chronological historian series (corresponding-author request).
- REF-X 1,240-day, 22-channel historian series (author/plant-owner request).
- Suez ADU confidential stream-level supplement (owner permission).
- EPA Component 3 and Component 4 spreadsheet attachments: public docket references are confirmed, but the prior guessed XLSX download endpoints returned HTTP 403. No file is marked downloaded without a valid binary and hash check.

No synthetic or reverse-engineered records were used to fill these gaps.


## Provenance consolidation: Preem LYR and the Swedish 212-stream case

A source cross-check established that Svensson et al. (2020), *Energies* 13(4), 958, cite Andersson et al. (2013), *Pinch Analysis at Preem LYR*, as reference 44. The 2020 paper reports 212 thermal streams whose temperatures and heat loads were collected in 2008 with process-engineer support. The 2013 report states that the detailed full-refinery stream workbook and supporting background are administered by CIT Industriell Energi.

This is strong evidence of a shared underlying source, but it does not prove that the 212 rows exactly equal the 2013 workbook. The acquisition plan has therefore been consolidated: obtain the CIT/Preem workbook once, preserve all provenance and quality flags, then crosswalk the stream IDs, process-unit mapping, dates and row counts against the 2020 publication before requesting or counting a second dataset. The focused clarification email is retained at `requests/06_SWEDISH_212_STREAM_DATA_REQUEST.md`.

No additional raw data have been claimed from this provenance link alone.


## Additional public published stream table — Zawiya CDU (September 2026)

A public article by Ali et al. (2026), *Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery: A Comparison of Pinch Analysis and a Simplified Superstructure Approach*, was inspected, including the original PDF Table 1 on printed pages 157–158. The article supplies nine Unit 10 process streams (six hot, three cold), with source/target temperatures, CP and enthalpy-change magnitudes. The values and a non-destructive CP·ΔT check have been archived in `datasets/Zawiya-refinery-CDU-2026/` and added to the canonical table.

The paper explicitly says the case is the same crude-distillation unit studied by Rahouma et al. (2022). It reports a hot-utility target 374.4 kW lower than the earlier value while the cold-utility targets are nearly identical, attributing the difference to stream-data/net-heat-balance differences rather than a different ΔTmin. The 2026 table must therefore be retained as a second published version of the same unit, not counted as another independent refinery.

The Table 1 arithmetic audit passes for all nine rows at printed precision. The article says C-1 and C-2 residuals are 0.006 and 0.008 kW due to rounding of CP. This is an internal source-table check, not independent historian validation. The paper does not provide the raw historian file, exchanger areas, TAC parameter breakdown or row-level measured/estimated flags.


## Additional public operating-data stream table — Shiraz refinery (2016)

Khorshidi, Zare and Khademi (2016), *Analysis of Heat Exchanger Network of Distillation Unit of Shiraz Oil Refinery*, was reviewed. The authors describe real operating data and provide seven preheat-section streams (five hot, two cold) in Table I and six existing exchanger records in Table III. The machine-readable source transcription, exchanger schedule and QA/provenance file are archived under `datasets/Shiraz-refinery-distillation-2016/`.

The authors state that temperatures and flow data were extracted from operating data and stream heat duties were calculated. Accordingly, the canonical table marks Q as source-derived, and the audit classifies all seven Q fields as non-independent. The source Table I's `h` unit is preserved as printed because it is ambiguous; Table III overall-U values are kept separately. No historian time series or row-level measurement flags are published.


## Additional named-refinery stream table — Kaduna VDU (2021)

Bello and Zangeri (2021), *Pinch Analysis of Vacuum Distillation Unit of Kaduna Refinery and Petrochemical Company*, was reviewed from the publisher PDF, including Table 1 on printed page 21. It reports eight process streams (four hot, four cold) derived from the KRPC VDU PFD, with actual and shifted temperatures, heat-capacity flow rates and estimated enthalpy changes.

The original values are archived under `datasets/Kaduna-refinery-VDU-pinch-2021/`. The source units are million kJ/h and million kJ/(h K); the canonical table converts them to kW and kW/K using 1000000/3600. The source explicitly defines enthalpy change from CP and endpoint temperatures, so Q is formula-dependent. All eight records are classified as derived/non-independent; residuals below 0.34 percent are only source-table arithmetic checks.

This is a named refinery published VDU case, but not a raw historian export or a direct duty-measurement validation set.


## EPA Component 3 — additional exact attachment lead found, binary still unavailable

The official EPA page states that the submitted Component 3 distillation-feed results were consolidated into a public non-CBI spreadsheet, with a separate aggregate tab covering CBI submissions. The 2011 EPA memorandum for docket item 0078 describes 130 submissions, five workbook tabs and the Non-CBI Raw Data tab. The EPA page's link resolves to the docket memo rather than a directly downloadable spreadsheet.

A second route was identified in the OMB.report mirror of the 2011 ICR:
- ICR record: https://omb.report/icr/201102-2060-003
- Candidate document record: https://omb.report/icr/201102-2060-003/doc/23802001
- Candidate original XLS: https://omb.report/icr/201102-2060-003/doc/original/23802001.xls
- Display title: "Component 3 Table 3"; OMB.report metadata records an original spreadsheet (application/octet-stream) modified 18 March 2011.
- The OMB.report record is an unofficial mirror sourced from public federal records. It does not expose a readable workbook preview. The direct XLS download failed in the current acquisition environment.

This is an exact attachment lead, not a verified copy of EPA's final five-tab compiled dataset. It has not been added to the binary archive, and it is not marked downloaded. The next verification step is to obtain a direct copy from EPA or retrieve the XLS and confirm its sheet names, facility IDs, row count and whether it is the public compiled raw-data workbook rather than a template or another supporting table.

The Component 3 feed-chemistry workbook, even when obtained, is refinery-derived characterization data, not a hot/cold HEN stream table. The Component 4 summary spreadsheets likewise concern source testing/emissions, not full stream enthalpy balances.


## Energy-balance audit correction and status — 16 December 2026

The normalized stream audit has been reviewed and the Kaduna VDU (2021) reconciliation corrected. The prior QA mapping accidentally used shifted temperatures (for DeltaTmin targeting) in fields intended for source CP/enthalpy. The corrected calculations use the original Table 1 CP and unshifted supply/target temperatures. All eight duties remain formula-derived/non-independent; corrected arithmetic differences are below 0.34%. See `datasets/normalized/ENERGY-BALANCE-CONTROL-AND-DATA-AUDIT-2026-12-16.md`.

The 180-row audit summary currently contains 137 direct arithmetic-check rows, 42 derived/non-independent rows and one row with missing/other prerequisites. This is a source-table consistency inventory, not independent historian validation. PINCHCO Case 23 C10 and Zawiya CDU 2022 C-1/C-2 remain unresolved source-table discrepancies.

**EU28 superseding acquisition note:** the earlier 15 December status paragraph stating that the XLSX was not downloaded is superseded by the verified recovery recorded in `datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx` (83,341 bytes; SHA-256 verified; CC BY 4.0). The workbook contains aggregate reboiler/condenser information, not a complete refinery stream table.
