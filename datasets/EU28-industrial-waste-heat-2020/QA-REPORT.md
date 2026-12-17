# EU28 industrial process and waste heat — extraction and QA report

**Dataset:** Industrial process and waste heat data for EU28  
**Authors:** Andrew Marina, Simon Spoelstra, Herbert Zondag and Anton Wemmers  
**Mendeley Data:** https://data.mendeley.com/datasets/gyxjmvzbx8/1  
**DOI:** https://doi.org/10.17632/gyxjmvzbx8.1  
**Version:** 1 (published 25 November 2020)  
**License:** CC BY 4.0; retain attribution to the dataset authors and DOI.  
**Original file:** datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx  
**Original size:** 83,341 bytes  
**Original SHA-256:** c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e

## 1. Dataset scope and source semantics

The workbook compiles industrial process and residual/waste-heat data across four sectors: paper, chemicals, refinery, and food and beverage. Its stated purpose is screening the industrial heat-pump market for temperatures up to 200°C.

The source describes process heat as heat requirements (hot utility) and waste heat as residual heat streams otherwise rejected to ambient or a cold utility. For chemical and refinery sectors, the reported process and waste heat amounts are specifically based on distillation-column reboilers and condensers, respectively. The workbook is not a full process-flow or exchanger-network database.

The authors state that the compilation draws on operating-facility process information where feasible, anonymized process data, literature, and a pinch-study database. The refinery and chemical distillation-column information was extracted anonymously from an engineering company's pinch-study database. EU28 heat totals combine specific energy use with production quantities; the production statistics primarily refer to 2016. The data are therefore aggregated and representative, not a contemporaneous time series from one named refinery.

## 2. Original workbook integrity and structure

The original XLSX is preserved unchanged. It passed file-size, SHA-256 and ZIP-package integrity checks.

| Worksheet | Dimensions | Non-empty cells | Formula cells | Purpose |
|---|---:|---:|---:|---|
| Dataset | 312 × 29 | 1,828 | 10 | Sector/process heat records and formula summary |
| References | 282 × 10 | 49 | 0 | Method notes and bibliographic references |

All 10 formulas are in the Dataset worksheet's sector summary. The extraction script preserves formulas as formula strings and separately reads the workbook's cached formula results. It does not recalculate or overwrite the original workbook.

## 3. Reproducible transcription outputs

The following outputs are committed under processed/:

- raw-grid-01-dataset.csv and raw-grid-02-references.csv: full worksheet cell grids, retaining original Excel row numbers, columns, blank cells and formula strings.
- source-table-records.csv: 213 source data rows in a field-labelled, provenance-preserving table.
- process-product-groups.csv: 62 product/process groups and their source-row counts.
- sector-summary-reconciliation.csv: independent sums of the source rows, comparison with the workbook's cached formula results, and comparison with the rounded public preview.
- workbook-inventory.json and WORKBOOK-INSPECTION.md: worksheet structure, dimensions, formulas, merged ranges and export paths.
- validation-summary.json: machine-readable validation result.

For continuation rows with blank product/process labels, the previous non-empty group label is inherited solely to make the rows navigable. All source numeric values, dashes, blank fields, temperature text/ranges and references are preserved. No temperature range is converted into invented endpoints; no dash or missing value is converted to zero.

## 4. Record coverage

| Sector | Source rows | Product/process groups | Process heat, 15–200°C (PJ/a) | Waste heat, 15–200°C (PJ/a) |
|---|---:|---:|---:|---:|
| Paper | 40 | 15 | 356.470344 | 230.853240 |
| Chemical | 90 | 27 | 354.612744 | 337.145112 |
| Refinery | 34 | 9 | 219.069864 | 464.890905 |
| Food and Beverage | 49 | 11 | 193.099073 | 97.195426 |
| **Total** | **213** | **62** | **1,123.252025** | **1,130.084683** |

The 15–200°C totals are calculated by independently summing the source worksheet's corresponding temperature-filtered columns and converting TJ/a to PJ/a. They match the workbook's cached formula results within numerical tolerance and reproduce the public preview after rounding to whole PJ/a.

The refinery subset contains nine process groups: alkylation, catalytic cracking, catalytic reforming, crude distillation, hydrocracking, hydrotreating, paraffin isomerization, thermal cracking, and vacuum distillation. Its 34 source rows yield 219.069864 PJ/a process heat and 464.890905 PJ/a waste heat in the 15–200°C band.

## 5. Field interpretation and safe use

