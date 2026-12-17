# Dataset acquisition status — 17 December 2026

This report records three newly completed acquisition/review workstreams. It does not declare the overall refinery data collection complete.

## 1. IndustryHeat-EU v1.2.0

- Archive inventory CI: [49939128053](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49939128053) — SUCCESS.
- 56 CSV tables, 28 geographic regions and 313 process-to-energy-group mappings.
- Archive checksum and ZIP integrity checks passed; DOI/version metadata mismatch is documented.
- Classification: macro industrial energy-context data only. Not refinery-specific, not exchanger-level and not HEN stream data.
- Files: datasets/IndustryHeat-EU-2026/.

## 2. OIL-019 XpertSystems synthetic refinery sample

- Acquisition and structural QA CI: [49948623540](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49948623540) — SUCCESS.
- Pinned source revision: a57667616d96ded1ea754097b08ae5c0871013b8; licence CC-BY-NC-4.0.
- Eight CSVs, 210,820 rows, 30 refinery IDs, 360 units and 14,750,463 raw CSV bytes.
- Structural checks passed: schemas, row counts, foreign keys, control/HX rows per unit, cooling temperature direction, labels and timestamps.
- One physical-domain error flagged: cracking_operations.csv source row 4953, unit REF_0011_UNIT_003, conversion_pct = 102.17%. Original source data remain unchanged.
- Publisher disclosure: labels are independently sampled; fouling is not runtime-conditioned; distillation temperature is not tray-conditioned; blending has no refinery foreign key. Use only as a synthetic software/pipeline test fixture. Exclude from measured refinery evidence, supervised plant prediction claims and industrial validation.
- Files: datasets/synthetic-refinery-data/OIL-019-XpertSystems/.

## 3. Oil-field preparation/stabilization OPSU 2026

- Source: Kaldybayeva et al. (2026), Energies 19(3), 685, DOI 10.3390/en19030685.
- This is an oil-field preparation and stabilization unit, not a petroleum refinery.
- Published Table 1 six-stream transcription and Tables 2–4 exchanger/energy transcriptions are archived under datasets/Oilfield-treatment-stabilization-2026/.
- Automated calculation CI: [49948574169](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49948574169) — SUCCESS.
- Independent CP/duty reconciliation and exchanger area calculations were performed. All Table 2/3 exchanger areas reproduce within 2%.
- Open source discrepancies:
  1. Stream 4 Table 1 duty prints “15.373”; CP×ΔT supports 15,373 kW, but author confirmation is requested.
  2. Table 4 hot-utility capacities appear ten times the levels implied by annual utility costs and USD 200/(kW·year).
  3. Table 4 annual cost difference is USD 2,739,440, but the printed saving is USD 2,739,380 (USD 60 difference).
  4. Hot utility appears as approximately 4,076–4,081.1 kW across sections/tables.
  5. Table 5 is image-only in accessible HTML and remains untranscribed.
- Supporting data are stated to be available from the corresponding author upon request. Request 12 is drafted but not sent.

## Outstanding critical raw-data blockers

| Dataset / source | Current status | What is still required |
|---|---|---|
| Preem LYR whole-refinery workbook | Not obtained | CIT/Preem delivery and redistribution permission |
| INA/MOL Rijeka 61,170-point series | Summary only | Author-provided chronological raw data and dictionary |
| 1,240-day refinery fouling series | Not obtained | Raw daily data and permission |
| Swedish refinery 212 stream rows | Aggregate evidence only | Original row-level stream table and crosswalk to Preem |
| Suez ADU Table S1 | Confidential/unavailable | Owner-authorized non-confidential extract |
| Yanbu VDU B-1001 Table 1 | Not reliably transcribed | Readable source table or authorized CSV |
| OPSU original workbook/Table 5 | Published transcriptions only | Full-precision workbook, Table 5 and source clarifications |

No emails or external requests have been sent. Drafts are stored under requests/. Synthetic samples, published table transcriptions, academic benchmarks, measured plant data and raw historian series remain separate. Overall collection and independent industrial validation are **not complete**.


## 4. OpenHENS mixed-sector benchmark archive

- Upstream HEAD checked against pinned revision 5081babe185e2b9c415970de7d269849ac02300b.
- Independent QA CI: [49949351813](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49949351813) — SUCCESS.
- 18 CSV cases / 213 process streams (123 hot, 90 cold), 16 semicolon-delimited and 2 comma-delimited CSVs, plus one XLSX practice workbook.
- Canonical derived process-stream view, per-case profiles, SHA-256 integrity inventory and QA outputs committed under datasets/OpenHENS-benchmarks/processed/.
- Zero structural or simple temperature-direction QA flags. Walmsley milk-evaporator Number values are reused; composite identifiers retain the distinct descriptions and original numbering.
- This is a mixed-sector algorithmic benchmark, not 18 refineries. The upstream MIT software licence does not automatically grant data rights for all underlying third-party literature datasets.


## 5. Minimum-matches MUC/MNM algorithmic benchmark archive

- Independent CI: [49953349492](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49953349492) — SUCCESS.
- 51 MUC source files / 1,537 records, 54 MNM derived files, 18 GAMS source files; 123 files SHA-256 hashed.
- 1,750 temperature-interval residual recurrence checks, 0 failures; 0 MIP structural errors; 0 critical flags.
- 51 valid same-name raw MUC/MNM crosswalks, with 6 cases omitting unused utilities from the optimized network dimensions.
- Three large-scale MNM instances 4–6 are generated by the upstream 80H/80C random generator; the corresponding generated MUC snapshots are not present. Generator parameters and boundary are documented in datasets/min-matches-benchmarks/UPSTREAM-LARGE-SCALE-GENERATOR-PROVENANCE.md.
- Ten review flags remain: 6sp1 HU1 temperature direction; 7sp4 HU1/CU1 extra columns; 3 missing generated MUC snapshots (source generator known); 4 GAMS random-parameter scripts use wall-clock seeds.
- No raw refinery historian data was added and no GAMS solver execution was claimed.


## 6. EPA Component 1 schema review completion

- The 15 original public EPA binaries remain verified by the dedicated archive validator; rerun [49959101862](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959101862) — SUCCESS.
- The Component 1 non-CBI Access database was opened read-only using Jackcess 5.0.4 / Java 17.
- Schema inventory result: 209 user tables, 1,010 field definitions, eight Access field types and zero table-inventory errors. The source SHA-256 exactly matches the acquisition manifest.
- Relevant context fields include process-unit throughput and steam demand; process-heater heat-input and air-preheat parameters; boiler/steam capacity and pressure; cooling-water flow/make-up; and facility fuel consumption.
- No row values were extracted. Schema did not identify dedicated hot/cold HEN stream, exchanger-connectivity or timestamped historian tables.
- Schema CI [49959125872](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959125872) — SUCCESS. Generated metadata and scientific interpretation are committed under `datasets/EPA-2011-Refinery-ICR/component1-schema/`.
- This closes the schema/context review only. Component 3 workbook, Component 4 companion spreadsheets, two oversized Component 2 ACCDB files, screened public facility submissions and independent historian data remain open.


