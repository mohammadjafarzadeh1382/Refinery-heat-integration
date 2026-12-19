# Dataset index

This index separates plant-level evidence from academic benchmarks, derived optimization files and synthetic data.

## Industrial refinery / petrochemical studies

| Folder | What is archived | Important limitation |
|---|---|---|
| `PINCHCO-Case-23-Bandar-Imam` | 6 hot + 10 cold streams; utility data and balance checks | Source describes a simplified grass-roots study; C10 has ~13.044% balance discrepancy |
| `PINCHCO-Case-24-Crude-Fractionation` | 13 streams (11 hot/2 cold); 2 utilities; Tables 24.2–24.4 and Figure 24.5; reduced-grid bands | 13/13 stream-duty checks pass (max residual 0.05 kW); aggregate balance −0.02 kW; Table 24.2 utility/area/TAC arithmetic reproduced; CI 50046880287 SUCCESS; independent HEN synthesis still open |
| `Zawia-refinery-2026` | 3 hot + 4 cold streams, reported mCp, energy-balance validation, retrofit targets/economics | CC BY-NC 4.0; table/prose count inconsistency flagged in README |
| `Kuwait-refinery-CDU-preheat-train-2021` | 8 hot streams + 4 sequential crude-feed stages; 19 exchangers; 16 TBP points; utility targets; detailed Tables 3/4 retrofit area and cost records | Two derived CP values corrected; source Table 4 cost rows are USD 84 below stated total; not raw historian or fouling time series |
| `Canadian-FCC-refinery-2012` | 15 exchanger service rows, operating/economic inputs, utility targets | Simplified plant-based case; mCp not published; non-commercial reproduction with attribution |
| `Azzawiya-refinery-CDU-exergy-2026` | 6 crude preheat exchanger matches, crude CP, rematching scenarios and component-level exergy destruction | Individual hot-side CP values are derived; no exchanger area/U/fouling data |
| `Suez-refinery-ADU-2023` | Aggregate utility, energy-saving, capex and payback results for two CDU operating modes | Supplementary stream table S1 is confidential/not obtained; tables have source inconsistencies |
| `Aramco-Yanbu-VDU-B1001-2022` | Aggregate VDU targets, retrofit scenarios and economics | Table 1 stream data is image-only and not reliably readable |
| `Swedish-refinery-2020` | Site energy totals, 28 aggregation/ΔTmin scenarios, and a structured 212-stream aggregate evidence CSV | Study reports 212 streams, but no detailed row-level file is published; its citation of Preem LYR 2013 indicates a possible shared source that needs a crosswalk |
| `Nynas-refinery-2011` | 22 published stream rows transcribed from Table 5 for the Nynas distillation section, with a duty-reconciliation QA file | Published table transcription, not a raw historian export; source reuse licence not explicit |
| `Preem-LYR-2013` | Reported whole-refinery stream extraction with per-unit worksheets; 31 published Part II 2014 stream rows (ICR 810 + MHC 240); aggregate energy context; partial HCU appendix transcription | Full stream database and supporting PFDs held by CIT remain unreceived; Part II subset is from the Part I inventory, not independent; relation to 2020 Swedish 212-stream rows remains unproven |
| `EPA-2011-Refinery-ICR` | 15 public EPA binaries; Component 1 schema (209 tables/1,010 fields); Component 2 emissions ACCDB schema (one table/350,743 rows/66 fields); 248 ZIP file members hash-verified; selected Component 3 PDF transcriptions | Facility/unit/emissions/stack and selected feed-chemistry context only; not a hot/cold process-stream, exchanger-level HEN or raw Historian dataset |
| `Crude-preheat-train-6H1C-literature-case` | 6 hot + 1 cold, CP, exchanger duties/areas and utility prices | Literature case adopted from prior work; not an independent new plant |
| `refinery-preheat-train-2020` / `independent-historian-validation/REF-X` | Nine exchanger sections; verified 1,240-day measured-data evidence; Figure 15 channel inventory; source dossier and author-request draft | Exact raw/processed 1,240-day historian file remains unavailable; no synthetic reconstruction is substituted |
| `refinery-preheat-train-dynamic-model-2022` | Source and licence information; publisher download links for two original CSV tables | CC BY-NC-ND 4.0: no adapted table transcriptions copied; dynamic time series not public |
| `refinery-fouling-2025` | Published descriptive statistics (6 variables, 61,170 observations each), crude properties, exchanger geometry and a structured source metadata CSV | Raw time series available on request, not stored |
| `industrial-refinery-fouling` | Cross-paper lineage register for Rijeka, REF-X/E04, EORC/Esfahan, Preem/US, Brazil and Petrobras; exact published Rijeka summary tables; per-case acquisition dossiers and author-request templates | Raw Historian time series not publicly obtained; duplicate paper lineages are explicitly flagged |

