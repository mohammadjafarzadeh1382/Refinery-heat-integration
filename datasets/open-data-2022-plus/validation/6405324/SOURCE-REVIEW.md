# Source and scientific-scope review — Zenodo 6405324 supercritical CO2 gas cooler

**Review date:** 17 December 2026  
**Zenodo record/version DOI:** https://doi.org/10.5281/zenodo.6405324  
**Dataset title:** Experimental performance evaluation of supercritical CO2 in brazed plate heat exchangers of the tri-partite gas cooler  
**Creator shown by Zenodo:** Alireza Zendehboudi  
**Associated peer-reviewed article:** “Heat transfer and pressure drop of supercritical CO2 in brazed plate heat exchangers of a tri-partite gas cooler,” *International Journal of Heat and Mass Transfer* (2021), DOI https://doi.org/10.1016/j.ijheatmasstransfer.2021.121641  
**License in acquisition manifest:** CC BY 4.0.

## 1. Physical system and scope

The dataset concerns a CO2 heat-pump / heat-recovery system using three brazed-plate heat exchangers as gas coolers in a tripartite arrangement:
- domestic-hot-water (DHW) reheating;
- space-heating (SH);
- DHW preheating.

The three operating modes are DHW, SH and combined DHW+SH. The associated research investigates the effects of CO2 inlet pressure, CO2 inlet temperature, CO2 mass flow rate, water inlet temperature and water mass flow rate on heat transfer and pressure drop, including buoyancy effects.

This is a supercritical-CO2 thermal-hydraulic heat-exchanger benchmark. It is not a refinery stream dataset, refinery historian, crude-oil fouling dataset or plant HEN case.

## 2. Source and data inventory

- Raw source file: `Tri-Partite Gas Cooler Dataset.xlsx`
- File size: 348,855 bytes.
- Source checksum: MD5 e9b8e5a0e506bb3b6890a2ec5441f76c.
- Repository SHA-256: fbe684f166e5d1c7776e6adc3657af1639e604f4645e16893a4a66790db21198.
- Acquisition manifest records CC BY 4.0.
- The raw workbook is retained unchanged; sheet-level CSV exports and a structural profile are generated under `validation/6405324/`.

## 3. Scientific suitability

**Suitable for:**
- supercritical CO2 heat-transfer and pressure-drop analysis;
- validating heat-transfer correlations for brazed-plate gas coolers;
- thermal-hydraulic model regression and uncertainty studies;
- comparing operating modes DHW, SH and combined DHW+SH;
- benchmarking data-processing pipelines for multi-stream heat exchangers.

**Not suitable for:**
- direct refinery process-stream training or validation;
- crude-oil fouling or coking model validation;
- refinery historian time-series modelling;
- assuming transferability from CO2/BPHE geometry to refinery exchanger geometry without explicit adaptation.

## 4. Required controls

Before calculating heat-transfer coefficients, Nusselt numbers, pressure-drop correlations or comparing model predictions:
1. map each workbook sheet to its gas cooler / operating mode;
2. reconcile every variable's unit and measurement location with the article;
3. extract sensor type and uncertainty from the paper;
4. reproduce the article's heat-duty and heat-transfer equations;
5. preserve separate modes and test conditions; do not combine unlike gas coolers without normalization.

## 5. Reproducibility

- Raw workbook: `raw/6405324/Tri-Partite Gas Cooler Dataset.xlsx`
- Profiler/exporter: `scripts/audit_sco2_gascooler_6405324.py`
- CI workflow: `.github/workflows/audit-sco2-gascooler-6405324.yml`
- Workbook profile: `validation/6405324/workbook-profile.json`
- Human profile: `validation/6405324/WORKBOOK-PROFILE.md`

**Interim disposition:** ACCEPTED AS A PEER-REVIEWED SUPERCRITICAL-CO2 BRAZED-PLATE HEAT-EXCHANGER BENCHMARK; NOT REFINERY OR FOULING DATA.


## 6. Workbook profiling result

- One sheet with 302 data rows and 14 named variables; zero duplicate full rows.
- HX distribution: HX1=105, HX2=92, HX3=105.
- Operating modes: DHW=106, SH=35, DHW+SH=161; pass types: one-pass=216, two-pass=86.
- Unit row and two article citation footnotes were separated from the measurement table.
- Derived inlet/outlet pressure and temperature differences are available in `derived-deltas.csv`; all 302 values in each derived column are non-negative.
- See `DATA-QUALITY-REPORT.md` and `WORKBOOK-PROFILE.md`.
