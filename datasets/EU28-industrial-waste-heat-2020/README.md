# Industrial process and waste heat data for EU28 (2020)

## Source and provenance
Andrew Marina, Simon Spoelstra, Herbert Zondag and Anton Wemmers, “Industrial process and waste heat data for EU28,” Mendeley Data, Version 1, published 25 November 2020.
- DOI: https://doi.org/10.17632/gyxjmvzbx8.1
- Dataset page: https://data.mendeley.com/datasets/gyxjmvzbx8/1
- File: Dataset_Industrial_Process_and_Waste_Heat.xlsx
- License: CC BY 4.0
- Archived original: datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx
- Size: 83,341 bytes
- SHA-256: c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e

## Scope
The workbook compiles process and residual/waste heat quantities and temperatures for paper, chemical, refinery and food sectors. Its purpose is to assess the industrial heat-pump market for temperature levels up to 200°C. For chemical/refinery sectors, the data specifically concern heat from distillation-column reboilers and condensers, rather than complete plant-wide process stream tables. The authors report that the data combine industrial sources, anonymized process data, literature, and a pinch-study database. EU28 production quantities are based primarily on 2016 statistics.

## Archived and processed files
- Original XLSX: preserved unchanged under datasets/recovered-public/.
- processed/raw-grid-01-dataset.csv and raw-grid-02-references.csv: complete worksheet cell-grid exports.
- processed/source-table-records.csv: 213 source data rows, with original Excel row references.
- processed/process-product-groups.csv: 62 product/process groups.
- processed/sector-summary-reconciliation.csv: independent sums compared with cached workbook formula results and rounded public preview.
- processed/workbook-inventory.json and WORKBOOK-INSPECTION.md: workbook and worksheet inventory.
- processed/validation-summary.json: machine-readable validation result.
- QA-REPORT.md: scientific scope, numerical results, provenance and limitations.

## Sector coverage
| Sector | Rows | Groups | Process heat 15–200°C (PJ/a) | Waste heat 15–200°C (PJ/a) |
|---|---:|---:|---:|---:|
| Paper | 40 | 15 | 356.470344 | 230.853240 |
| Chemical | 90 | 27 | 354.612744 | 337.145112 |
| Refinery | 34 | 9 | 219.069864 | 464.890905 |
| Food and Beverage | 49 | 11 | 193.099073 | 97.195426 |
| Total | 213 | 62 | 1,123.252025 | 1,130.084683 |

## Important limitations
The refinery subset is a set of sector/process aggregates derived from anonymized distillation reboiler/condenser information. It is not a full HEN stream table. The workbook does not supply complete hot/cold stream definitions, mass flow, Cp, enthalpy, exchanger tags/area/U/pressure drop, network connectivity, operating timestamps, fouling resistance, cleaning events, or raw historian data. Temperature ranges and dash/missing markers remain source text; no synthetic values are introduced.

## Reproducible workflow
Run: python datasets/EU28-industrial-waste-heat-2020/extract_workbook.py
Validate: python datasets/EU28-industrial-waste-heat-2020/validate_eu28_workbook.py
GitHub Actions: .github/workflows/inspect-eu28-workbook.yml


## All-temperature versus filtered heat

Do not confuse all-temperature totals with the 15–200°C subset. Independently summed values (PJ/a):

| Sector | Process all-temp | Waste all-temp | Process 15–200°C | Waste 15–200°C |
|---|---:|---:|---:|---:|
| Paper | 356.470344 | 230.853240 | 356.470344 | 230.853240 |
| Chemical | 386.359128 | 400.495464 | 354.612744 | 337.145112 |
| Refinery | 668.426400 | 639.036072 | 219.069864 | 464.890905 |
| Food and Beverage | 208.934099 | 100.844780 | 193.099073 | 97.195426 |
| Total | 1,620.189971 | 1,371.229556 | 1,123.252025 | 1,130.084683 |

The updated validator independently sums both sets of columns from source records and compares the values with workbook formula caches and the public preview.


## CI status

The dedicated workbook extraction and validation workflow passed: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49937681171. The final validator result is PASS.
\n\nThe dedicated workbook extraction and validation workflow passed: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49937681171. The final validator result is PASS.\n

## Canonical source and duplicate-folder control

The uppercase path `datasets/EU28-Industrial-Waste-Heat/` is a navigation alias only and points to this canonical dataset folder. It must not be counted as an independent dataset or copied into a second analysis table.