## Other industrial process and sector-level energy datasets (not plant-level refinery HEN)

| `open-data-2022-plus` | 26 raw files across 6 Zenodo records; 26/26 file sizes, SHA-256 and Zenodo source checksums verified; includes experimental fouling, heat-pump/gas-cooler tests and refinery/industry context | Heterogeneous sources must stay separate; one record is CC BY-NC 4.0; individual scientific audits pending; IndustryForge README/data-dictionary version mismatch flagged |
| `FOULING-EXPERIMENTAL-18755474` | 50,900 pressure-drop records and 86,454 temperature-channel records from Mokrá cement plant test device; normalized time-series and sensitivity exports; 18 fixed-version QA assertions pass | Industrial cement test rig, not refinery; 70 negative pressure readings, 2 extreme temperatures, 71 missing numeric cells, 11 missing timestamps; physical model validation pending |
| `HEATPUMP-VARIABLE-CAPACITY-14258572` | 175 steady-state B0W35/B0W45 test points; normalized charge-group matrix; peer-reviewed heat-pump study | CC BY-NC 4.0 only; Zenodo description says 75 vs article/workbook 175; T06 missing all rows; not refinery/fouling data |
| `SCO2-GASCOOLER-6405324` | 302 steady-state supercritical-CO2 gas-cooler points across 3 HXs and 3 operating modes; derived inlet/outlet deltas | CC BY 4.0; no timestamps; CO2/BPHE benchmark only, not refinery or fouling data; sensor uncertainty mapping pending |

| Folder | Archived status | Limitation |
|---|---|---|
| `Nynas-refinery-2011` | 22 published Table 5 segments, PI ProcessBook averages / HYSYS simulated condensing segments / derived stream-8 CP; 22 rows mapped into 223-row canonical table | Not raw historian; 5B/10B/11B phase-change and segment 8 source-derived CP excluded from sensible check; stream 9 Table5 label conflicts with Figure14; period wording not reconciled |
| `Oilfield-treatment-stabilization-2026` | Tables 1–5 transcribed: 6 streams, 7 Table 2 exchangers, 5 Table 3 entries, energy + economic comparisons; reproducible stream/area/economic QA | Oil-field OPSU, not refinery; not raw historian; Table 4 capacity scale and USD 60 arithmetic mismatch; Table 5 NPV conflicts with narrative; author workbook still needed |
| `EU28-industrial-waste-heat-2020` | Original XLSX, 213 aggregate records across four sectors, 34 refinery process/waste-heat rows across 9 groups; raw-grid exports and sector-sum QA | EU28-scale and generic/anonymized; refinery heat concerns distillation reboilers/condensers, not plant-level HEN streams; no historian/fouling data; uppercase path is a navigation alias only |
| `IndustryHeat-EU-2026` | Zenodo v1.2.0; 56 EU27/member-state final/useful-energy tables, 12 subsectors, 313 process mappings and reproducible archive QA | Macro-level EU27 context only; no refinery subsector or refinery stream/HEN data; 100–400°C cannot be split at 200°C |

## Academic HEN / Pinch benchmark archives