## 7. IndustryHeat-EU v1.2.0 — archived and validated

- Public Zenodo record 22728673, version 1.2.0, published 12 September 2026, reference year 2023, CC BY 4.0.
- Original 79,524-byte ZIP committed with matching publisher MD5 and SHA-256; 62 of 62 members extracted.
- Archive contents: 56 country/aggregate CSV tables, 392 category rows, 4,704 numeric subsector values and 313 process-category mappings.
- Independent validator confirmed EU27 final energy 2,222.588337 TWh, useful energy 1,266.026254 TWh, and Chemicals useful energy 299.707184 TWh.
- Citation correction: use v1.2.0 version DOI 10.5281/zenodo.22728673 and concept DOI 10.5281/zenodo.17414345; original embedded 10.5281/zenodo.17414346 is the stale v1.0.0 DOI and remains preserved unchanged.
- CI [49938852294](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49938852294) — SUCCESS.
- Classification: EU27 macro-sector energy context only; no separate refinery subsector, no stream-level HEN, and no raw historian/fouling information. The 100–400°C band cannot be split at 200°C using this dataset.


## 7. Continuous distillation mini-plant — archive and row-level QA

- Original Zenodo ZIP committed once under `datasets/raw-public-binaries/Ancillary-lab-data/TUM-continuous-distillation-2025/ContinuousDistillationData.zip`; size 3,563,071 bytes; MD5 and SHA-256 verified; ZIP CRC passed.
- 98 members: 45 CSVs and 28 YAMLs (all YAML parse); 69,817 CSV rows. The 28 time-series CSVs contain 69,528 timestamped records.
- Row count at 30 seconds = 579.4 hours; summed file first-to-last duration = 579.156 hours. This agrees with the 2026 article's approximate 580 hours; Zenodo and a 2025 preprint still describe 630 hours. Discrepancy remains recorded.
- Time QA: 38,434 precise intervals exactly 30 seconds; 15 near 30 seconds; 3 non-nominal longer intervals; one repeated second-precision timestamp; zero out-of-order transitions. 31,047 intervals remain unresolved due minute-only precision.
- Six exact whole-row duplicates and one out-of-domain advanced label (0.5) are preserved, not repaired.
- 37 YAML anomaly events map to paired CSV clock-window candidate rows; calendar-day alignment is ambiguous for five and absent for one. Three complete perturbation windows contain candidate advanced codes 1→2→3.
- CI [49959864487](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959864487) — SUCCESS. The dataset remains laboratory process data only, not refinery HEN/Historian/fouling evidence.
- Open: independent sensor calibration/range validation, material-balance closure, source clarification for the 0.5 label and exact duplicate rows, and calendar-day crosswalk for events with clock-only/ambiguous dates.


## 8. Kaduna Refinery VDU Pinch Case (2021) — published-stream QA completed

- Publisher article: Bello and Zangeri (2021), IOSR Journal of Engineering 11(8), Series II, pp. 20–26; Table 1 reports four hot and four cold PFD-derived streams.
- All eight source rows were retained. Source duties are defined by the paper as CP × (Tt − Ts), so the eight duties are derived/non-independent and are not independent measured observations.
- Row-level CP×|ΔT| residual: max 0.334129%; normalized CP and kW conversions, signed duties and hot/cold TDE stream sums passed.
- Independent shifted-temperature heat-cascade reconstruction at ΔTmin 10°C and 25°C is archived. Its 0.10–0.49% deviations from source-reported targets are retained as source-rounding/model-reproduction review flags; a duty-normalized CP sensitivity is explicitly not independent.
- Source TAC discrepancy at optimum (1.662 vs 1.663 million USD/year), article received/accepted chronology inconsistency, and lack of an explicit open licence are documented.
- CI stream validation [49960478279](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49960478279) SUCCESS; heat-cascade reconstruction + QA [49960792411](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49960792411) SUCCESS.
- Classification: a named-refinery published PFD-derived pinch case for algorithm / literature-target regression only; not raw historian, not independent measured-duty validation, and no fouling/cleaning data.
- Detailed review: `datasets/Kaduna-refinery-VDU-pinch-2021/SCIENTIFIC-SUITABILITY-REVIEW.md`.


## 9. Kuwait CDU preheat-train / HEN retrofit case — archived and validated

- Source: Alhajri et al. (2021), Case Studies in Thermal Engineering 26, 101030; DOI 10.1016/j.csite.2021.101030; CC BY 4.0.
- Structured transcription: 12 Table A3 records (8 hot streams + 4 crude-feed stages), 19 Table A2 exchanger records, 16 crude TBP points from Appendix A1, four energy targets, three retrofit summary rows, plus detailed 9-row Table 3 and 15-row Table 4 area/cost tables.
- CP is derived as interval average |ΔH|/|ΔT|, not an independently published source field. Re-audit corrected H8 0.12810→0.12795 and C1-HEN1 0.57921→0.58020 MW/K; old values remain in derived-cp-reconciliation.csv.
- Table3 costs sum to USD 443,763; E1/E4 additional areas each differ by 1 m² from subtraction of displayed rounded areas.
- Table4 costs sum to USD 1,774,514 vs body-text total USD 1,774,598; residual −USD84 retained. Repeated rows remain in source order.
- CI run [49961913581](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49961913581) SUCCESS; both source/derived-field QA and detailed retrofit-cost reconciliation passed with explicit source discrepancy flags.
- Detailed review: datasets/Kuwait-refinery-CDU-preheat-train-2021/SCIENTIFIC-SUITABILITY-REVIEW.md.
- Limitation: this is a published CDU HEN retrofit case, not a raw historian export, no timestamped fouling/cleaning data, and not independent measured-duty validation.


## 8. EPA 2011 Refinery ICR — Component 2 member and schema audit

- 15 original public binaries are manifest-verified: one Component 1 ACCDB, three Component 2 ZIPs and eleven docket PDFs.
- Component 2 ZIP contents: 248 file members plus 9 directories, 695,910,325 uncompressed bytes. No duplicate names, unsafe paths, encrypted members or nested archives; each file member has SHA-256.
- The all-pollutant ZIP contains one Access database member, 597,458,944 bytes. It was extracted only to temporary CI storage and inventoried in read-only mode: one table (Actual_HAPs+CAPs+Other), 350,743 rows, 66 fields and 13 indexes; 50 TEXT, 13 DOUBLE, 2 LONG and 1 BOOLEAN. No row values were exported.
- Stack-source fields include exit-gas temperature, velocity and flow rate, stack height/diameter, release-point IDs, emission-unit/process identifiers, pollutant codes and emissions per year. These are emissions-stack descriptors, not process stream supply/target data or exchanger duty.
- Source/default flags exist in the schema; their row-level values and units have not been checked, so none of the stack fields is claimed as a direct sensor measurement.
- Component 1 schema remains 209 tables / 1,010 fields. Component 3 workbook and Component 4 companion spreadsheets remain unmirrored; facility submissions 0064–0069 require per-item non-CBI screening.
- Use this ICR as public multi-refinery facility/emissions/stack and selected feed-chemistry context only. It is not a complete HEN or raw historian dataset; CBI excluded.


