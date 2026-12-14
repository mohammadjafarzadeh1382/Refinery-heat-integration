# Dataset and source register

This document records the datasets and technical sources identified for the Refinery Heat Integration research. It deliberately separates directly downloadable datasets from papers that merely report data.

**Status vocabulary**
- **Identified:** source and bibliographic record located.
- **Download verified:** a public downloadable file has been confirmed.
- **Extracted:** data have been transcribed into repository files.
- **Validated:** values, units, and balances have been checked.
- **Not verified:** public raw data availability has not been established.

At repository initialization, the sources below are identified; full extraction and validation remain work items.

---

## 1. PINCHCO Case 24 – Crude Fractionation Unit

- Source title: *Case 24 – Benchmark Solutions for a Crude Fractionation Unit*
- Publisher/source: PINCHCO
- PDF: https://www.pinchco.com/images/site/case24-benchmarksolutionsforacrudefractionationunit.pdf
- Downloads page: https://pinchco.org/en/pinch-analyse/downloads.aspx
- Data type: steady-state process-stream benchmark for pinch analysis and heat-exchanger network synthesis.
- Reported stream set: 11 hot streams and 2 cold streams.
- Hot streams named in the source summary: VR1, VR2, LCR, SR-Quench, HVGO, LGO, HGO, MCR, Kerosene, TCR, LVGO.
- Cold streams: Crude 1 and Crude 2.
- Reported fields include supply/target temperatures, heat duty, shifted temperature difference, corrected overall heat-transfer coefficient (U f), heat-capacity flow rate (mC_p), utility costs, and exchanger cost assumptions.
- Cost assumptions reported: heating utility 100 $/kW-year; cooling utility 10 $/kW-year; exchanger cost expression 25,000 + 55 × Area $/year.
- Illustrative values transcribed from the source review (not a complete extract):
  - VR1: 360 → 290 °C; 2,786.7 kW; (mC_p=39.81) kW/K.
  - VR2: 290 → 115 °C; 6,966.8 kW; (mC_p=39.81) kW/K.
  - HVGO: 250.6 → 90 °C; 21,231.3 kW; (mC_p=132.2) kW/K.
  - Kerosene: 170.1 → 60 °C; 3,735.7 kW; (mC_p=33.93) kW/K.
  - Crude 1: 30 → 130 °C; 20,248 kW; (mC_p=202.48) kW/K.
  - Crude 2: 130 → 350 °C; 63,782.4 kW; (mC_p=289.92) kW/K.
- Intended use: primary refinery benchmark for composite curves, pinch targeting, HEN synthesis, utility minimization, exchanger area/cost analysis, and benchmark reproduction.
- Limitations: this is a published benchmark case, not a time-resolved DCS/historian dataset. The stream table alone does not provide complete compositions, pressures, thermodynamic property packages, exchanger geometry, pressure drops, or all equipment details needed for a rigorous whole-unit process simulation.
- Status: source identified; complete PDF archival, full table extraction, and independent validation pending.

## 2. PINCHCO Case 23 – Bandar Imam Aromatics Plant

- Source title: *Case 23 – Benchmark Solution for the Bandar Imam Aromatics Plant*
- PDF: https://www.pinchco.com/images/site/case23-benchmarksolutionforthebandarimamaromaticsplant.pdf
- Downloads page: https://pinchco.org/en/pinch-analyse/downloads.aspx
- Data type: published steady-state benchmark for a petrochemical aromatics plant.
- Reported stream set: 6 hot streams and 10 cold streams.
- Utilities reported: flue gas, steam, and cooling water.
- Reported fields include supply/target temperatures, heat duties, shifted temperatures, corrected (U f), heat-capacity flow rates, utility costs, and exchanger/network design results.
- The case is described in the literature as relating to the Bandar Imam aromatics complex in Iran. It should be represented as a benchmark/study case with stated simplifications, not as a complete dump of raw plant historian measurements.
- Intended use: second benchmark for independent verification, comparison of HEN optimization results, and evaluation on an Iranian petrochemical case.
- Caution: very large duties appear in the published tables; preserve original units and perform dimensional checks during extraction.
- Status: source identified; full PDF archival, table extraction, and validation pending.

## 3. Swedish oil refinery – 212 thermal streams

- Paper: *Studying the Role of System Aggregation in Energy Targeting: A Case Study of a Swedish Oil Refinery*
- Journal landing page: https://www.mdpi.com/1996-1073/13/4/958
- Data type: industrial case study using refinery process heat data.
- Reported scale: 90 cold streams and 122 hot streams (212 total).
- Reported aggregate heat loads: cold streams 1,226 MW; hot streams 1,372 MW.
- Data collection context: stream and exchanger thermal data were reported as collected with refinery engineers, with the study referring to 2008 operating/design information.
- Intended use: site-wide pinch analysis, energy targeting, system aggregation, and steam/utility integration.
- Limitations: publication-level data availability does not establish that a complete machine-readable raw file is publicly downloadable. Verify tables and supplementary files before treating this as a full 212-row reusable dataset.
- Status: paper identified; machine-readable raw dataset not verified.