| Folder | Current archive | Interpretation |
|---|---|---|
| `PINCHCO-Benchmarks` | 20 additional case folders, 173 process-stream rows before de-duplication; plus Cases 23/24 elsewhere | Multiple versions, variants and source cases; not 20 industrial plants |
| `PINCHCO-small-network-benchmarks-2018` | Ten 2H/2C examples / 40 streams with normalized source-preserving view, utility/case profiles, SHA-256 inventory and CI QA | Secondary academic compilation; all mCp cells blank, so no independent mCp balance check. Example 03 matches OpenHENS Yee–Grossmann attribution despite Adjiman label; Example 09 shares a 4-stream subset with Case 20; Example 08 base/crisscross are variants over one stream set |
| `PINCHCO-literature-problems-2018` | Seven literature cases / 46 process streams; 7 stream and utility tables, 4 results tables and 1 heat-pump scenario; canonical normalized stream view, SHA-256 inventory and independent QA | Secondary compilation, not plant historian data. Five direct mCp checks pass; two stored derived mCp values in Case 2 are flagged and separately recomputed; 12 near-isothermal streams excluded from sensible-mCp inference |
| `OpenHENS-benchmarks` | 18 CSVs (213 process-stream records: 123 hot/90 cold), one XLSX workbook, immutable raw files, canonical derived stream CSV, case profiles, SHA-256 manifest and independent QA | Mixed sectors; not refinery-only. Three false duplicate-number flags were resolved using composite stream identity; original stream numbering is retained |
| `min-matches-benchmarks` | 51 MUC inputs / 1,537 records, 54 derived MNM instances, 18 GAMS models; interval-residual QA, MUC↔MNM crosswalk, and SHA-256 inventory | Algorithmic benchmark archive, not refinery historian data. 1,750 MNM cascade checks pass; 6 networks omit unused utilities; 3 large-scale MNM have generator provenance but no archived MUC snapshots; 4 GAMS random scripts use clock-based seeds |
- [Scientific suitability and provenance review](min-matches-benchmarks/SCIENTIFIC-SUITABILITY-REVIEW.md): explicitly excludes the suite from counts of real refinery streams, historian observations and industrial validation.

## Sector and synthetic datasets

| Folder | Archived status | Limitation |
|---|---|---|
| `EU28-industrial-waste-heat-2020` | Original CC BY 4.0 XLSX recovered (83,341 bytes; SHA-256 verified) plus preview aggregates | Refinery subset is distillation reboiler/condenser aggregate data, not full stream table |
| `IndustryHeat-EU-2026` | Original v1.2.0 ZIP archived (79,524 bytes; MD5/SHA-256 verified), 62 members extracted, 56 CSVs and 313-row process mapping validated | EU27 sector-level context only; no refinery-specific subsector or stream/HEN data |
| `synthetic-refinery-data/OIL-019-XpertSystems` | 8 original CSVs, 210,820 rows, 30 refinery IDs / 360 units, pinned manifest, structural QA, profile JSON and row-level quality flags | Synthetic CC-BY-NC-4.0 sample only; one FCC conversion value is 102.17%; labels are uncoupled and no industrial validation claim is allowed |
| `continuous-distillation-miniplant-2025` | Original ZIP mirrored once in shared raw-public-binaries (3.56 MB; MD5/SHA-256 and ZIP CRC verified); 45 CSVs / 28 YAMLs; 69,528 timestamped records / 579.4 h; 37 YAML events joined to candidate CSV clock windows | Laboratory mini-plant, not refinery/HEN/fouling. Six exact duplicate rows and one invalid 0.5 advanced label are preserved; 31,047 intervals have minute-only precision ambiguity; 5 event windows have ambiguous calendar days and only 3 have complete perturbation windows for a 1→2→3 phase check |

## Raw refinery data acquisition register

- `RAW-REFINERY-DATA-PRIORITY-REGISTER.csv`: machine-readable list of public, downloaded, partially downloaded and access-gated refinery data sources, with explicit suitability for heat-integration analysis.
- `RAW-REFINERY-DATA-ACQUISITION-REPORT-2026-12-15.md`: documents the EPA Component 3 published-source route. EPA describes 130 submissions, but the current repository transcription contains only 9 selected public facility-average rows plus aggregate tables; it is not the full submission dataset.

## Newly structured published-source evidence (17 December 2026)