## 10. Minimum-Matches MUC/MNM algorithmic benchmark archive — audited

- Upstream: cog-imperial/min_matches_heuristics, pinned revision `669fd082c747f886c949aacc427f00e80d0c5291`; 18 February 2019; GitHub reports signature verified.
- Primary research citation: Letsios, Kouyialis and Misener (2018), *Computers & Chemical Engineering* 113, 57–85, DOI 10.1016/j.compchemeng.2018.03.002.
- Archive inventory: 51 MUC inputs, 54 derived MNM instances, 18 GAMS sources; 123 source files hashed; 1,537 MUC records parsed.
- Crosswalk / interval QA: 51 same-name source/derived mappings; six valid unused-utility omissions; 1,750 residual-recurrence checks; zero failures; zero MNM structural errors.
- Three MNM large-scale files 4–6 have known generator lineage (80 hot / 80 cold random process streams) but their MUC snapshots are absent; no synthetic replacements were created.
- Ten non-critical review flags retained: 6sp1 hot utility direction, two extra fields in 7sp4, three MUC snapshot gaps, four wall-clock-seeded GAMS scripts.
- MUC units are not explicitly specified in upstream format; no unit inference or conversion. MNM is a derived interval network, not new stream records.
- Static parsing/recurrence CI does not compile or run GAMS, legacy Python/Pyomo, CPLEX or Gurobi. No solution optimality or runtime reproduction is claimed.
- CI [49953005759](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49953005759) and [49953349492](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49953349492) — SUCCESS.
- Classification: algorithmic benchmark only; exclude from refinery/plant/historian observation counts.


## 11. Nynas refinery distillation-area stream case — audited

- Source: Gunnarsson and Magnusson (2011), Chalmers University of Technology Master's thesis; source PDF https://publications.lib.chalmers.se/records/fulltext/142245.pdf.
- Table 5: 22 stream segments; original labels 15 Hot / 7 Cold. Canonical normalized roles 16 hot / 6 cold; segment 9 remains flagged because Table 5 says Cold while 110→45°C, Q=−83 kW and Figure 14 depicts red/hot.
- HYSYS simulation segments 5A/B/C, 10A/B/C and 11A/B/C; three B segments are phase-change intervals and excluded from sensible mCpΔT screen. Segment 8 CP is source-derived from a process energy balance and excluded from independent CP-duty screen.
- 22/22 Nynas segment IDs and seven numeric fields were checked against the central canonical CSV. Total canonical master count is 223 records (not 190).
- Of 18 rows eligible for arithmetic screening, 9 differ by >1% and 3 by >5%; these are consistency flags, not proof of measurement errors.
- Source period wording is ambiguous between average process data collected 5 May–August 2010 and a later uncertainty statement describing one summer month / one operating mode; no time series is claimed.
- Dedicated validator: `datasets/Nynas-refinery-2011/validate_nynas_streams.py`; CI: `.github/workflows/validate-nynas-refinery.yml`; scientific review under the canonical dataset directory.
- Limitation: the Chalmers thesis source record reviewed does not state an explicit CC/open-data licence; verify reuse rights before redistribution. No raw historian timestamps or longitudinal fouling/cleaning series.

## 12. Oil-field OPSU HEN retrofit case — published-table audit completed

- Source: Kaldybayeva et al. (2026), Energies 19(3), 685; DOI https://doi.org/10.3390/en19030685; published 28 Jan 2026; publisher page states CC BY.
- Classification: separator-type oil-field preparation and stabilization unit, not a petroleum refinery.
- Tables 1–5 archived: six streams, seven Table 2 exchanger entries, five Table 3 evolved-network entries, two Table 4 energy indicators and two Table 5 economic scenarios.
- Table 5 NPV transcribed from publisher HTML: USD 9,458,333 at 15%, USD 6,814,714 at 21%; Results narrative differs by USD 5,019 and USD 4,054 respectively.
- Stream 4 source duty “15.373” preserved; 15,373 kW interpretation supported by 423.5 kW/K × 36.3 K = 15,373.05 kW; author workbook confirmation still required.
- Table 2 area calculations all within 2% (maximum 1.6766%); Table 3 all within 0.01%.
- Table 4 hot-utility capacities may contain factor-of-ten scale issue; annual-cost subtraction has USD 60 mismatch; hot-utility targets vary by source section. No source values silently changed.
- CI: 50010848189 and 50010813597 — SUCCESS. Validator, artifact upload and reproducible QA output commit passed.
- Scientific review: datasets/Oilfield-treatment-stabilization-2026/SCIENTIFIC-SUITABILITY-REVIEW.md.
- Remaining: obtain full-precision author workbook and resolve Table 4/5/stream-4 conflicts. Not raw historian, not time series, not fouling validation.

## 13. open-data-2022-plus collection — acquisition integrity verified

- 6 Zenodo records, 26 files, 47,515,365 bytes; raw inventory and manifest match exactly.
- Revised downloader verifies Zenodo-provided source checksums (MD5 where provided) before marking a file verified; separate validator rechecks existence, sizes, SHA-256 and source checksum.
- CI 50011691100 — SUCCESS: 26/26 verified, zero checksum failures, zero acquisition issues.
- Licenses remain record-specific: five CC BY 4.0, one CC BY-NC 4.0 (record 14258572).
- Records include 18755474 particulate fouling measurements; 14258572 variable-capacity heat-pump experiments; 6405324 supercritical CO2 gas-cooler experiments; 14059681 refinery decarbonization context; 15862451 DLR CoBra; 23158813 IndustryForge plant-level energy/emissions.
- IndustryForge README and data dictionary disagree on build directory and facility-row counts; review before using the refinery subset.
- Collection-level QA report: datasets/open-data-2022-plus/COLLECTION-QA-REPORT.md. Individual source scientific reviews are pending.


## 14. Zenodo 18755474 — particulate fouling experimental data

