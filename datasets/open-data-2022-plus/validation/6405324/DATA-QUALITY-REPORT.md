# Data-quality report — Zenodo 6405324 supercritical CO2 tripartite gas cooler

**Review date:** 17 December 2026  
**Zenodo record/version DOI:** https://doi.org/10.5281/zenodo.6405324  
**Associated peer-reviewed article:** Zendehboudi, A.; Ye, Z.; Hafner, A.; Andresen, T.; Skaugen, G. (2021). “Heat transfer and pressure drop of supercritical CO2 in brazed plate heat exchangers of the tri-partite gas cooler.” *International Journal of Heat and Mass Transfer*, 178, 121641. DOI https://doi.org/10.1016/j.ijheatmasstransfer.2021.121641.  
**License in acquisition manifest:** CC BY 4.0.  
**Disposition:** ACCEPTED AS A PEER-REVIEWED SUPERCRITICAL-CO2 BRAZED-PLATE HEAT-EXCHANGER BENCHMARK; NOT REFINERY OR FOULING DATA.

## 1. Workbook inventory

- One XLSX workbook, 348,855 bytes.
- One measurement sheet, 302 data rows and 14 named variables.
- The first row contains headers; the second row contains units and explanatory labels; 302 rows follow.
- Zero duplicate full data rows.
- All 302 rows have numeric values in each of the 10 numeric measurement columns; categorical columns are fully populated.
- Two citation/DOI footnote cells are located outside the 14-column measurement table and are retained as source metadata, not treated as data.
- No timestamp column is present; these are steady-state operating points, not a time series.
- Raw workbook remains unchanged.

## 2. Test-system grouping

The workbook includes three brazed-plate heat exchangers and three operating modes:

| Group | Rows |
|---|---:|
| HX1 | 105 |
| HX2 | 92 |
| HX3 | 105 |
| DHW mode | 106 |
| SH mode | 35 |
| DHW+SH mode | 161 |
| Two-pass | 86 |
| One-pass | 216 |
| **Total** | **302** |

Keep HX identity, operating mode and pass type as separate categorical variables. Do not aggregate all rows into one homogeneous exchanger population.

## 3. Variables and units

- CO2 inlet/outlet temperatures: °C.
- CO2 inlet/outlet pressures: MPa.
- CO2 mass flow rate: kg/s.
- Water inlet/outlet temperatures: °C.
- Water inlet/outlet pressures: MPa.
- Water mass flow rate: kg/s.
- Categorical fields: data-point number, HX no., mode and pass type.

Observed raw ranges:

| Variable | Minimum | Maximum |
|---|---:|---:|
| CO2 inlet temperature (°C) | 26.598 | 100.498 |
| CO2 inlet pressure (MPa) | 7.911 | 10.131 |
| CO2 outlet temperature (°C) | 14.663 | 62.819 |
| CO2 outlet pressure (MPa) | 7.883 | 10.125 |
| CO2 mass flow (kg/s) | 0.02729 | 0.06409 |
| Water inlet temperature (°C) | 10.476 | 57.239 |
| Water inlet pressure (MPa) | 0.1523 | 0.4000 |
| Water outlet temperature (°C) | 21.768 | 86.515 |
| Water outlet pressure (MPa) | 0.1069 | 0.4000 |
| Water mass flow (kg/s) | 0.01606 | 4.18524 |

## 4. Derived inlet/outlet differences

The script generates `derived-deltas.csv` using explicit, reproducible arithmetic:
- CO2 pressure drop = CO2 inlet pressure − CO2 outlet pressure;
- water pressure drop = water inlet pressure − water outlet pressure;
- CO2 temperature drop = CO2 inlet temperature − CO2 outlet temperature;
- water temperature rise = water outlet temperature − water inlet temperature.

| Derived variable | Minimum | Maximum | Mean |
|---|---:|---:|---:|
| CO2 pressure drop (MPa) | 0 | 0.037381 | 0.005863 |
| Water pressure drop (MPa) | 0 | 0.247697 | 0.027475 |
| CO2 temperature drop (°C) | 2.567 | 57.089 | 26.971 |
| Water temperature rise (°C) | 1.302 | 48.682 | 20.259 |

All 302 derived pressure drops and temperature differences are non-negative. These are arithmetic derivations from the workbook's inlet/outlet columns, not separately measured differential-pressure channels.

## 5. Scientific use and limitations

**Suitable for:**
- supercritical-CO2 heat-transfer and pressure-drop model validation;
- testing heat-transfer correlations in brazed-plate heat exchangers;
- comparing DHW, SH and combined DHW+SH modes;
- thermal-hydraulic model regression and uncertainty propagation;
- evaluating sensitivity to CO2 pressure, temperature and mass flow, and water-side operating conditions.

**Not suitable for:**
- direct refinery process-stream training or validation;
- crude-oil fouling, coking or deposition model validation;
- refinery historian time-series modelling;
- assuming transferability from supercritical CO2 and brazed-plate geometry to refinery exchanger geometry without adaptation.

Before calculating heat duty, heat-transfer coefficients, Nusselt numbers or friction factors, map the exact sensor locations and measurement uncertainties from the article. Preserve separate HX and mode labels in all derived datasets.

## 6. Reproducibility

- Raw workbook: `raw/6405324/Tri-Partite Gas Cooler Dataset.xlsx`
- Profiler/exporter: `scripts/audit_sco2_gascooler_6405324.py`
- CI workflow: `.github/workflows/audit-sco2-gascooler-6405324.yml`
- Workbook profile: `workbook-profile.json`
- Machine validation: `validation-summary.json`
- Sheet export: `Sheet1.csv`
- Derived inlet/outlet differences: `derived-deltas.csv`
- CI run: 50018044750 — SUCCESS.

**Final gate:** CLOSED FOR 302-ROW STRUCTURE, GROUP COUNTS AND DERIVED INLET/OUTLET DIFFERENCES; OPEN FOR SENSOR-UNCERTAINTY MAPPING AND INDEPENDENT CORRELATION REPRODUCTION; NOT REFINERY/FOULING.