- `Oilfield-treatment-stabilization-2026/streams/published-stream-table.csv`: six published OPSU streams transcribed from Table 1; stream 4 source notation “15.373” is separately interpreted as 15,373 kW based on CP×ΔT and remains flagged for author confirmation.
- `Oilfield-treatment-stabilization-2026/processed/published-exchanger-table-2.csv` and `published-exchanger-table-3.csv`: published exchanger/utility entries; independent areas recalculated within 2%.
- `Oilfield-treatment-stabilization-2026/processed/computed-audit.json`: reproducible stream CP/duty and exchanger-area audit; Table 4 scale/arithmetic conflicts preserved.
- `synthetic-refinery-data/OIL-019-XpertSystems/processed/QA-REPORT.md`: structural profile and scientific disposition for the 210,820-row synthetic sample; one impossible conversion_pct value is flagged.
- `IndustryHeat-EU-2026/`: 56 CSV tables, 28 geographic regions and 313 process-to-energy mappings from pinned v1.2.0 archive; macro industrial context only, not HEN streams.

- `OpenHENS-benchmarks/processed/canonical-process-streams.csv`: 213 process streams from 18 immutable source cases, with case profiles, SHA-256 inventory and independent QA; mixed-sector and not refinery-only (CI 49949351813).

## Newly structured published-source evidence (15 December 2026)

- `Swedish-refinery-2020/processed/published-site-energy-evidence.csv`: machine-readable aggregate evidence for the 212-stream refinery case; explicitly not individual stream rows.
- `refinery-fouling-2025/processed/published-source-metadata.csv`: six-channel/61,170-point scope and exchanger geometry metadata; not the chronological raw data.
- `Preem-LYR-2013/processed/published-refinery-energy-context.csv`: published whole-refinery aggregate context; not the underlying workbook.\n- [Preem LYR Part II 2014 subset](Preem-LYR-2013/part-ii-2014/README.md): 19 ICR 810 + 12 MHC 240 stream rows transcribed from Tables 5 and 6; source-literal values and arithmetic QA are recorded. These 31 rows are a published subset of the 2013 Part I inventory, not the full-site workbook or an independent campaign.
- `ACQUISITION-STATUS-UPDATE-2026-12-15.md`: new primary-source verification and remaining access-gated items.

## Normalized research layer

The selected core stream datasets have a canonical unit table and provenance-aware audit under `normalized/`. Temperatures are °C, heat duty kW, heat-capacity flow kW/K, U kW/(m²·K), and mass flow kg/s. Only independently reported Q, CP and temperature values are counted as direct energy-balance checks. See `normalized/README.md` and `normalized/stream-energy-balance-audit-summary-v2.csv`.

## Important interpretation
The number of CSV rows, benchmark instances, streams, exchanger matches and plants are different measures. Never add them together and report the sum as the number of independent industrial datasets. Use the README and source register in each directory to establish the correct data boundary, units, source and reuse rights.


## Additional refinery data source transcription
- [Preem HCU 2015 appendix transcription](Preem-LYR-HCU-2015-transcription/README.md): 19 Table 9.1 stream rows and 32 Table 9.2 temperature measurements. A 19/19 crosswalk shows the Table 9.1 rows are the same ICR/HCU stream set as the 2014 Part II Table 5 (18/19 duties match at 0.1 MW precision); not an independent dataset. Source caveats and unit ambiguity are documented.


## Additional public refinery stream transcription

- `Nynas-refinery-2011/`: 22 published stream records from the Nynas refinery distillation section (Chalmers thesis, Table 5, page 22), with original values preserved and duty-reconciliation flags. This is separate from the still-unavailable full Preem and Swedish stream inventories.


## Additional real-refinery source table transcription

- `Nynas-refinery-2011/`: 22 Table 5 rows from the Nynas distillation section (15 hot, 7 cold), plus non-destructive `mCpΔT` reconciliation flags. Source values are unchanged. This is a published-table transcription and not a historian export.

## Recovered original public workbook

- `recovered-public/eu28-industrial-process-waste-heat.xlsx`: original 83,341-byte Mendeley XLSX recovered and SHA-256 verified. Its refinery entries are reboiler/condenser aggregates, not full stream rows.


## Additional Zawiya CDU source version (2026)