- Source: Daxner et al., Zenodo version DOI 10.5281/zenodo.18755474; published 2 March 2026; CC BY 4.0. Associated article abstract posted on SSRN 4 March 2026; final journal publication not confirmed.
- Workbook METADATA identifies the Mokrá cement production plant and mobile test equipment on abrasive-particle gas stream; this is not refinery data.
- 8 raw files / 36 workbook sheets; 50,900 pressure-drop records; 86,454 temperature-channel records including 71 missing numeric cells; 554 sensitivity cells / 27 formulas.
- 14 pressure sessions (1 s median) and 13 temperature sessions (1 s / 10 s); 0 duplicate and 0 non-monotonic timestamps; 11 temperature rows without complete timestamps.
- 70 negative pressure readings, two extreme temperature candidates, two unmapped numeric cells; all retained and flagged.
- Normalized pressure/temperature CSVs, session summary and sensitivity cell audit committed under datasets/open-data-2022-plus/validation/18755474/.
- CI run 50014998921 SUCCESS; 18 fixed-version checks pass.
- Remaining: sensor calibration, SS/TS definitions, gas flow, dust loading, particle size, cleaning history and independent model reproduction. Not a refinery historian.


## 15. Zenodo 14258572 — variable-capacity heat-pump experiment benchmark

- Peer-reviewed article: Ortega et al. (2024), Science and Technology for the Built Environment 30(6), 611–625; DOI https://doi.org/10.1080/23744731.2024.2312798.
- Zenodo version DOI 10.5281/zenodo.14258572; license CC BY-NC 4.0 (non-commercial only).
- Workbook: two sheets, B0W35=96 rows and B0W45=79 rows; 175 total test conditions, matching the article. Zenodo description says 75 experiments; record this discrepancy, do not silently alter metadata.
- Eight charge levels per sheet (1.149–1.504 kg); normalized matrix uses explicit within-sheet forward-fill and retains raw blank charge cells.
- T06 [°C] is missing (“-”) in all 175 rows; zero duplicate full rows. Data are steady-state, not a time series.
- CI 50016486954 SUCCESS; source review, workbook profile, per-sheet exports, normalized matrix and QA report committed.
- Remaining: Figure 1 sensor map, Table 2 accuracy, COP/SCOP reproduction and author clarification. Not refinery/fouling data.


## 16. Zenodo 6405324 — supercritical CO2 tripartite gas-cooler benchmark

- Source: Zendehboudi, Ye, Hafner, Andresen and Skaugen (2021), International Journal of Heat and Mass Transfer 178, 121641; DOI 10.1016/j.ijheatmasstransfer.2021.121641.
- Zenodo version DOI 10.5281/zenodo.6405324; CC BY 4.0 in acquisition manifest.
- One XLSX; 302 steady-state records and 14 named variables; zero duplicate full rows.
- HX1=105, HX2=92, HX3=105; DHW=106, SH=35, DHW+SH=161; onepass=216, twopass=86.
- Derived CO2/water pressure drops and temperature differences generated from paired inlet/outlet values for all 302 records; all derived deltas non-negative.
- CI 50018044750 SUCCESS; source review and data-quality report committed. Not refinery/fouling data.
- Remaining: sensor uncertainty mapping and independent reproduction of heat-transfer / pressure-drop correlations.


## 17. Zenodo 14059681 / 18142145 / 18142127 — refinery decarbonization v3/v11 and model archive

- v3 record 14059681 and v11 record 18142145 share concept DOI 10.5281/zenodo.11200961; model-code record 18142127 is the associated model artifact under the same concept DOI. The Zenodo records API conceptdoi field is 10.5281/zenodo.11200961. The landing pages separately display 10.5281/zenodo.11200978 in related-work/identifier metadata; it is not the concept DOI.
- v11 data: seven XLSX workbooks and two uncertainty CSVs. v3 is retained separately; raw source files were not overwritten.
- Process-unit emissions workbook: 1,062 unique refinery IDs; 10 regions; 10 configuration labels; no blank cells in the nine data fields. IDs match Figure 4a exactly for all 1,062 records.
- Version comparison: process-unit emissions workbook has zero changed non-empty cells; technology-cost workbook has 720 changed cells; Figure 4a has 962 changed cells; Figure 4d/4g/4j/4m have substantial row-count changes; two uncertainty CSVs are new in v11. The final US2020/bbl series contains a -0.47758 rate in 2022 alongside a 66.46-to-98.2 value increase; its technology mapping remains open, so it is not classified as an error.
- Model archive 18142127: 54 ZIP entries, 33,619,878 compressed bytes, 236,471,790 uncompressed bytes; SHA-256 verified. Thirteen R scripts and one MATLAB file were statically inspected; none were executed.
- Static findings: absolute Windows paths, unresolved/mismatched input filenames, unpinned package dependencies and no set.seed calls in stochastic scripts. Numerical reproduction is not approved until these are resolved.
- Reports and exports: datasets/open-data-2022-plus/validation/18142145/ and datasets/open-data-2022-plus/validation/18142127/.
- CI run 50026754709 SUCCESS; workbook profile, static-code-audit.json/MD and the 1,062-row refinery-ID crosswalk were generated; zero unmatched IDs. This source is refinery/process-unit context, not HEN stream data.


## 10. Correction — 1,240-day refinery preheat-train measurements (source lineage audited)

- The existence of published industrial measurements is confirmed by Lozano Santamaria & Macchietto (2020), *Processes* 8(12), 1623, DOI 10.3390/pr8121623: daily-average plant flow and stream-temperature measurements over 1,240 days for the hot end of a real refinery preheat train (five exchanger units, four double-shell units, nine shell-level model units).
- The 2021/2022 dynamic-model assessment independently repeats the 1,240-day measurement coverage. The 2010 Coletti Imperial College thesis documents model validation against plant data from four units in two refineries over 4–16 months.
- Important correction to earlier wording: the 1,240-day measurement history is not merely an unverified dataset lead; its use in published industrial case studies is confirmed.
- The complete raw historian export, row-level tag dictionary, refinery identity and redistribution permission were not found in the inspected public records. Therefore status remains **published industrial measurement evidence; raw file not acquired; reuse permission not established**.
- Do not digitize figures and label them as raw data, and do not conflate this nine-shell case with the separate three-year, 26-exchanger refinery dataset reported by Trafczynski et al. (2023).
- Detailed lineage and acquisition requirements: `literature/1240-DAY-REFINERY-DATA-LINEAGE-AUDIT-2026-12-17.md`.


## 11. 26-exchanger refinery dataset lineage correction

