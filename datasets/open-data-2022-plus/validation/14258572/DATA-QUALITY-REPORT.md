# Data-quality report — Zenodo 14258572 variable-capacity heat-pump experiments

**Review date:** 17 December 2026  
**Zenodo record/version DOI:** https://doi.org/10.5281/zenodo.14258572  
**Concept-level DOI shown in repository metadata:** https://doi.org/10.5281/zenodo.14258571  
**Peer-reviewed article:** Ortega, I.; Sieres, J.; Cerdeira, F.; Álvarez, E.; Santos, J.M. (2024), *Science and Technology for the Built Environment*, 30(6), 611–625. DOI https://doi.org/10.1080/23744731.2024.2312798.  
**License:** CC BY-NC 4.0 — non-commercial use only.  
**Disposition:** ACCEPTED AS A PEER-REVIEWED VARIABLE-CAPACITY HEAT-PUMP BENCHMARK FOR NON-COMMERCIAL THERMAL-MODEL TESTING; NOT REFINERY OR FOULING DATA.

## 1. Source and experimental design

The study concerns a brine-to-water heat pump using R410A, a variable-speed scroll compressor, an electronic expansion valve and brazed-plate heat exchangers. The two test families are:
- B0W35: brine inlet 0°C and condenser water temperature levels 30/35°C.
- B0W45: brine inlet 0°C and condenser water temperature levels 40/45°C.

The refrigerant charge was swept from approximately 1.15 to 1.50 kg, about 50 g per step. Compressor speed was varied within the manufacturer's operating envelope. Experiments were carried out at steady state.

The article reports 175 different testing conditions. Zenodo's description says “75 experiments”; the archived workbook contains exactly 175 data rows, split into 96 B0W35 and 79 B0W45 rows, matching the article's 175 test conditions. The 75-versus-175 wording is therefore a source-metadata discrepancy; the workbook and article agree at 175.

## 2. Workbook structure and exports

- One raw XLSX workbook, 46,133 bytes.
- Two sheets: B0W35 (96 rows) and B0W45 (79 rows).
- 175 total test-condition records.
- 32 columns in each sheet, including two blank separator columns between grouped headings.
- Zero duplicate full rows.
- Eight refrigerant-charge levels per sheet: 1.149, 1.206, 1.252, 1.311, 1.353, 1.399, 1.452 and 1.504 kg.
- Charge is written only at the start of each group in the raw sheet. The normalized matrix contains both the original raw charge cell and an explicitly labelled within-sheet forward-filled charge value. The raw workbook and per-sheet CSV exports preserve the original blanks.

Exports:
- `B0W35.csv` and `B0W45.csv`: per-sheet source-row-preserving exports.
- `normalized-test-matrix.csv`: combined 175-row matrix with charge-group forward-fill, while retaining raw charge cells.
- `workbook-profile.json` and `WORKBOOK-PROFILE.md`: structural profile.
- `validation-summary.json`: fixed-version QA results.

## 3. Variables and units

The workbook headers carry units directly:
- Charge [kg], compressor speed Ncomp [rev·min⁻¹], atmospheric pressure Patm [bar].
- P01–P07 gauge pressures [barg].
- T01–T07 temperatures [°C].
- F01 mass flow [kg·h⁻¹], D01 density [kg·m⁻³], J01 compressor electric power [kW].
- T11–T13 and T21–T22 temperatures [°C].
- F11, F12 and F21 volumetric flow rates [L·min⁻¹].
- PD11 and PD21 pressure drops [mbar].

The paper's Figure 1 maps sensor numbering and position; Table 2 documents sensor types and measurement accuracies. The exact sensor-location and uncertainty mapping must be attached before calculating derived COP, heating capacity or uncertainty intervals.

## 4. First-pass numerical ranges

| Variable | B0W35 range | B0W45 range |
|---|---:|---:|
| Refrigerant charge (kg) | 1.149–1.504 | 1.149–1.504 |
| Compressor speed (rpm) | 1,972–6,995 | 2,079–6,249 |
| Atmospheric pressure (bar) | 0.9469–0.9830 | 0.9533–0.9816 |
| Discharge-side pressure group P02–P05 (barg) | approx. 20.14–25.91 | approx. 25.74–30.36 |
| Compressor power J01 (kW) | 0.860–3.699 | 1.168–3.584 |
| F01 mass flow (kg/h) | 38.7–164.7 | 36.8–132.2 |
| T02 temperature (°C) | 85.90–104.99 | 109.00–123.70 |
| T04 temperature (°C) | 29.73–34.16 | 39.59–42.06 |
| T05 temperature (°C) | 29.41–33.92 | 39.30–41.84 |
| PD11 pressure drop (mbar) | 30.2–410.5 | 30.7–292.5 |
| PD21 pressure drop (mbar) | 49.5–562.6 | 39.6–318.7 |

These are observed ranges, not independently validated physical bounds. Sensor mapping and calibration from the paper must be considered before using them as model constraints.

## 5. Missingness and structural flags

- T06 [°C] contains the literal marker “-” in all 175 test rows; no numeric T06 observations are available.
- Other named measurement columns contain numeric values for all 175 rows in the current export.
- Charge cells are intentionally grouped in the source workbook; the normalized forward-fill is explicitly derived and does not overwrite raw values.
- No duplicate full rows were found.
- These are steady-state test points, not a timestamped dynamic time series.

## 6. Scientific suitability

**Suitable for:**
- heat-pump thermodynamic model regression;
- refrigerant-charge and compressor-speed sensitivity;
- performance analysis at B0W35 and B0W45;
- reproducing article calculations for COP/SCOP after sensor mapping and uncertainty review;
- testing data ingestion and sensor-uncertainty workflows for thermal systems.

**Not suitable for:**
- refinery process-stream or refinery HEN training/validation;
- particulate fouling or deposition model validation;
- continuous time-series or transient-dynamics modelling;
- commercial redistribution or commercial model use without separate permission.

## 7. Remaining validation tasks

1. Transcribe Figure 1 sensor mapping and Table 2 sensor type/accuracy into a machine-readable data dictionary.
2. Reconcile the Zenodo “75 experiments” description with the 175-row workbook and 175 test conditions in the paper; request author confirmation if possible.
3. Reproduce the article's heating-capacity, COP and SCOP calculations from the raw workbook, using the exact equations and refrigerant-property method stated in the paper.
4. Propagate sensor uncertainties from Table 2; do not treat measured values as error-free.
5. Explain the T06 channel's all-row “-” marker.
6. Keep the CC BY-NC 4.0 non-commercial restriction attached to all derived outputs.

## 8. Reproducibility

- Profiler/exporter: `scripts/audit_heatpump_14258572.py`
- CI workflow: `.github/workflows/audit-heatpump-14258572.yml`
- Raw workbook: `raw/14258572/Experimental data.xlsx`
- CI run: 50016486954 — SUCCESS; 175-row split, eight charge levels per sheet, zero duplicate rows and 175 missing T06 markers validated.

**Final gate:** CLOSED FOR WORKBOOK STRUCTURE, 175-ROW TRANSCRIPTION AND CHARGE-GROUP NORMALIZATION; OPEN FOR SENSOR-ACCURACY MAPPING AND INDEPENDENT COP/SCOP REPRODUCTION; NOT REFINERY OR FOULING DATA.