- `Zawiya-refinery-CDU-2026/`: nine published streams (six hot, three cold) for atmospheric-distillation Unit 10; includes the Table 1 transcription and non-destructive CP·ΔT audit. The article identifies the same CDU as Rahouma et al. (2022), so it is a second published data version, not an independent refinery. Do not merge versions before stream-level reconciliation.


## Additional Zawiya CDU source version (2026)

- `Zawiya-refinery-CDU-2026/`: nine published Table 1 streams (six hot, three cold) for atmospheric-distillation Unit 10; includes the source transcription and non-destructive CP·ΔT audit. The article identifies the same CDU as Rahouma et al. (2022), so this is a second published data version, not an independent refinery. Do not merge the versions before reconciling stream definitions and targets.


## Additional Shiraz refinery source (2016)

- [Shiraz-refinery-distillation-2016](Shiraz-refinery-distillation-2016/README.md): seven published process streams (five hot, two cold) and six Table III exchanger schedule entries. QA reproduces stream totals, LMTD/area and cost formula; E129 appears to group A/B/C. Exchanger-side FCP×ΔT residuals up to 1,156.9 kW remain unresolved. Source Q was calculated by the authors from operating inputs, not independently measured duty. See [QA report](Shiraz-refinery-distillation-2016/QA-REPORT.md).


## Zawiya CDU original 2022 source version

- `Zawiya-refinery-CDU-2022-Rahouma/`: original 2022 Table 1 transcription and non-destructive CP·ΔT / cross-publication reconciliation. C-1 and C-2 have material source-table inconsistencies against CP·ΔT and the matching 2024/2026 versions. Same CDU, not a separate refinery; preserve all versions separately.


## Additional named refinery data source — Kaduna VDU (2021)

- `Kaduna-refinery-VDU-pinch-2021/`: 8 PFD-derived Table 1 streams (4 hot, 4 cold); row-level CP×|ΔT| and unit-conversion QA, plus independent shifted-temperature heat-cascade reconstruction at ΔTmin=10°C and 25°C. All Q values remain formula-derived/non-independent; source target residuals and TAC/date inconsistencies are documented.


## Energy-balance audit update (16 December 2026)

- [Consolidated energy-balance control and data-quality audit](normalized/ENERGY-BALANCE-CONTROL-AND-DATA-AUDIT-2026-12-16.md) documents the formulas, evidence classes, row-level status counts, source inconsistencies and corrected Kaduna audit.
- The current detail contains 180 rows: 137 direct arithmetic checks, 42 derived/non-independent rows and 1 missing/other prerequisite. These are not independent plant-historian validations.
- Kaduna VDU's earlier reconciliation had a column-mapping error involving shifted temperatures. Both the normalized row audit and source-specific QA CSV were corrected using original CP and unshifted endpoints. All eight Q values remain derived by the source formula.
- PINCHCO Case 23 C10 (13.0444%) and Zawiya CDU 2022 C-1/C-2 (approximately 11.63% and 4.42%) remain flagged; no source values were silently changed.


## Master provenance and QA record

- [Master data acquisition, provenance and QA log (16 December 2026)](DATA-ACQUISITION-AND-QA-MASTER-LOG-2026-12-16.md): consolidated source inventory, archived files, normalized and benchmark counts, acquisition history, energy-balance findings, known corrections and outstanding access requests.
- [Energy-balance control and data-quality audit](normalized/ENERGY-BALANCE-CONTROL-AND-DATA-AUDIT-2026-12-16.md): equations, row-level status breakdown, flagged discrepancies and Kaduna correction details.

- [180-row energy-balance audit rerun](normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md): recalculated all 180 archived rows and documents the Case 15 provenance correction; fresh PDF re-transcription of every source group remains incomplete.

- [180-row energy-balance audit rerun](normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md): recalculated all 180 archived rows, with Case 15 and Case 22 CP cross-source provenance explicitly documented.

- [Recalculated 180-row audit CSV](normalized/stream-energy-balance-audit-rerun-2026-12-16.csv) and [19-dataset summary](normalized/stream-energy-balance-audit-rerun-summary-2026-12-16.csv) provide the machine-readable rerun outputs.


## Independent refinery historian validation