- The 2021 Applied Thermal Engineering paper (DOI 10.1016/j.applthermaleng.2020.116103) reports three years of historical operating measurements from a real CDU HEN with 26 shell-and-tube exchangers processing 220 kg/s crude.
- The 2023 Renewable and Sustainable Energy Reviews paper (DOI 10.1016/j.rser.2022.113072) explicitly reuses the same three-year 26-unit HEN measurement basis and the least-squares fouling-monitoring method from the 2021 study. These are one industrial dataset family, not two independent datasets.
- Fouling thermal resistance is inferred from process measurements / calculated overall heat-transfer coefficients; it is not a direct sensor channel. Hypothetical or optimized cleaning schedules and simulated savings are counterfactual model outputs, not observed field outcomes.
- **Superseded by Section 18 and Section 19 erratum:** the 2018 CET five-year E05/E09/E25 records are linked with high confidence to the same Polish CDU physical-network family described in 2011; exact row/date overlap with the 2021/2023 three-year all-26 archive remains unresolved.
- A 2025 five-case HEN cleaning-optimization paper is model-based and must not be counted as five new plant datasets.
- Detailed source-level findings and author data-request fields: `literature/26-EXCHANGER-REFINERY-DATA-LINEAGE-AUDIT-2026-12-17.md`.


## 18. Polish CDU 26-exchanger lineage reconciliation — 2011–2025

- Added full cross-publication audit: `literature/POLISH-CDU-26-EXCHANGER-LINEAGE-RECONCILIATION-2011-2025-2026-12-17.md`.
- Markowski & Trafczynski (2011) describes a 220 kg/s, approximately 150 MW, 26-unit floating-head shell-and-tube CDU HEN; its network drawing includes E-05, E-09 and E-25.
- Trafczynski et al. (2018) reports five years of operating evidence for E25/E09/E05 at a 220 kg/s CDU, in two windows (2006-08-15–2009-05-07 and 2009-06-10–2011-10-04), separated by cleaning. The shared capacity, equipment construction and exact tag matches establish high-confidence physical-network-family linkage with the 2011 anchor.
- The 2021 and 2023 studies are one three-year, 26-exchanger data family; 2023 explicitly reuses the 2021 measurement-aided method/data basis. Their publication count must not be mistaken for two independent datasets.
- The exact calendar/row-level overlap between 2018's two-window E05/E09/E25 data and the 2021/2023 three-year all-26 archive remains unresolved because full dates and a tag crosswalk for the latter are not public.
- The 2022 26-exchanger scheduling article is a modeled case (800 t/h Ural crude, estimated properties and explicit economic assumptions); no separate raw historian export is established.
- The 2025 five-case metaheuristic paper contains modeled HEN configurations; S1 describes programming logic and S2 case-study parameter values, not five new industrial historian datasets.
- No raw Polish CDU historian CSV was acquired in this pass. No author contact was sent. Data-use/redistribution permission remains unconfirmed.
- Status: source-level lineage reconciliation completed; raw data acquisition and exact period crosswalk remain OPEN.


## 19. Tehran Oil Refinery 2012 — industrial fouling DCS evidence

- Primary study: Kashani et al. (2012), *Dynamic crude oil fouling prediction in industrial preheaters using optimized ANN based moving window technique*, DOI 10.1016/j.cherd.2011.10.013.
- Full-text technical audit: `literature/TEHRAN-2012-INDUSTRIAL-FOULING-DATASET-AUDIT-2026-12-17.md`; comparative review row FOU-05.
- Asset: one industrial shell-and-tube preheater represented by two 6 m shells in series in the southern CDU of Tehran Oil Refinery; nominal refinery throughput 120,000 bbl/day.
- Five plant DCS signals: shell-side iso-feed inlet/outlet temperatures, tube-side crude inlet/outlet temperatures, and tube-side crude volumetric flow. Sampling every 2 h over approximately six months / 185 relative days. Exact row count and absolute calendar dates are not reported.
- Three online ANN inputs: crude volumetric flow, crude inlet temperature and iso-feed inlet temperature. Target Rf is calculated from thermal/process variables and combines both shell-side and tube-side fouling; it is not an independent direct fouling measurement.
- Operational flags extracted: days 145–146 exchanger removed for welding (not a cleaning/reset event); days 176–177 iso-feed flow signal absent because the sensor was unplugged.
- All nine training/prediction window MRE combinations and model configuration have been transcribed into the audit.
- This is a separate industrial refinery evidence family relative to the Polish CDU and Rijeka families; publication does not provide an open raw DCS CSV.
- No raw Tehran DCS file was downloaded or committed. Exact rows, absolute timestamps, tag dictionary, calibration history, cleaning records and data reuse/redistribution permission remain unconfirmed.
- Status: full accessible article technical extraction completed; source-data acquisition remains OPEN.

### Erratum to the earlier Polish-lineage note

Section 11's original statement that the 2018 five-year study's physical network identity was unestablished is superseded by Section 18 and the dedicated cross-publication audit. The 2011 and 2018 papers share the 220 kg/s CDU, 26-unit floating-head shell-and-tube network fingerprint and exact E05/E09/E25 equipment tags. The remaining unresolved point is only the exact date/row overlap between the 2018 five-year E05/E09/E25 windows and the 2021/2023 three-year all-26 archive.


## 20. Malaysia refinery CPT 2007 — 996 × 44 industrial operating dataset

- Primary source: Radhakrishnan et al. (2007), *Heat exchanger fouling model and preventive maintenance scheduling tool*, DOI 10.1016/j.applthermaleng.2007.02.009.
- Detailed audit: `literature/MALAYSIA-2007-REFINERY-FOULING-DATASET-AUDIT-2026-12-17.md`; comparative review row FOU-06.
- One selected exchanger from an 11-unit, 66.5 MW Malaysian refinery CPT. Data Set A: 996 daily-average observations × 44 variables, 2002-05-20–2005-02-16; 63 PCA outliers removed, 933 retained for model development.
- Data Set B: 2005-02-17–2005-06-09, later period used for model-drift testing; exact row count is not reported.
- Reported history includes mechanical cleaning/turnaround, shell-side hot melting with incomplete recovery, further degradation and a later confirmed CDU operating change.
- Original model split is random 50/40/10, not an untouched chronological validation. This limitation is recorded explicitly.
- No raw CSV, exact Data Set B row count, tag dictionary, source preprocessing scripts or redistribution licence was acquired.
- Status: detailed full-text technical extraction completed; source-data acquisition remains OPEN.

## 21. Japan four-refinery plant-data family — 2022

