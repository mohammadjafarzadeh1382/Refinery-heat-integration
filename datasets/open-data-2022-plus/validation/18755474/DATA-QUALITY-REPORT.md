# Data-quality report — Zenodo 18755474 particulate-fouling experiment

**Review date:** 17 December 2026  
**Source:** https://zenodo.org/records/18755474  
**Version DOI:** https://doi.org/10.5281/zenodo.18755474  
**Associated preprint:** Daxner et al., “Heat Exchanger Design Framework for Particle-Contaminated Waste Heat through Environmental Assessment and Fouling Parameter Characterization,” SSRN posting 4 March 2026, DOI 10.2139/ssrn.6345128. The Zenodo record says the article was submitted to *Thermal Science and Engineering Progress*; a final journal publication has not been confirmed in this review.  
**Disposition:** ACCEPTED AS AN INDUSTRIAL CEMENT-PLANT TEST-RIG DATASET FOR FURTHER FOULING-MODEL RESEARCH; NOT A REFINERY HISTORIAN DATASET; QUANTITATIVE MODEL VALIDATION PENDING.

## 1. Physical origin and classification

The workbook METADATA sheets explicitly state that measurements were collected using mobile testing equipment at the Mokrá cement production plant. A gas stream containing abrasive particles passed through the test equipment; pressure before/after the equipment and temperatures at different locations were monitored.

This is an industrial test-device dataset from a cement plant, not a refinery exchanger or refinery process historian. It is highly relevant to particulate fouling and pressure-drop model development, but its transfer to refinery service requires explicit domain adaptation and validation.

The dataset and workbook metadata state CC BY 4.0. Preserve author/source attribution and the license notice.

## 2. Structural inventory and normalized outputs

- 8 source files: 7 XLSX workbooks and 1 model-configuration text file.
- 36 workbook sheets: 7 metadata sheets, 14 pressure-drop session sheets, 13 temperature session sheets and 2 sensitivity sheets.
- 50,900 pressure-drop channel records exported.
- 86,454 temperature-channel records exported, including 71 missing numeric cells; 86,383 are numeric observations.
- 11 temperature rows have no complete timestamp; their values are retained with explicit missing-timestamp flags.
- 554 nonempty sensitivity-workbook cells exported, including 27 formulas.
- 2 numeric cells outside named temperature channels are isolated in a separate file.
- Raw XLSX and configuration files were not modified.

Normalized outputs:
- `pressure-drop-observations.csv`
- `temperature-observations.csv`
- `session-summary.csv`
- `sensitivity-cell-audit.csv`
- `unmapped-temperature-cells.csv`
- Machine profile: `workbook-profile.json`
- Human profile: `WORKBOOK-PROFILE.md`

Every normalized observation retains source filename, sheet, Excel row, timestamp, channel, value, unit label and quality flag. No interpolation, deduplication or automatic outlier deletion was performed.

## 3. Time coverage and sampling

Actual workbook measurement sessions span 29 October 2024 through 19 November 2024. The Zenodo record's broader collection interval is 1 October 2024 through 29 November 2025; the later model configuration and sensitivity workbooks are not additional 2025 plant time series.

- Pressure-drop: 14 sessions, median sampling interval 1 second.
- Temperature: 13 sessions; earliest sessions use approximately 1-second sampling, later sessions approximately 10-second sampling.
- Within-session timestamps: zero duplicates and zero non-monotonic steps.
- Pressure-drop series have no missing numeric values or missing timestamps.
- Temperature series have 71 missing numeric channel cells and 11 rows with incomplete timestamps. Missing values are retained as blank records with flags.

The sessions are separate test windows, not one continuous record. Do not join across session gaps or assume a constant operating regime.

## 4. Pressure-drop screening

The channel is labelled `Pa [219]` in the workbooks and sheet names include `deltaP`; the METADATA description says pressures before and after the test equipment were monitored. The reported pressure-drop signal is therefore retained under the source label, with Pa as the unit indicated in the header.

- Observed numerical range across all pressure sessions: −14 to 653 Pa.
- 70 negative readings occur in the SS long-term file: 68 in the 4 November PM session and 2 in the 5 November PM session.
- No negative readings occur in the TS pressure sessions or short-term SS/TS sessions.
- The negative values are preserved and flagged; possible zero-offset, baseline or differential-pressure interpretation requires sensor documentation.

Session mean pressure-drop values (Pa) illustrate why sessions must remain separate:

| Session | Mean | Minimum | Maximum |
|---|---:|---:|---:|
| SS short, 29 Oct | 196.56 | 173 | 227 |
| SS long, 4 Nov AM | 151.79 | 2 | 196 |
| SS long, 4 Nov PM | 266.52 | −2 | 308 |
| SS long, 5 Nov AM | 428.62 | 376 | 506 |
| SS long, 5 Nov PM | 452.49 | −14 | 500 |
| SS long, 6 Nov AM | 584.01 | 477 | 653 |
| TS short, 13 Nov | 65.65 | 19 | 83 |
| TS long, 15 Nov AM | 162.00 | 130 | 179 |
| TS long, 15 Nov PM | 177.47 | 158 | 201 |
| TS long, 16 Nov PM | 314.96 | 281 | 350 |
| TS long, 17 Nov PM | 441.01 | 376 | 483 |
| TS long, 18 Nov AM | 462.59 | 415 | 507 |
| TS long, 18 Nov PM | 456.50 | 420 | 492 |
| TS long, 19 Nov AM | 555.61 | 520 | 611 |

These means are descriptive only. The rising levels across some dated sessions could be consistent with increasing fouling, but cannot be attributed to fouling without matching flow, dust loading, gas temperature, baseline/zeroing and cleaning/event information. SS and TS must not be merged until their physical meaning and test configuration are documented.

## 5. Temperature screening

The workbooks provide temperature channels in °C. Two extreme values are retained and flagged:

- SS channel 9, 4 November AM, Excel row 1660: 32,281.5859°C.
- SS channel 8, 4 November PM, Excel row 4125: 510.3583°C.

The first value is plainly inconsistent with the surrounding channel range; the second is also an isolated extreme relative to that channel's normal session values. Both remain in the normalized CSV with flags and must be checked against raw logger output or author confirmation before exclusion from a model.

Two further numeric values appear outside named temperature-channel columns in the SS 4 November PM sheet:
- row 2474, column 128: 128.8343506;
- row 4126, column 132: 46.2440796.

They are preserved in `unmapped-temperature-cells.csv` and excluded from the named-channel export because the columns have no sensor header or unit.

## 6. Model configuration and sensitivity data

The model configuration text contains 13 particle radii from 0.001 m to 0.000001 m and two gas-temperature cases:
- 25°C: gas density 1.16825, dynamic viscosity 0.0000183647, surface tension 0.0720859;
- 130°C: gas density 0.86342, dynamic viscosity 0.0000230811, surface tension 0.

The configuration values are model inputs, not measured plant time-series values.

Sensitivity List1:
- 13 radii are given in mm and converted to m using spreadsheet formulas (e.g. `=B6*10^-3`).
- Outputs are labelled ash 25, cement 25 and cement 130, with units m/s.
- 27 formula cells are preserved in the cell-level audit. A lone extra formula/value at AD9 is outside the main table and remains flagged as an isolated cell.
- The workbook also contains a textual 130°C sensitivity summary; the parenthetical values are not interpreted without the paper's definition.

Sensitivity List2 contains 54 combinations with columns density, cap force, temperature, z0, Hamaker and speed. The sheet does not state units for these columns. Do not assign units or meanings beyond the literal headers until the paper/model documentation is checked.

## 7. Scientific suitability

**Suitable for:**
- particulate-fouling model development and parameter sensitivity;
- pressure-drop response analysis across separate industrial test sessions;
- temperature-channel response and test-device instrumentation studies;
- reproduction of the published model's particle-radius / temperature sensitivity, once equations and parameter units are reconciled;
- external experimental benchmarking of fouling-related methods, clearly labelled as cement-plant test-device data.

**Not suitable for:**
- direct refinery historian training or refinery operational forecasting;
- claiming independent validation on refinery process equipment;
- estimating a continuous fouling rate from the pressure means alone;
- inferring cleaning cycles, particle concentration, gas flow or heat-transfer resistance without source metadata.

Outstanding source information needed:
1. exact definitions and sensor positions for SS and TS;
2. sensor calibration, zero-offset and uncertainty for pressure and temperature channels;
3. gas flow rate, particle mass loading, particle size distribution and composition per session;
4. equipment geometry and operating state per session;
5. cleaning, shutdown and baseline-reset events;
6. exact units/definitions for List2 variables and the parenthetical sensitivity values;
7. author confirmation of the two extreme temperatures, 70 negative pressure readings and two unmapped cells;
8. the final peer-reviewed journal citation, if published.

## 8. Reproducibility

- Structural/normalization script: `scripts/audit_fouling_18755474.py`
- Audit-only CI workflow: `.github/workflows/audit-fouling-18755474.yml`
- CI run: 50014998921 — SUCCESS (18 fixed-version count and integrity assertions passed).
- Collection source-checksum verification: run 50011691100 — SUCCESS.
- All outputs are versioned under `datasets/open-data-2022-plus/validation/18755474/`.

**Final gate:** CLOSED FOR RAW-FILE STRUCTURE, TIMESTAMP, NORMALIZATION AND FIRST-PASS QA; OPEN FOR PHYSICAL/SENSOR VALIDATION AND MODEL REPRODUCTION; NOT REFINERY HISTORIAN.