- [Historian validation acquisition status](independent-historian-validation/HISTORIAN-INDEPENDENT-VALIDATION-STATUS-2026-12-16.md): current result is blocked because no authorized raw timestamped historian panel has been received; no independent validation metrics are claimed.
- [Execution protocol](independent-historian-validation/VALIDATION-PROTOCOL.md): intake, timestamp/tag QA, physical reconciliation, chronological testing and reporting requirements.
- [Empty raw-data intake schema](independent-historian-validation/HISTORIAN-RAW-DATA-SCHEMA.csv): schema only; contains no fabricated records.


## REF-X refinery preheat-train source (16 December 2026)

- [REF-X acquisition record](independent-historian-validation/REF-X/README.md): official Imperial thesis record, DOI, related 2022 publication, reported 1,240-day / 22-channel measurement scope, source links, data-boundary cautions and acquisition checklist.
- The thesis PDF was identified but could not be downloaded/mirrored in this work session. The raw timestamped historian panel is not yet in the repository; no independent validation metrics are claimed.


## EPA ICR archive QA update — 17 December 2026

- Verified 15 original public EPA binaries in the manifest: one Component 1 ACCDB, three Component 2 ZIP packages and eleven docket memorandum PDFs.
- Dedicated validator and GitHub Actions workflow passed: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49936180557.
- See EPA-2011-Refinery-ICR/QA-REPORT.md for exact availability boundaries; Component 3 workbook and several companion files remain unavailable.


## EU28 workbook extraction QA update — 17 December 2026

- Original Mendeley XLSX preserved unchanged; two worksheet exports, 213 source rows and 62 product/process groups generated.
- Independent all-temperature and 15–200°C sums reconcile with the workbook's five cached formula summaries and the rounded public preview.
- Dedicated workflow passed: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49937681171.
- Detailed scope, values and limitations: EU28-industrial-waste-heat-2020/QA-REPORT.md.


## IndustryHeat-EU v1.2.0 acquisition and QA — 17 December 2026

- Original Zenodo archive is now committed and checksum-verified; 62 members, 56 data tables, 313 process mappings.
- EU27 final energy total: 2,222.588337 TWh; useful energy total: 1,266.026254 TWh. Chemicals useful energy: 299.707184 TWh.
- Citation DOI discrepancy documented; use version DOI 10.5281/zenodo.22728673, not the stale embedded v1.0.0 DOI.
- Dedicated workflow passed: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49938852294.
- See IndustryHeat-EU-2026/QA-REPORT.md. This dataset is supporting EU27 energy context, not a refinery stream-level/HEN/fouling dataset.


### EPA 2011 Refinery ICR — schema review update (17 December 2026)

- The public Component 1 ACCDB has a read-only schema inventory: 209 user tables, 1,010 field definitions, zero inventory errors; no database row values were exported.
- It contains useful process-unit, throughput, heater, boiler/steam, cooling-water and fuel-consumption context fields. The schema did not identify a complete stream-level HEN, exchanger-level network or timestamped historian structure.
- Dedicated schema CI [49959125872](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959125872) and EPA archive CI [49959101862](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959101862) passed.
- Detailed interpretation: [EPA Component 1 schema suitability review](EPA-2011-Refinery-ICR/component1-schema/SCIENTIFIC-SUITABILITY-REVIEW.md).


### Kaduna VDU pinch case QA update — 17 December 2026
- [Scientific suitability review](Kaduna-refinery-VDU-pinch-2021/SCIENTIFIC-SUITABILITY-REVIEW.md).
- [Generated row-level validation report](Kaduna-refinery-VDU-pinch-2021/validation/VALIDATION-REPORT.md).
- [Independent PDM target reconstruction](Kaduna-refinery-VDU-pinch-2021/validation/PDM-TARGET-RECONCILIATION.md) and [machine-readable comparison](Kaduna-refinery-VDU-pinch-2021/validation/pdm-target-reconstruction.csv).
- The source stream duties are formula-derived, not independent measurements. The PDM utility reconstruction is close but not exact; the TAC discrepancy (1.662 vs 1.663 million USD/year) and received/accepted date chronology issue are preserved.