- Primary source: Kansha et al. (2022), *Fouling Management in Crude Oil Heat Exchangers using Plant Data*, DOI 10.3303/CET2294156.
- Detailed audit: `literature/JAPAN-FOUR-REFINERIES-2022-INDUSTRIAL-FOULING-DATASET-AUDIT-2026-12-17.md`; comparative review row FOU-04.
- Actual plant data acknowledged from Cosmo Oil, ENEOS, Idemitsu Kosan and Taiyo Oil; four anonymized refinery sites A–D.
- Table 1 reports 31 data sets total: A=14, B=12, C=3, D=2. These are source-reported operating data sets, not row counts, number of individual exchangers, or 31 independent refinery sites.
- Target assets are the last/highest-temperature shell-and-tube exchangers before the furnace. Available variables are described generally as inlet/outlet temperatures and flow; U and Rf are derived; cumulative processed crude volume since cleaning is Psum.
- Rf is defined conventionally as 1/U−1/U0 and, to avoid uncertainty in induction periods, the paper also tests Rf≈1/U. Linear model: Rf=aPsum+b; cleaning threshold Rf,max=0.01 m²·h·K/kcal (~8.6×10⁻³ m²K/W).
- Correlation magnitudes between U and cumulative processed volume: A 0.776–0.953 (negative sign); B 0.692–0.950; C 0.723–0.848; D 0.856–0.903.
- Cleaning-timing validation is limited to seven threshold-crossing data sets from refinery A. Option 1 had three predictions within ±10%; Option 2 had six within ±10%, one >±20%. One non-monotonic Rf drop created a large forecast error.
- Raw row counts, sampling cadence, calendar date ranges, tag dictionary, detailed cleaning logs, company-to-refinery mapping and redistribution permission are not public in the article. No raw plant data were acquired.
- Status: full six-page source reviewed and quantitative tables extracted; author/company raw-data access remains OPEN.


## 22. Brazil 2025 — 25-exchanger, 57,225-record field dataset claim

- Primary source: Soares et al. (2025), *Journal of Bioengineering, Technologies and Health* 8(4), 363–369, DOI 10.34178/jbth.v8i4.523.
- Detailed audit: `literature/BRAZIL-2025-25-EXCHANGER-INDUSTRIAL-DATASET-AUDIT-2026-12-17.md`; comparative review row FOU-37.
- Article reports one southeastern Brazilian refinery, 25 shell-and-tube HXs in seven branches, and 57,225 CSV records from 2014-09-01 to 2021-07-25. The raw CSV is not made public and is described as confidential.
- Signals named in the paper: hot/cold inlet/outlet temperatures, hot/cold flow rates, operational U coefficients and Rf target. Full data dictionary, Rf equation, units, row allocation by exchanger and sample cadence are not disclosed.
- Data preprocessing order in paper: remove Rf≤0; build X from all non-Rf fields; apply MinMaxScaler then StandardScaler; subsequently split 80/20. Train-only scaling is not documented and possible test leakage is flagged.
- 80/20 split is not described as chronological. LSTM/Hybrid model diagrams show sequence dimension 1; true multi-time-window design is not documented.
- Reported R²: DNN 0.3049, LSTM 0.29458, Hybrid 0.29720. Do not interpret as strong predictive validation.
- U fields are predictor variables but their relationship to target Rf is not specified; target circularity remains an unproven but material risk requiring author clarification.
- A related 2023 Brazilian real-CDU study by Apio et al. is known, but a shared refinery, process tags or historian archive have not been established. Keep their lineage separate pending evidence.
- No raw CSV was downloaded or committed. No author contact was sent. Data licence/reuse permission remains unknown.
- Status: full seven-page article extraction and methodological audit completed; raw data acquisition remains OPEN.


## 23. TÜPRAŞ İzmir — linked DHP/CDU fouling-monitoring program (2011–2013)

- Detailed lineage audit: `literature/TUPRAS-IZMIR-2011-2013-INDUSTRIAL-FOULING-LINEAGE-AUDIT-2026-12-17.md`; comparative review row FOU-38.
- 2011 DHP application: TÜPRAŞ İzmir, E-2 four-shell S&T installation; calculated Rf trend over 1,710 days. The paper discloses 45 feasible hourly observations only for the first two days used to fit the clean Uc baseline, not the full-series count. Full cadence/absolute start-end dates/raw tags are not disclosed.
- 2013 CDU application: two trains with 18 numbered positions E-1–E-18; real-time inlet/outlet temperature indicators on both shell/tube sides; operational vs simulated clean outlet-temperature plots cover roughly 2011-02-26 to 2012-10-18 (some shorter traces). No raw row count or cadence is published.
- The 2013 AIChE abstract mentions both CDU and DHP uses and is a software-program summary, not an additional data acquisition.
- DHP and CDU are distinct process trains/equipment groups at the same refinery. They are separate physical applications but one site/software lineage.
- Rf is derived as 1/Ud−1/Uc, with Uc modelled from first-two-day operating data / simulated clean process conditions, not direct deposit-thickness measurement.
- No raw historian CSV, tag dictionary, detailed maintenance orders or data-use permission was acquired. No TÜPRAŞ contact was made.
- Status: full source-lineage extraction completed; source-data acquisition remains OPEN.

## 24. Petrobras FoulingTR — multi-site industrial evidence lineage (2005–2024)

- Detailed audit: `literature/PETROBRAS-FOULINGTR-MULTIREFINERY-DATA-LINEAGE-AUDIT-2005-2024-2026-12-17.md`; comparative review row FOU-39.
- FoulingTR integrates PI System process data (flow, pressure, temperature), Petrobras Petrox and HTRI Xist to compare operational/dirty and simulated-clean exchanger performance.
- 2007 Liporace & Oliveira paper: largest Petrobras refinery at 360,000 bpd, 25-HX preheat train deployment; no raw data row count/cadence.
- 2011 Costa et al. HEATMODEL: same 360,000-bpd refinery, 200,000-bpd CDU, one post-desalter exchanger; estimation period 378 points/604 days (Apr2005–Dec2006), prediction period 77 points/245 days (Dec2008–Aug2009), total 455 published points across two separated periods; cadence and raw timestamps not disclosed. Likely same site/program as the 2007 deployment, but exact exchanger tag/row overlap is unconfirmed.
- Separate 2011 environmental/economic paper: three anonymized refinery preheat trains at 190k/105k/308k bpd; time-series spans 2,076/1,250/1,574 days; no raw row counts/cadence or mapping of anonymized sites to the 360k plant.
- 2024 review: 18-year deployment history and >20 distillation units. This is system deployment footprint, not >20 raw independent datasets.
- Rf is computed from process-data/simulation-derived U; no direct deposit mass/thickness sensor. The 455-point series is engineering-derived Rf, not a direct deposit assay.
- No raw PI historian file, full tag dictionary, maintenance work orders, raw timestamps or reuse licence was obtained. No author/Petrobras contact was made.
- Status: source-lineage reconciliation and full-text extraction completed; raw data acquisition remains OPEN.


## 25. Master industrial dataset catalog and lineage register

