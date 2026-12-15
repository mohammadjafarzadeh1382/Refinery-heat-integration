# Dataset acquisition status

Updated 15 December 2026.

## Successfully committed to GitHub

### A. Refinery / petrochemical stream and equipment data
- **PINCHCO Case 23 – Bandar Imam:** 6 hot + 10 cold process streams, utility inputs and preliminary balance report. C10 remains unresolved (~13.044% relative mismatch).
- **PINCHCO Case 24 – Crude Fractionation:** 11 hot + 2 cold process streams, utilities and balance report. Rounded sensible-heat balances are consistent.
- **Zawia 2026 – catalytic naphtha reforming:** 3 hot + 4 cold streams with reported CP values, heat duties, pinch targets, area and cost results. Seven balances independently checked (max relative difference 0.00753%). CC BY-NC 4.0.
- **Kuwait CDU preheat train 2021:** 8 hot streams, four serial crude-feed temperature segments, 19 existing exchanger records, energy targets and retrofit economics. Derived crude CP and segment definitions are explicitly labelled. CC BY 4.0.
- **Canadian FCC 2012:** 15 equipment/service rows, utility targets, furnace efficiency, on-stream hours and energy prices. Process-to-process and process-to-utility services remain distinct. Non-commercial reproduction conditions documented.
- **Azzawiya CDU 2026:** six exchanger matches, hot/crude temperature intervals, crude CP, base/S1/S2 exergy destruction and system-level performance. Per-match duties and individual hot-side CP values are derived from published rounded data and labelled derived. CC BY 4.0.
- **Aramco/Luberef Yanbu VDU 2022:** aggregate utility targets and retrofit economics saved. Table 1 is image-based and was not reliably transcribed.
- **Classic 6H1C preheat train:** CP, temperatures, exchanger duties and areas, utility prices, temperature segments and balance check. Source paper states it is adopted from earlier literature; not counted as a new independent plant.
- **Swedish refinery 2020:** site totals and Table 1 energy-target scenarios committed. Paper reports 212 streams (122 hot/90 cold); detailed stream rows are not supplied as a machine-readable file.
- **2020 fouling/cleaning industrial case:** nine exchanger sections with geometry and deposition/removal parameters, cleaning times/costs and economics.
- **2025 refinery fouling study:** published summary statistics for six process variables based on 61,170 observations each, crude properties and exchanger geometry. Raw time series not included.

### B. Other industrial process data (not refinery)
- **Oil treatment/stabilization 2026:** aggregate process-integration results archived. Paper reports 96.4% reduction in heat-energy flow through pinch, 26.4°C higher furnace inlet, 15.1% lower specific hot utility, 19.6% lower specific cold utility and payback up to 9 months. Detailed support data are available on request; do not classify as a refinery.

### C. Academic benchmark data
- PINCHCO Cases 6–10, 13–22, 25 and 26: 20 additional case folders and 173 process-stream rows (counting Case 8 once despite three stream-table variants). The original Case 23/24 directories add 29 rows.
- PINCHCO small HEN examples: ten distinct 2H/2C systems with 40 stream records. Duplicate/related examples are described in the folder README.
- PINCHCO literature problem examples: multiple stream cases including Björk–Westerlund, Barbaro, Ziyatdinov, Ciric–Floudas and an enriched Castillo nitric-acid case. Some mCp values are reported; others are derived and marked.
- OpenHENS: 18 CSV cases and one XLSX practice workbook; 213 stream records (123 hot, 90 cold).
- Imperial minimum-matches: 51 MUC input files, 54 derived MNM instances and 18 GAMS source files. Synthetic/random instances and derivative files are identified separately.

### D. Industrial engineering summaries and wider energy context
- EU28 Mendeley: sector aggregate data from public preview only; original XLSX not transferred.
- IndustryHeat-EU 2026: metadata only; ZIP binary not transferred.
- OIL-019 synthetic refinery sample: metadata only; files not transferred; publisher identifies it as synthetic and discloses major limitations.
- Swedish refinery detailed 212-stream source table: not obtained.
- Zawia/Aramco/OPSU additional article tables with inaccessible images or request-only data: metadata/provenance may be recorded, but no unseen numeric values are invented.

## Validation / data-quality flags
- Case 23 C10: ~13.044% preliminary energy-balance mismatch. Preserve source value; do not treat as validated.
- Case 24: stream duties agree with rounded mCp·ΔT.
- PINCHCO benchmark transcriptions: validation table is `datasets/PINCHCO-Benchmarks/validation/energy-balance-summary.csv`. Some source tables omit mCp, and isothermal/phase-change streams are excluded from sensible-heat checks.
- Case 6 MAGNETS: source Table 6.1 labels heat and U*f in MW-based units, while the narrative/results are kW-scale; unresolved source-unit conflict.
- Case 15: the original heat column unit header appears inconsistent with reported mCp; review against primary source.
- Case 25: utility costs are exceptionally high and their origin is stated as unclear in the source.
- Case 26 Example 1: phase-change streams are not checked with sensible mCp·ΔT.
- Case 9 Castillo nitric-acid: corrected BFW duty for C4 is 493.21 kW in the enriched source transcription; H4/H5/C4/C5 include utility-related services and must not be blindly treated as process streams.
- Azzawiya 2026 exergy case: hot-side CP and individual Q values are derived from Table 1 temperature intervals and the reported crude CP; source assumptions include constant CP, negligible heat loss and pressure drop.
- Kuwait refinery: crude-feed stages are sequential intervals along one physical feed, not independent crude streams.
- Canadian FCC: equipment table includes process-to-utility and utility-to-process rows; maintain classifications.

## Missing source binaries / data that were not downloaded
- PINCHCO Case 23/24 PDFs and other PINCHCO PDFs: public links documented, source binary not mirrored.
- EU28 Mendeley 2020 workbook: `Dataset_Industrial_Process_and_Waste_Heat.xlsx`, 81.4 kB, CC BY 4.0; public file preview read, binary transfer unavailable.
- IndustryHeat-EU 2026 ZIP: `industry_heat_eu_v1.2.0.zip`, 79.5 kB, CC BY 4.0; metadata only.
- Swedish refinery 212-row table: paper says 212 streams, no verified public machine-readable table.
- 2020 refinery fouling 1,240-day row-level measurement series: described/figured, not published as downloadable rows.
- 2025 fouling study 61,170-row time series: authors provide on request.
- OPSU field oil preparation/stabilization stream table: image-based, supporting data available on request; aggregate result only.
- Aramco/Luberef Yanbu VDU B-1001 Table 1: source confirms real historian-based hot/cold stream extraction, but the table is a low-resolution image that could not be reliably transcribed. Aggregate utility and retrofit numbers are stored.
- Zawia/Azzawiya source PDF binaries are not mirrored; structured data/metadata are stored from the accessible article text and tables.

## No-fabrication rule
Do not synthesize missing raw records from summary statistics, graphs or incomplete figures. Future stochastic fouling/operating scenarios must be labelled synthetic and placed in a separate `scenarios/` or `synthetic/` folder.
