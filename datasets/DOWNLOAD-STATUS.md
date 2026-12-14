# Dataset acquisition status

Updated 15 December 2026.

## Successfully archived structured files

### PINCHCO
- Original Case 23 – Bandar Imam: 16 process streams plus utilities and preliminary energy-balance check.
- Original Case 24 – Crude Fractionation: 13 process streams plus utilities and preliminary energy-balance check.
- Additional Cases 13, 14, 15, 16, 17, 18, 19, 20 Problems 1 and 3, 21, 22 Examples 1 and 2, 25, 26 Examples 1 and 2: 126 transcribed process-stream rows across 15 case directories, plus utility/economic tables where reported.
- Case 13 mid-size is a scale variant related to Case 19 small; Case 15 revisits the 9SP aromatics benchmark; Case 16 revisits Björk–Pettersson; and Case 27 repeats the Case 14 multiple-utility example. These are not independent industrial plants.
- Central guide: `datasets/PINCHCO-Benchmarks/README.md`.
- Original PDF binaries have not been mirrored. Source links and table/page provenance are documented in the central README.

### OpenHENS
- 18 CSV benchmark case files archived unchanged.
- Original `Pinch Practice Problem.xlsx` archived.
- Case manifest, README, source citation and MIT license file included.
- 213 process-stream records by source-file parsing (123 hot, 90 cold); these are benchmark records, not 213 independent plants.

### Imperial minimum-match benchmark archive
- 51 minimum-utility-cost input `.dat` files.
- 54 derived minimum-number-of-matches `.dat` files.
- 18 GAMS model source files.
- Upstream README, Apache 2.0 license, references for the Furman–Sahinidis cases, and upstream revision metadata included.
- Random Grossmann cases are synthetic benchmark instances; matching files are derived representations.

### Additional industrial process case notes
- PINCHCO Case 11: industrial carpet-manufacturing retrofit; only qualitative process/temperature diagrams are available, no complete numerical stream table.
- PINCHCO Case 12: industrial distillation case comparing heat integration, CHP, vapor recompression/heat pump and distillation sequencing; no complete process-stream CSV available.

### Industrial fouling engineering data
- 2020 refinery preheat train: nine exchanger-section rows of geometry/fouling/cleaning data and five economic/furnace parameters, transcribed from Appendices A2/A3.
- 2025 refinery fouling paper: six process-variable summary rows (61,170 observations each), crude properties and exchanger geometry.

### Sector-level context datasets
- EU28 Mendeley 2020: aggregate sector totals transcribed from the public file preview.
- IndustryHeat-EU 2026: metadata and source description archived; original ZIP is not stored.

## Validation warnings / limitations
- Case 24 stream heat duties agree with mCp·|ΔT| to the precision expected from rounded source values.
- Case 23 has discrepancies in C4 (~0.117%), C8 (~0.380%) and especially C10 (~13.044%). The source values are preserved as transcribed; C10 must not be treated as validated until the discrepancy is explained.
- Case 25 utility costs are unusually high; the source itself says the origin is unknown. Do not use these as ordinary economic assumptions without sensitivity analysis.
- Case 18 utility duties are not explicitly listed in Table 18.1.
- Case 26 Example 1 includes condensing/evaporating isothermal process streams; do not calculate sensible-heat mCp from zero temperature change.
- Case 15 table heat-unit header appears inconsistent with the heat-duty magnitudes and mCp values. The recorded values are retained in kW based on dimensional consistency; review against the source before numerical use.
- Case 14 and Case 27 describe the same multiple-utility benchmark and are not independent.
- PINCHCO source documents are publicly accessible, but their tabulated data are not assigned an explicit blanket open-data license on the download page. Verify reuse rights before redistributing beyond research use.

## Raw binaries / row-level records not yet stored
- PINCHCO Case 23 and Case 24 source PDFs.
- Other PINCHCO individual PDF source files.
- EU28 Mendeley 2020 workbook: `Dataset_Industrial_Process_and_Waste_Heat.xlsx`, 81.4 kB, CC BY 4.0; binary transfer endpoint inaccessible in this session. Only aggregate preview values are stored.
- IndustryHeat-EU 2026 ZIP: `industry_heat_eu_v1.2.0.zip`, 79.5 kB, CC BY 4.0; Zenodo record metadata accessible but ZIP transfer endpoint inaccessible.
- Swedish refinery complete 212-row machine-readable table: not verified.
- 2020 refinery preheat train 1,240-day row-level operating series: shown in paper figures, but downloadable CSV not found.
- 2025 refinery fouling 61,170-row series: paper says available on request from corresponding authors.
- CDU preheat-train reconciliation raw measurements: availability not verified.

## No-fabrication rule
Do not fill unavailable raw time series by generating values from summary statistics or graph images. Mark any later synthetic uncertainty/fouling scenarios clearly as synthetic and keep them separate from measured or published source data.