## 4. Industrial Process and Waste Heat Data for EU28 (Mendeley Data / TNO)

- Dataset landing page: https://data.mendeley.com/datasets/gyxjmvzbx8/1
- DOI: https://doi.org/10.17632/gyxjmvzbx8.1
- Reported publication date: 25 November 2020.
- Reported license: CC BY 4.0 (confirm the current landing-page license and individual file terms before redistribution).
- Data type: industrial process and waste-heat information covering sectors including paper, chemical, refinery, and food industries.
- Reported content: process temperatures and heat demand/waste-heat quantities; some refinery/chemical information relates to reboiler and condenser duties in distillation columns.
- Intended use: waste-heat recovery, heat-pump integration, industrial heat mapping, and screening-level heat integration.
- Limitations: this is not necessarily a complete stream-by-stream HEN dataset for a single refinery. Preserve sector, process, and source metadata for every record.
- Status: landing page identified; files and schema require download audit.

## 5. Refinery preheat-train fouling time series – 2025 study

- Paper: *Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting*
- DOI: https://doi.org/10.3390/s25164936
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC12390047/
- Data type: reported industrial historian time series.
- Reported volume: 61,170 observations, sampled at five-minute intervals, across operating periods separated by an overhaul; the paper reports more than seven months of post-overhaul operation.
- Reported core variables: hot-side inlet/outlet temperatures, cold-side inlet/outlet temperatures, and hot/cold mass flow rates.
- Intended use: fouling detection, predictive modeling, soft sensors, and exchanger performance monitoring.
- Critical availability note: the article's use of industrial data does not prove that the raw 61,170-row dataset is openly downloadable. A public raw-data file was not verified during source discovery. Do not synthesize records and label them as measured.
- Status: paper identified; public raw-data access not verified.

## 6. CDU preheat-train topology, data reconciliation, and measurements

- Paper: *An environment for topology analysis and data reconciliation of the pre-heat train in an industrial refinery*
- DOI: https://doi.org/10.1016/j.applthermaleng.2018.10.081
- Data type: industrial refinery preheat-train measurements and topology/reconciliation case.
- Reported sampling context in source review: approximately three hours of data at five-minute intervals, including measured temperatures and flow rates.
- Intended use: data reconciliation, gross-error detection, preheat-train topology, and operational analysis.
- Limitations: raw measurement file availability must be checked; the paper's reported data should not be assumed to be an unrestricted public dataset.
- Status: paper identified; raw data download not verified.

## 7. Crude-oil preheat train with exchanger geometry

- Research record: *Data reconciliation and gross error detection in crude oil preheat trains undergoing shellside and tubeside fouling deposition*
- University of Manchester research record: https://www.research.manchester.ac.uk/portal/en/publications/data-reconciliation-and-gross-error-detection-in-crude-oil-preheat-trains-undergoing-shellside-and-tubeside-fouling-deposition(62399225-f144-412d-8ae6-423c30b7a4bd).html
- Data type: published case information for a crude-oil preheat train, including stream conditions and exchanger geometry in the reported study.
- Source review noted: crude feed around 194 kg/s at 10 °C; streams include naphtha, kerosene, gas oil, and residue; exchanger descriptions include tube count/length/diameter, area, shell diameter, baffles, utilities, and heat duty. These are review notes and must be checked against the original paper before being used as definitive inputs.
- Intended use: thermal/hydraulic exchanger modeling, fouling studies, and data reconciliation.
- Status: bibliographic record identified; exact tables, downloadable supplementary data, and reuse conditions require verification.

## 8. 10SP1 heat-exchanger-network benchmark

- Original reference: Pho and Lapidus (1973), DOI: https://doi.org/10.1002/aic.690190615
- PINCHCO benchmark/downloads page: https://pinchco.org/en/pinch-analyse/downloads.aspx
- Data type: small HEN benchmark with five hot and five cold streams, heat duties, heat-transfer data, and cooling utility information in the benchmark material.
- Intended use: initial implementation tests, algorithm regression tests, and comparison of HEN synthesis methods.
- Status: source identified; exact benchmark table extraction pending.

---

## Source acquisition and validation checklist

For every source, record:
- exact title, authors, year, journal/publisher, DOI;
- direct landing-page and file URLs;
- download date and file checksum (SHA-256);
- license and redistribution permission;
- original page/table/figure number;
- original units and any unit conversions;
- whether values are measured, simulated, benchmarked, estimated, or synthesized;
- extraction script/version and validation report.

Do not place a paper PDF in this repository unless its license or publisher terms permit redistribution. When redistribution is not permitted, store the citation and stable source URL instead.
