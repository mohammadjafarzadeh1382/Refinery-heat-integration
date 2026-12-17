# IndustryHeat-EU v1.2.0

## Source
Vladimir Z. Gjorgievski, Snezana Cundeva, Natasa Markovska and Neven Duić, *IndustryHeat-EU: Harmonized Dataset of Industrial Final and Useful Energy Demand by Temperature Level for EU27 and Member States*.
- Version: 1.2.0
- Version DOI: https://doi.org/10.5281/zenodo.22728673
- Concept DOI: https://doi.org/10.5281/zenodo.17414345
- Zenodo record: https://zenodo.org/records/22728673
- Published: 12 September 2026
- License: CC BY 4.0
- Reference year: 2023 (JRC-IDEES 2023)

## Archived original
- Original archive: raw/industry_heat_eu_v1.2.0.zip
- Exact size: 79,524 bytes
- MD5: cfbd67e25fb59fd0923f93e5f76b6c13
- SHA-256: e7766bbedf7cd8c43141a2652bb02f6f8f96b454122dfee581d675a4ec907c30
- ZIP members: 62, all extracted under raw/extracted/industry_heat_eu_v1.2.0/
- Zenodo API metadata: raw/zenodo-record-metadata.json

## Data contents
- 56 CSV data tables: final energy consumption and useful energy demand for EU27 aggregate plus 27 Member States.
- Each table: 7 energy-demand categories × 12 industrial subsectors (13 columns including category).
- 392 category rows and 4,704 numeric subsector values across the archive.
- 313 process-to-category mapping rows; eight mapping labels including Feedstock (excluded from output demand).
- Units: TWh.

## EU27 aggregate
| Measure | Total |
|---|---:|
| Final energy consumption, 12 subsectors | 2,222.588337 TWh |
| Useful energy demand, 12 subsectors | 1,266.026254 TWh |
| Chemicals final energy consumption | 513.096678 TWh |
| Chemicals useful energy demand | 299.707184 TWh |

The v1.2.0 changelog corrects Chemicals coverage to include basic chemicals, other chemicals and pharmaceutical products, while excluding feedstock use. Pulp and Paper excludes printing and media reproduction.

## Scientific suitability
This dataset is macro-level EU27 energy-system context only. It has no separate petroleum-refining subsector; Chemicals is not a proxy for refinery operations. Its 100–400°C band cannot be split at 200°C, so it cannot produce a defensible 15–200°C subtotal. It contains no refinery hot/cold stream tables, mass flows, Cp, enthalpy, exchanger records, HEN connectivity, time series or fouling/cleaning data. Do not mix it into the core refinery stream-level training or validation population.

The archive contains a process mapping and rebuild script, but the underlying JRC-IDEES-2023 workbooks are not bundled. Full regeneration from raw JRC data requires those source workbooks.

## Citation correction
The original embedded metadata/citation files point to DOI 10.5281/zenodo.17414346 (v1.0.0). The Zenodo API identifies 10.5281/zenodo.22728673 as the v1.2.0 version DOI and 10.5281/zenodo.17414345 as the concept DOI. Original files remain unchanged. Use processed/citation-v1.2.0.bib; see processed/CITATION-RECONCILIATION.md.

## Processing outputs
- processed/ARCHIVE-INVENTORY.md and ARCHIVE-INVENTORY.csv
- processed/eu27-sector-summary.csv
- processed/eu27-category-summary.csv
- processed/country-coverage.csv
- processed/quality-summary.json
- processed/EU27-AGGREGATE-ANALYSIS.md
- processed/CITATION-RECONCILIATION.md
- QA-REPORT.md

## Reproducibility
Acquire: python datasets/IndustryHeat-EU-2026/acquire_industryheat_eu.py
Analyze: python datasets/IndustryHeat-EU-2026/analyze_industryheat_eu.py
Validate: python datasets/IndustryHeat-EU-2026/validate_industryheat_eu.py
Workflow: .github/workflows/acquire-industryheat-eu.yml

Final CI: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49938852294 — SUCCESS.