### Kuwait CDU preheat-train source and QA update — 17 December 2026
- [Scientific suitability review](Kuwait-refinery-CDU-preheat-train-2021/SCIENTIFIC-SUITABILITY-REVIEW.md).
- [Source transcription QA report](Kuwait-refinery-CDU-preheat-train-2021/validation/QA-REPORT.md).
- [Retrofit area/cost reconciliation](Kuwait-refinery-CDU-preheat-train-2021/validation/RETROFIT-COST-RECONCILIATION.md).
- New public appendix transcription: [16-point crude assay TBP table](Kuwait-refinery-CDU-preheat-train-2021/processed/crude-assay-tbp.csv).
- Two repository-derived CP fields (H8 and C1-HEN1) were corrected against the documented |ΔH|/|ΔT| calculation; old values are preserved in the audit CSV. Detailed Table 3/4 cost and area checks retain source arithmetic discrepancies rather than correcting the paper silently.
- CI: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49961913581 — SUCCESS.


- [Nynas scientific suitability and provenance review](Nynas-refinery-2011/SCIENTIFIC-SUITABILITY-REVIEW.md).
- [OPSU 2026 scientific suitability review](Oilfield-treatment-stabilization-2026/SCIENTIFIC-SUITABILITY-REVIEW.md).

- [Open thermal/process collection acquisition QA](open-data-2022-plus/COLLECTION-QA-REPORT.md).

- [Zenodo 18755474 fouling data quality report](open-data-2022-plus/validation/18755474/DATA-QUALITY-REPORT.md).

- [Zenodo 14258572 heat-pump data quality report](open-data-2022-plus/validation/14258572/DATA-QUALITY-REPORT.md).

- [Zenodo 6405324 sCO2 gas-cooler data quality report](open-data-2022-plus/validation/6405324/DATA-QUALITY-REPORT.md).

## Algiers refinery fouling evidence family — 2026-12-17

- [Algiers refinery evidence-family record](industrial-refinery-fouling/ALGIERS-REFINERY/README.md): E101 CBA/FED, E102 and 2019 E101 CBA lineage; literature-derived metadata only, no raw historian.
- [Source lineage review](industrial-refinery-fouling/ALGIERS-REFINERY/SOURCE-LINEAGE-REVIEW-2026-12-17.md): five-publication audit, exact 2019 cross-paper period, flow-range mismatch and 10^3 reciprocal-U unit-basis issue.
- [Data availability and request status](industrial-refinery-fouling/ALGIERS-REFINERY/DATA-AVAILABILITY-AND-REQUEST-STATUS.md): no raw rows acquired; request remains DRAFT / NOT SENT.

Case 24 full QA: `PINCHCO-Case-24-Crude-Fractionation/validation/PREPROCESSING-AND-BENCHMARK-QA-REPORT.md`; the original PINCHCO PDF remains linked, not mirrored.


## Current dataset inventory and evidence coverage

The authoritative 47-record inventory, folder-alias crosswalk, review-status counts, raw time-series availability and independent refinery-Historian gap are documented in [`research-management/DATASET-COVERAGE-AUDIT-2026-12-17.md`](research-management/DATASET-COVERAGE-AUDIT-2026-12-17.md). The master record is [`research-management/MASTER-DATASET-REGISTER.csv`](research-management/MASTER-DATASET-REGISTER.csv). A CLOSED evidence-review status does not mean raw Historian acquisition or independent validation is complete.


## Open industrial Historian and process time-series source register

- `open-industrial-historian/` contains an eight-entry acquisition register covering refinery DCS, chemical/potash plant historians, offshore oil-and-gas operations, well-production time series and a laboratory mini-plant.
- These sources are not interchangeable with refinery heat-exchanger or fouling Historian data. In particular, Petrobras 3W contains real and simulated/drawn instances that require a real-only manifest; Aker BP Valhall is access-gated; Volve is a large multi-file field archive; and the Gelfilter source's Historian origin remains unconfirmed.
- Motor Oil Greece is a refinery compressor DCS source, not a heat-exchanger fouling dataset. Arab Potash and Zhejiang are non-refinery industrial DCS sources.
- TUM continuous-distillation mini-plant data are already archived and checksum-verified under `continuous-distillation-miniplant-2025/`; do not download a second copy.
- No new binary was acquired by the directory-coverage reconciliation. Check the acquisition register and verify licence, checksums and local destination before any future transfer.
- See [open industrial Historian source register](open-industrial-historian/README.md) and [machine-readable acquisition register](open-industrial-historian/ACQUISITION-REGISTER.csv).