- Master register: `datasets/INDUSTRIAL-DATASET-CATALOG-AND-LINEAGE-2026-12-17.md`.
- Canonical IDs now separate publication references from evidence/data families (DF-01…DF-20 candidate). This is an evidence taxonomy, not an assertion that all families are statistically independent.
- Register covers Rijeka, Polish CDU, 1,240-day refinery hot-end HEN, Tehran, Malaysia, Japan, Preem and US refinery cases, Algiers, Dologlu, Apio, Brazil 25-HX, TÜPRAŞ DHP/CDU, Petrobras FoulingTR, ENAP Concón, and Coletti's auxiliary 4-unit/two-refinery thesis evidence.
- Publication and dataset counts are kept separate. Explicit duplicate/lineage rules are documented for recurring publications and reused datasets.
- The register distinguishes measured (M), reconciled (R), derived (D), simulated (S) and plot-only (P) evidence. It also records row counts, cadence, time range and units only where the source explicitly reports them.
- No raw refinery historian dataset from the identified literature families was newly acquired in this audit; no relevant data reuse/redistribution licence was confirmed. Raw acquisition remains OPEN.
- Readiness tiers A–X and a 13-point acceptance gate were added, plus required normalized schema and prioritized author/data-owner requests.
- Status: catalog and lineage crosswalk committed; systematic-review screening and raw data access remain open.


## 26. Argentina — Repsol/YPF 18-exchanger CDU preheat-train lineage

- Detailed audit: `literature/REPSOL-ARGENTINA-18-HX-PHT-DATASET-AUDIT-2009-2011-2026-12-17.md`; matrix row FOU-40; master family DF-21.
- 2009 paper describes an Argentine 18-HX crude preheat train containing desalter and flash tower; nine months of refinery operating data were filtered and converted to exchanger fouling-resistance trends.
- Heat-balance acceptance was 30–85% across exchanger records. This is the fraction accepted after filtering/reconciliation, not an overall raw-data availability metric for all signals.
- 2011 SmartPM Case Study 2 explicitly describes an 18-HX REPSOL Argentina network and refers to earlier Ishiyama et al. (2010) for design/network basis. This is a high-confidence related network lineage, but the exact 2009-to-2011 raw-row relationship is not established.
- No exact dates, sample cadence, row counts, raw historian export, complete tag map, cleaning work orders or reuse permission were acquired.
- Status: source lineage and data-quality rules documented; raw acquisition remains OPEN.

## 27. ExxonMobil — seven-train thermal/hydraulic fouling programme

- Detailed audit: `literature/EXXONMOBIL-SEVEN-TRAIN-THERMAL-HYDRAULIC-FOULING-DATA-AUDIT-2016-2017-2026-12-17.md`; matrix row FOU-41; master family DF-22.
- 2017 HEFC paper reports a newer daily thermal/hydraulic phase: 25 crude-side exchangers across two preheat trains over five years.
- After quality filtering, parameter-estimation cohort: 14/25 exchangers, 61/108 potential exchanger-operating-years and 58 run-cycles (102–1,584 days). Separate prediction/validation cohort: 12 exchangers across six trains and 23 run-cycles.
- Earlier thermal-only data came from six trains; the overall programme references seven trains. The 2016 AIChE abstract is a preliminary related presentation, not a second dataset by default.
- Measured inputs include crude-side flow, inlet/outlet temperatures and pressures/pressure drop. Fouling resistances, heat duty, deposit thickness and Ebert–Panchal parameters are derived/modelled.
- No raw historian files, exact row-level coverage, cadence manifest, exchanger IDs, crude assays, rejected-row manifest or permission were acquired.
- Status: full source-level scope and filtering counts extracted; raw acquisition remains OPEN.

## 28. TotalEnergies / HTRI SmartPM — CDU cleaning-schedule project proposal

- Detailed audit: `literature/TOTALENERGIES-HTRI-SMARTPM-CDU-CLEANING-PROJECT-PROPOSAL-AUDIT-2023-2026-12-17.md`; matrix row FOU-42; master family DF-23.
- One anonymous TotalEnergies refinery CDU with direct historian-to-SmartPM connection and advanced data reconciliation.
- Source schematic identifies 12 upstream shell positions and 14 downstream exchanger elements; the cleaning proposal covers 18 shells. These are different counting categories and should not be summed.
- Historian temperatures, flows and pressures are inputs; shell-side Rfo and tube-side Rfi are reconciled/derived outputs. One-, two- and three-campaign plus bypass alternatives are simulated.
- Paper is expressly a project proposal. Do not describe projected cleaning/energy benefits as measured post-implementation savings.
- Site, tags, geometry, raw timestamps, row count/cadence, costs, cleaning results and reuse permission are not public. No author or company contact was made.
- Status: proposal and evidence boundary documented; raw acquisition remains OPEN.

## 29. German refinery thermal-cracking E1–E9 monitoring case

- Detailed audit: `literature/GERMAN-REFINERY-THERMAL-CRACKING-E1-E9-FOULING-DATASET-AUDIT-2015-2026-12-17.md`; matrix row FOU-43; master family DF-24.
- One anonymized German refinery thermal-cracking/visbreaker process; nine numbered exchanger positions E1–E9; approximately one year of stream-temperature and volumetric-flow monitoring.
- SmartPM reconciles/estimates heat-transfer coefficients, wall temperatures, wall shear stresses, heat duty/effectiveness and side-specific Rf; these are not direct sensor values.
- The first 100 days of E1–E4 profiles are excluded due unstable visbreaker operating data. Cleaning markers appear in plots but the paper does not disclose a full work-order table.
- Exact dates, cadence, row count, tag dictionary, geometry, cleaning scope and data-use permission are absent. Do not merge this thermal-cracking application with other SmartPM/PHT cases merely due to shared authors/software.
- Status: one-year evidence, mechanisms and exclusion criteria documented; raw acquisition remains OPEN.


## 30. Esfahan Oil Refinery — 24-preheater field records and deposit-material evidence

- Detailed audit: `literature/ESFAHAN-REFINERY-CRUDE-PREHEATER-FOULING-DATA-LINEAGE-AUDIT-2013-2017-2026-12-17.md`; matrix row FOU-45; canonical related evidence family DF-25.
- 2013 Mozdianfard & Behranvand paper describes 24 crude preheaters in the Esfahan CDU. Temperature records were not available across the full historical period; some conditions were reconstructed/estimated from daily crude throughput and available maintenance history.
- 2015 follow-up studies post-desalter and preflash-drum exchangers over two operating periods using the Ebert–Panchal model; cross-period parameter transfer is not guaranteed.
- 2017 follow-up characterizes one end-of-run fouled tube by SEM/EDX. This is direct deposit-material evidence for the sampled tube, not a row-level label for all 24 preheaters.
- Exact exchanger tags, absolute time ranges, row counts/cadence and cross-paper cycle mapping remain unavailable. No raw historian file or reuse permission acquired.
- Status: source-level refinery-cluster review completed; raw acquisition and asset-level crosswalk OPEN.

## 31. TOTAL Normandy and Grandpuits — SmartPM two-refinery case study (2019)

