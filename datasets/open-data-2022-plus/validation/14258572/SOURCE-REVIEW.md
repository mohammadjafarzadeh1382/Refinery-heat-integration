# Source and scientific-scope review — Zenodo 14258572 heat-pump experiments

**Review date:** 17 December 2026  
**Zenodo record:** https://zenodo.org/records/14258572  
**Dataset DOI:** https://doi.org/10.5281/zenodo.14258572  
**Associated peer-reviewed article:** Ortega, I.; Sieres, J.; Cerdeira, F.; Álvarez, E.; Santos, J.M. (2024). “Research on the effect of the refrigerant charge in a variable capacity heat pump.” *Science and Technology for the Built Environment*, 30(6), 611–625.  
**Article DOI:** https://doi.org/10.1080/23744731.2024.2312798  
**Article published online:** 5 March 2024; accepted 13 January 2024.  
**Zenodo version publication date:** 20 May 2024.  
**License:** CC BY-NC 4.0 — non-commercial use only.

## 1. Study identity

The article studies a brine-to-water heat pump using R410A, a variable-speed scroll compressor (VSC), an electronic expansion valve (EEV), and brazed-plate heat exchangers. The research examines the combined effect of refrigerant charge and compressor speed on heating capacity, compressor power, COP and SCOP.

Published test conditions include:
- refrigerant charge varied from 1.15 to 1.50 kg in approximately 50 g increments;
- two water-temperature levels at the condenser: B0W35 (30/35°C) and B0W45 (40/45°C);
- brine inlet temperature to the evaporator held at 0°C;
- compressor speed varied within the manufacturer's operating envelope (nominal range 1,800–7,000 rpm);
- part-load capacity ratios targeted from 15% to 100%, with some minimum-load targets unattainable due to compressor limits.

This is a peer-reviewed heat-pump performance dataset. It is not a refinery process dataset, not an exchanger-fouling dataset, and not a refinery historian time series.

## 2. Data availability and measured variables

Zenodo describes one Excel file containing raw experimental data of 75 experiments. It lists:
- temperatures (T);
- gauge pressures (P);
- volumetric flow rates (V);
- compressor electric power (Welec);
- atmospheric pressure.

The Zenodo description directs users to Figure 1 of the article for sensor numbering/position and Table 2 for sensor types and measurement accuracies. These must be attached to any normalized sensor columns before physical calculations.

## 3. Source coverage discrepancy

The Zenodo record describes 75 experiments, while the article's experimental-procedure section reports 175 different testing conditions. These figures may refer to different definitions or coverage, but the difference must not be silently reconciled. The workbook row count and sheet structure have been profiled; the 175 rows match the article's 175 test conditions. The 75-versus-175 difference in the Zenodo description remains open as a metadata discrepancy.

## 4. License restriction

The Zenodo record is CC BY-NC 4.0. Use and redistribution must remain non-commercial and must retain attribution and license notices. Do not treat it as CC BY or assume it can be included in commercial model training or commercial product distribution without permission.

## 5. Scientific suitability

**Suitable for:**
- thermodynamic and heat-pump performance model regression;
- refrigerant-charge / compressor-speed sensitivity;
- COP, heating-capacity and compressor-power calculation reproduction;
- data ingestion, sensor mapping and uncertainty-propagation tests;
- adjacent thermal-systems benchmarking.

**Not suitable for:**
- refinery process-stream training or validation;
- fouling / deposition model validation;
- direct HEN retrofit validation;
- continuous time-series or dynamic transient modelling unless the workbook provides time-resolved records (not assumed from the Zenodo description).

The paper states that the experiments were conducted at steady state. Any derived COP/SCOP values should follow the article's equations and include sensor uncertainty from Table 2.

## 6. Reproducibility

- Raw workbook: `raw/14258572/Experimental data.xlsx`
- Profiler/exporter: `scripts/audit_heatpump_14258572.py`
- CI workflow: `.github/workflows/audit-heatpump-14258572.yml`
- Workbook profile: `validation/14258572/workbook-profile.json`
- Human profile: `validation/14258572/WORKBOOK-PROFILE.md`

**Disposition after workbook profiling:** ACCEPTED AS A PEER-REVIEWED VARIABLE-CAPACITY HEAT-PUMP BENCHMARK FOR NON-COMMERCIAL THERMAL-MODEL TESTING; 175 WORKBOOK ROWS MATCH THE ARTICLE'S 175 TEST CONDITIONS; ZENODO DESCRIPTION SAYS 75 AND REQUIRES AUTHOR CLARIFICATION; NOT REFINERY OR FOULING DATA.


## 7. Workbook profiling result

- Two sheets: B0W35 (96 test rows) and B0W45 (79 test rows); total 175.
- Eight charge levels per sheet, from 1.149 to 1.504 kg.
- T06 [°C] is marked “-” for all 175 rows; other named measured columns are numeric.
- Raw per-sheet CSV exports and a normalized combined test matrix are available. The normalized matrix forward-fills grouped charge values within each sheet only and retains raw charge cells.
- See `DATA-QUALITY-REPORT.md` and `normalized-test-matrix.csv`.
