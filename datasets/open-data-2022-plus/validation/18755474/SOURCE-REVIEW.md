# Source and scientific-scope review — Zenodo 18755474

**Review date:** 17 December 2026  
**Version DOI used for the archived files:** https://doi.org/10.5281/zenodo.18755474  
**Related DOI indexed by OpenAIRE:** https://doi.org/10.5281/zenodo.18755473 (likely the concept-level DOI; exact mapping should be confirmed from Zenodo record metadata before citation).  
**Zenodo record:** https://zenodo.org/records/18755474  
**Dataset title:** Dataset for publication “Heat Exchanger Design Framework for Particle-Contaminated Waste Heat through Environmental Assessment and Fouling Parameter Characterization”  
**Creators:** Ján Daxner; Zdenek Jegla; Dominika Fialová; Bohuslav Kilkovský; Xuexiu Jia  
**Affiliation shown by Zenodo:** Brno University of Technology  
**Record publication date:** 2 March 2026  
**Data collection dates reported by Zenodo:** 1 October 2024 to 29 November 2025  
**License in the acquisition manifest:** CC BY 4.0  
**Source article status:** The Zenodo description says the associated article was submitted to *Thermal Science and Engineering Progress*. A 4 March 2026 SSRN posting carries the article abstract. No final journal publication citation has been confirmed in this review; do not describe the article as peer-reviewed without checking the final journal record.

## 1. Scope

The associated work concerns a framework for heat recovery from particle-contaminated waste-heat gas streams. The workbook METADATA sheets add a more specific provenance statement: the experimental data were obtained using mobile testing equipment at the Mokrá cement production plant. A gas stream containing abrasive particles flowed through the test equipment; pressures before and after the equipment and temperature development at different equipment locations were monitored. The abstract describes three linked elements: environmental assessment for selecting a waste-heat use, a mobile testing device for measuring fouling parameters, and a mathematical model for determining a critical fouling rate for designing heat-transfer equipment for particle-laden streams.

This is experimental heat-exchanger / waste-heat evidence. It is not a refinery historian export and must not be counted as a refinery plant dataset. It may be useful for fouling-model development and external experimental method checks, with domain-transfer limits made explicit.

## 2. Archived files

All eight files are present under `raw/18755474/` and passed the Zenodo source-checksum and SHA-256 checks in CI. OpenAIRE indexes both 18755473 and 18755474 for the same title; Zenodo normally distinguishes a concept DOI from a version-specific DOI, so cite the exact version DOI for reproducibility and verify the concept/version mapping in record metadata.

| File | Source-described content |
|---|---|
| `2024_10_Raw_data_SS_pressure drop_short-term.xlsx` | Short-term pressure-drop workbook, SS label retained |
| `2024_11_Raw_data_SS_pressure drop_long-term.xlsx` | Long-term pressure-drop workbook, SS label retained |
| `2024_11_Raw_data_SS_temperatures_long-term.xlsx` | Long-term temperature workbook, SS label retained |
| `2024_11_Raw_data_TS_pressure drop_short-term.xlsx` | Short-term pressure-drop workbook, TS label retained |
| `2024_11_Raw_data_TS_pressure drop_long-term.xlsx` | Long-term pressure-drop workbook, TS label retained |
| `2024_11_Raw_data_TS_temperatures_long-term.xlsx` | Long-term temperature workbook, TS label retained |
| `2025_08_Raw_data_configuration for mathematical model.txt` | Model configuration text |
| `2025_11_Raw_data_Sensitivity analysis.xlsx` | Model sensitivity-analysis workbook |

The workbook METADATA sheets independently state the license as CC BY 4.0, matching the acquisition manifest. They identify the Brno University of Technology Institute of Process Engineering as the affiliation. The source filenames use SS and TS; their full expansions and physical measurement locations must be checked against the paper/workbook documentation rather than inferred from abbreviations.

## 3. Model configuration text

The archived configuration file contains:
- 13 particle-radius values from (10^{-3}) m down to (10^{-6}) m, including intermediate logarithmic values;
- two gas-temperature cases, 25°C and 130°C;
- gas density, gas dynamic viscosity and surface-tension fields for each temperature case.

These are model configuration inputs, not measured experimental records. Keep them separate from the workbook measurements.

## 4. Data provenance and integrity

- Zenodo record 18755474 lists eight files and a collection period from 2024-10-01 through 2025-11-29.
- All eight files are included in the repository manifest and their Zenodo-provided checksums were verified by the revised downloader.
- The collection-level run also validates the full six-record archive; see the parent collection QA report.
- Raw workbooks are preserved unchanged. Structural profiles are generated into `validation/18755474/`.

## 5. Scientific-use boundary

Potential uses after inspecting workbook structure and units:
- pressure-drop response analysis;
- short- versus long-duration experimental comparison;
- temperature response characterization;
- model-input and sensitivity-analysis reproduction;
- fouling-parameter calibration or independent test of mathematical relations, if the measured variables and boundary conditions are fully documented.

Not established yet:
- whether each workbook is a continuous time series or an aggregated experiment table;
- sensor calibration, uncertainty, sampling interval and missing-data behavior;
- exact meaning of SS/TS;
- whether long-term files include cleaning/regeneration events or stable operating windows;
- transferability to refinery exchanger geometry, crude-oil service, refinery flue gas or real refinery operating conditions;
- peer-reviewed publication status of the associated article.

Do not calculate a fouling rate, critical velocity, or model-validation score until the workbook profile, measurement units, test chronology and equations in the paper have been reconciled.

## 6. Reproducibility

- Structural profiler: `scripts/audit_fouling_18755474.py`
- CI workflow: `.github/workflows/acquire-open-thermal-data.yml`
- Machine profile: `validation/18755474/workbook-profile.json`
- Human profile: `validation/18755474/WORKBOOK-PROFILE.md`

**Disposition after first-pass audit:** ACCEPTED AS AN INDUSTRIAL CEMENT-PLANT TEST-RIG DATA SOURCE FOR PARTICULATE-FOULING MODEL DEVELOPMENT; STRUCTURAL/TIMESTAMP QA PASS; PHYSICAL MODEL VALIDATION PENDING; NOT REFINERY HISTORIAN.


## 7. First-pass profile results

The reproducible workbook profile and normalized exports are now available:
- 50,900 pressure-drop channel records across 14 sessions;
- 86,454 temperature-channel records across 13 sessions, including 71 missing numeric cells (86,383 numeric values);
- 11 temperature rows without complete timestamps;
- no duplicate timestamps and no non-monotonic timestamp steps within sessions;
- 70 negative pressure-drop readings and two extreme temperature candidates retained with flags;
- two unlabelled numeric cells stored separately;
- 554 sensitivity-workbook cells, including 27 formulas.

See:
- `DATA-QUALITY-REPORT.md`
- `WORKBOOK-PROFILE.md`
- `validation-summary.json`
- `pressure-drop-observations.csv`
- `temperature-observations.csv`
- `session-summary.csv`
- `sensitivity-cell-audit.csv`

The first-pass QA does not establish the physical meaning of SS/TS, sensor calibration, fouling rates or transferability to refinery service.