## Aggregate refinery QA additions — 17 December 2026

- [Suez ADU 2023 QA report](Suez-refinery-ADU-2023/QA-REPORT.md): reconciles published scenario values, records conflicting source bases and confirms that confidential Table S1 was not acquired. The case is aggregate-only, not raw Historian.
- [Suez scenario recalculation](Suez-refinery-ADU-2023/validation/scenario-recalculation.csv): transparent arithmetic for hot/cold utility savings.
- [Swedish refinery 2020 QA report](Swedish-refinery-2020/QA-REPORT.md): verifies aggregate heat accounting and documents the Preem source-family relationship without claiming row-level overlap.
- [Swedish aggregate reconciliation](Swedish-refinery-2020/validation/aggregate-reconciliation.csv): machine-readable checks of the reported totals. The 212-row stream table remains unavailable.

## INA/MOL Rijeka 2025 — expanded method QA

- [Detailed methodology review](INA-MOL-Rijeka-2025/METHODOLOGY-REVIEW-2026-12-17.md) records the model split, clean-baseline assumption, derived-Rf dependency, missing hydraulic channel and feedstock-alignment limitations.
- [Published metric reconciliation](INA-MOL-Rijeka-2025/model-metric-reconciliation.csv) flags internal differences between the article's frequency tables and narrative claims. These are source-level checks; raw historian and independent validation remain unavailable.

## Cross-publication fouling lineage and source-boundary audit (2026-12-17)

- [Rijeka / Preem / US lineage and deposit-ageing audit](../literature/RIJEKA-PREEM-FOULING-LINEAGE-AND-AGEING-AUDIT-2026-12-17.md) distinguishes three linked Rijeka publications from independent datasets, classifies the 2020 generic 22-shell case as modelled rather than measured, and documents the US event-E date versus Figure 6 axis boundary.
- The 2017 HEFC and journal versions of the deposit-aging paper are one source family, not independent data.
- The exact exchanger and row overlap among the three Rijeka papers remains unresolved; raw Historian data remain unavailable.


## Full directory and QA audit — 17 December 2026

- [Full first-level folder and QA-document audit](FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.md): all 47 first-level directories under datasets/ were inventoried; the current tree contains 1,106 tracked files beneath datasets/.
- [Machine-readable folder coverage matrix](FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv): per-folder README, QA, validator, review-artifact, file-count and byte-count status.
- 47 pre-existing QA-named documents were reviewed; 15 standardized QA/alias reports were added, giving 62 current QA-named artifacts across 46 first-level folders. industrial-case-studies remains a container-only folder; its two child case studies have individual README files and no complete machine-readable stream tables.
- Root README navigation is now present in all 47 first-level folders. Presence of a QA report does not mean scientific acceptance or raw-data validation; see each report's scope and disposition.
- Scientific blockers remain: no authorized raw refinery Historian cohort, no independent cross-refinery validation, unresolved source discrepancies, and source-specific licence restrictions.

## Public refinery source-fit decision — 2026-12-19

- [Comparative scientific suitability review](../research-management/PUBLIC-REFINERY-DATASET-SUITABILITY-REVIEW-2026-12-19.md) covers EORC/Esfahan, Preem LYR, Swedish refinery 2020, EPA ICR, Algiers refinery and synthetic FCCU/OIL-019.
- Recommended roles: EORC for published fouling-behaviour comparison; Preem Part II (31 source-table rows) for limited HEN reproduction; Swedish 2020 for aggregate energy-targeting checks; EPA for context only; Algiers as secondary fouling evidence; OIL-019 for software tests only.
- The EORC 1,256-day series, full Preem workbook and Swedish 212-row stream table remain unavailable as complete public row-level datasets. No raw refinery Historian dataset is claimed acquired.