- Detailed audit: `literature/TOTAL-NORMANDY-GRANDPUITS-FOULING-MANAGEMENT-DATA-AUDIT-2019-2026-12-17.md`; matrix row FOU-44; canonical families DF-26 (Normandy) and DF-27 (Grandpuits).
- One 2019 paper describes two distinct refinery applications. Normandy: post-desalter CDU train with 12 shells/tube inserts, plant performance histories and visual observation of significant shell-side heavy-hydrocarbon deposits during cleaning. Grandpuits: separate CDU train with E31AB plain tube vs E31CD insert comparison and furnace-inlet-pressure/pump-head limitation.
- SmartPM-reconciled fouling resistance, heat-transfer and pressure-drop metrics are derived, not raw direct deposit sensors. Cleaning rankings, 2018 schedule and multi-year energy/net-benefit are modeled scenarios, not realized savings.
- Grandpuits hydraulic analysis is described by authors as preliminary and still under validation.
- Raw row counts, cadence, timestamp windows, complete tags/geometry, cleaning work orders, raw data and use permission remain undisclosed. The 2023 anonymous TotalEnergies SmartPM project cannot be merged to either case without site/asset evidence.
- Status: both case boundaries and source evidence classified; raw acquisition remains OPEN.


## 20. Polish CDU — five-year fouling evidence (Trafczynski et al., 2018)

- Primary source full text reviewed: https://www.aidic.it/cet/18/70/321.pdf; DOI 10.3303/CET1870321.
- The paper reports a Polish CDU processing 220 kg/s REBCO and three selected pre-desalter exchangers: E25, E09 and E05.
- Operating windows: 2006-08-15–2009-05-07 and 2009-06-10–2011-10-04; the selected exchangers were cleaned between periods.
- Source-level findings and evidence classes are archived at `datasets/Polish-CDU-26-exchanger-fouling-2018/`. No raw historian file was acquired; no plotted curves were digitized into pseudo-raw time series.
- 2018 is high-confidence same physical network family as the 2011 26-exchanger CDU anchor. The exact row/date overlap with the 2021/2023 shared three-year all-26 dataset is unresolved.
- Derived/inferred layers: (R_f=1/U_f-1/U_c); wall temperature, velocities and shear stresses are calculated. They must not be labelled as direct sensor channels.
- Acquisition status: published evidence acquired; underlying raw historian, tag dictionary, cadence, quality flags, calibration history, full geometry and cleaning work orders not acquired. Rights for underlying plant data not established.
- CI workflow added: `.github/workflows/validate-polish-cdu-fouling-2018.yml`.


## 21. INA/MOL Rijeka — 2025 single-exchanger fouling evidence

- Primary source: Ujević Andrijić & Rimac (2025), Sensors 25(16), 4936, DOI 10.3390/s25164936; publisher full text https://www.mdpi.com/1424-8220/25/16/4936.
- The article describes 61,170 real plant-history process records at 5-minute intervals, representing slightly more than seven months after overhaul/cleaning; six process channels (four temperatures, two mass flows).
- The article reports four anonymized crude types A–D and lab properties (density, BSW, asphaltene, nitrogen, salt and water). First 5,000 points are the assumed initiation phase; next 1,000 are blind test.
- Article data availability: on request from corresponding authors. No raw historian file received; no author contact/data transfer claimed.
- Existing article PDF remains preserved at `datasets/raw-public-binaries/Papers/Rijeka-fouling-2025/sensors-25-04936.pdf`.
- Related 2022 and 2025 publications acknowledging INA/MOL Rijeka were cross-referenced; exact exchanger/time/row overlap remains unresolved, so do not count as separate independent datasets.
- Dedicated source evidence files: `datasets/INA-MOL-Rijeka-2025/`; audit: `literature/INA-MOL-RIJEKA-REFINERY-FOULING-DATASET-AUDIT-2021-2025-2026-12-17.md`.
- Acquisition status: publication/source evidence acquired; 61,170-row raw historian, timestamps, tag dictionary, lab sample timestamps, cleaning work orders, full HEN topology and written data permission not acquired.
- CI workflow added: `.github/workflows/validate-ina-mol-rijeka-2025.yml`.


## Brazil 2025 — 25-exchanger fouling ML study
- Published evidence package audited and archived: `datasets/industrial-refinery-fouling/BRAZIL-CDU/`.
- Article reports 57,225 records, 25 shell-and-tube exchangers, seven branches and 2014-09-01 to 2021-07-25; the raw CSV remains confidential/not publicly located and count is not independently verified.
- Evidence ledger: 45 source-attributed rows; raw data acquisition: NOT_ACQUIRED; exact cadence, per-exchanger row counts, timestamps, tag dictionary and cleaning events: NOT_DISCLOSED.
- CI runs created: 50066594207 and 50066649220; final outcome must be checked before marking validation PASS.
- Acquisition remains OPEN pending author/data-owner permission and delivery of raw CSV plus data dictionary.


## Audit closure cross-check — Japan, Brazil, Esfahan and TOTAL SmartPM
- Japan 2022 published-evidence CI: PASS, run 50066473857. Raw 31-case files remain unavailable.
- Brazil 2025 published-evidence CI: PASS, run 50066649220. The earlier failed run 50066594207 used a validator assertion corrected in the successful commit; raw CSV remains unacquired.
- Esfahan/EORC lineage: bibliographic DOI correction committed. 2013 DOI 10.1016/j.applthermaleng.2012.08.025; 2015 DOI 10.1016/j.applthermaleng.2015.06.045. Underlying time-series export and exact asset/cycle crosswalk remain open.
- TOTAL Normandy/Grandpuits: conference 2019 and journal 2022 publication lineage cross-referenced; two refinery sites, one related case-study family. Raw historian exports remain unavailable.


## IndustryForge 2023 — Zenodo 23158813

- وضعیت دریافت: آرشیو نسخه 2023_20261003-1738 در مخزن موجود؛ 30/30 checksum و 23 Parquet file تأیید شد.
- محتوای مرتبط با پالایشگاه: 117 facility rows در 24 کشور؛ داده‌ها annual plant-level energy/production/emissions context هستند، نه historian یا stream-level process measurements.
- محدودیت مستندات: data_dictionary.md به build قدیمی 2023_20260815-0517 اشاره می‌کند (4,645 rows/82 columns)، در حالی که آرشیو واقعی 2023_20261003-1738 شامل 4,488 rows/83 columns است.
- محدودیت حقوقی: CC BY 4.0 با third-party notices؛ Concawe-derived refinery identity fields هنوز نیازمند تأیید مجوز هستند؛ خروجی مخزن فقط aggregates را منتشر می‌کند.
- وضعیت: ACQUIRED_AND_CHECKSUM_VERIFIED; ANNUAL_CONTEXT_ONLY; PLANT_IDENTITY_RIGHTS_REVIEW_OPEN; RAW_HISTORIAN_NOT_APPLICABLE.
- گزارش: `datasets/open-data-2022-plus/validation/23158813/QA-REPORT.md`; CI run 50075562206 SUCCESS.