Each source-table record retains:
- sector and product/process group;
- source Excel row number;
- process heat (TJ/a) and the 15–200°C portion;
- process temperature as source text and process medium;
- waste heat (TJ/a) and the 15–200°C portion;
- waste temperature as source text and waste medium;
- process-data and production-statistics references;
- QA flags for missing/dash values and temperature ranges/text.

The source provides aggregate heat quantities and temperature descriptors. It does not provide complete hot/cold stream definitions, stream mass flow, Cp, enthalpy curves, pressure, exchanger tags, area, U-value, pressure drop, network connectivity, operating timestamps, fouling resistance, cleaning events, or raw plant historian records.

For that reason:
- use the refinery subset for sector-level heat-recovery screening and contextual comparison;
- do not treat its 34 rows as 34 complete, independent plant streams;
- do not synthesize or validate a refinery HEN directly from this workbook;
- do not infer missing Cp, mass flow, duty splits, exchanger connectivity or fouling behaviour;
- keep the 15–200°C filtered columns distinct from the all-temperature columns;
- preserve the 2016 production-statistics basis and anonymization caveat.

## 6. QA decision

**Accepted as:** a reproducible EU28 sector/process waste-heat screening dataset, including refinery distillation reboiler/condenser aggregates.

**Not accepted as:** a complete refinery stream-level HEN benchmark, plant-specific operating dataset, exchanger performance dataset, or raw fouling/historian validation source.

The independent validator checks the original file's size/hash and ZIP integrity, exact worksheet names, 10 formula cells, 213 unique source records, sector row counts, inherited group labels, 62 groups, raw-grid exports, and the five sector/total summaries against both cached workbook formula values and the rounded public preview. The dedicated workflow is .github/workflows/inspect-eu28-workbook.yml.


## 4.1 All-temperature totals versus the 15–200°C band

The workbook contains both all-temperature heat quantities and separate 15–200°C filtered columns. These must not be conflated. The following values are independently summed from the source records and converted from TJ/a to PJ/a:

| Sector | Process heat, all temperatures | Waste heat, all temperatures | Process heat, 15–200°C | Waste heat, 15–200°C |
|---|---:|---:|---:|---:|
| Paper | 356.470344 | 230.853240 | 356.470344 | 230.853240 |
| Chemical | 386.359128 | 400.495464 | 354.612744 | 337.145112 |
| Refinery | 668.426400 | 639.036072 | 219.069864 | 464.890905 |
| Food and Beverage | 208.934099 | 100.844780 | 193.099073 | 97.195426 |
| **Total** | **1,620.189971** | **1,371.229556** | **1,123.252025** | **1,130.084683** |

For the refinery sector, the difference between all-temperature and 15–200°C heat is substantial, particularly for process heat. Any article result must state which column/band is used. The validator now independently re-sums both all-temperature and filtered values from the structured source records and compares them with the reconciliation table and cached workbook formulas.


## 7. Final CI verification

Dedicated GitHub Actions run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49937681171 — **SUCCESS**. Tested workflow commit: 59611dced12902ccf53e9dfce52864b7c93d114a. Generated extraction outputs are committed at 2e2330f5ad4a53ddda95a8cf2d486d314f2d6bf9. The final validator independently re-summed all-temperature and 15–200°C source fields, checked all five cached formula results, confirmed sector/group row counts and verified the original workbook hash and ZIP integrity.
\n\nDedicated GitHub Actions run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49937681171 — **SUCCESS**. Tested workflow commit: 59611dced12902ccf53e9dfce52864b7c93d114a. Generated extraction outputs are committed at 2e2330f5ad4a53ddda95a8cf2d486d314f2d6bf9. The final validator independently re-summed all-temperature and 15–200°C source fields, checked all five cached formula results, confirmed sector/group row counts and verified the original workbook hash and ZIP integrity.\n

## 8. Canonical-folder and anti-duplication decision

The sibling directory `datasets/EU28-Industrial-Waste-Heat/` contains only a short README that points to this canonical folder. It is a navigation alias and does not represent a second source, second version or independent refinery. The workbook, row exports, summary calculations, QA outputs and licence record are counted once under `datasets/EU28-industrial-waste-heat-2020/`.

The original source is Mendeley Data Version 1, DOI 10.17632/gyxjmvzbx8.1, published 25 November 2020, under CC BY 4.0. The source description states that refinery and chemical process/waste heat data concern distillation-column reboilers and condensers, and that EU28 scaling uses production quantities primarily from 2016. This is sector/process screening evidence, not plant-level HEN validation.
