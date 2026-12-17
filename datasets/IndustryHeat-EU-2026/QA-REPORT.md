# IndustryHeat-EU v1.2.0 — acquisition, analysis and QA report

**Dataset:** IndustryHeat-EU: Harmonized Dataset of Industrial Final and Useful Energy Demand by Temperature Level for EU27 and Member States  
**Authors:** Vladimir Z. Gjorgievski, Snezana Cundeva, Natasa Markovska, Neven Duić  
**Version:** 1.2.0  
**Reference year:** 2023 (JRC-IDEES 2023)  
**Publication date:** 12 September 2026  
**Version DOI:** https://doi.org/10.5281/zenodo.22728673  
**Concept DOI:** https://doi.org/10.5281/zenodo.17414345  
**License:** CC BY 4.0  
**Zenodo record:** https://zenodo.org/records/22728673

## 1. Original archive and provenance

The original public archive is preserved unchanged at:

- datasets/IndustryHeat-EU-2026/raw/industry_heat_eu_v1.2.0.zip
- Original size: 79,524 bytes
- Publisher MD5: cfbd67e25fb59fd0923f93e5f76b6c13
- Verified SHA-256: e7766bbedf7cd8c43141a2652bb02f6f8f96b454122dfee581d675a4ec907c30
- ZIP integrity: PASS
- Extracted members: 62

The exact Zenodo record metadata is archived at raw/zenodo-record-metadata.json. Every extracted member is retained under raw/extracted/industry_heat_eu_v1.2.0/. The acquisition script checks the Zenodo record ID, version, file metadata, exact byte size, publisher MD5, SHA-256 and ZIP CRC integrity before accepting the archive.

## 2. Archive structure and coverage

| Component | Contents |
|---|---|
| Final energy consumption | 28 CSVs: EU27 aggregate and 27 Member States |
| Useful energy demand | 28 CSVs: EU27 aggregate and 27 Member States |
| Each data CSV | 7 energy-demand categories × 12 industrial subsectors; 13 columns including category |
| Mapping | 313 process-to-category mapping rows |
| Other archive members | Description, mapping README/build script, citation BibTeX and dataset metadata JSON |

This represents 56 data tables, 392 category rows and 4,704 numeric subsector values across all geographies and both energy datasets. All numeric cells were checked as finite and non-negative. Each table uses TWh.

The seven demand categories are:
1. Electricity Other
2. Electricity Thermal
3. Steam (non-electric boilers)
4. Non-electric process heat below 100°C
5. Non-electric process heat 100–400°C
6. Non-electric process heat 400–1000°C
7. Non-electric process heat above 1000°C

The mapping has eight labels because it also includes Feedstock. Feedstock is excluded from output demand categories.

## 3. EU27 aggregate results

The following totals are independently calculated from the EU27 CSVs by summing the seven category rows over all 12 subsectors.

| Measure | Final energy consumption | Useful energy demand |
|---|---:|---:|
| All 12 subsectors | 2,222.588337 TWh | 1,266.026254 TWh |
| Chemicals | 513.096678 TWh | 299.707184 TWh |

The dataset's v1.2.0 changelog states that the Chemicals scope was corrected from basic chemicals only to include basic chemicals, other chemicals and pharmaceutical products, while excluding energy carriers used as feedstock. As a result, EU27 Chemicals useful energy demand rises from 195.3 TWh in v1.1.0 to 299.7 TWh in v1.2.0; the EU27 industry useful-energy total rises from 1,161.6 to 1,266.0 TWh.

### EU27 totals by demand category

| Category | Final energy (TWh) | Useful energy (TWh) |
|---|---:|---:|
| Electricity Other | 425.182001 | 231.014444 |
| Electricity Thermal | 262.841669 | 164.644191 |
| Steam (non-electric boilers) | 705.976114 | 428.679304 |
| Non-electric process heat below 100°C | 74.546634 | 42.658195 |
| Non-electric process heat 100–400°C | 140.972211 | 82.185026 |
| Non-electric process heat 400–1000°C | 200.779579 | 90.037954 |
| Non-electric process heat above 1000°C | 412.290130 | 226.807141 |

## 4. Process mapping and methodology

The archive includes process_category_mapping.csv (313 rows) and build_industryheat_eu.py. The mapping assigns JRC-IDEES-2023 process rows to the seven demand categories. The rebuild script requires a clean copy of the JRC-IDEES-2023 workbooks, which are not bundled in this Zenodo archive; therefore, the archive alone is not sufficient to regenerate every CSV from the underlying JRC source workbooks.

Important source conventions include:
- electricity for heating/cooling is categorized as Electricity Thermal; lighting and mechanical power as Electricity Other;
- non-electric process cooling is allocated below 100°C;
- non-electric boiler steam has its own category;
- feedstock use is excluded;
- aggregate processes are assigned to the dominant process-temperature band;
- drying and pulping use specific allocation rules described in Description.txt and mapping/README.md.

Final energy consumption and useful energy demand are independent JRC-IDEES outputs sharing one process mapping. They are not calculated from each other using an assumed efficiency in this repository.

## 5. Citation DOI discrepancy

The Zenodo API for record 22728673 reports:
- v1.2.0 version DOI: 10.5281/zenodo.22728673
- concept DOI: 10.5281/zenodo.17414345

However, the original metadata/dataset_description.json and metadata/citation.bib inside the archive cite 10.5281/zenodo.17414346, which corresponds to the v1.0.0 record. The original source files are preserved unchanged. A corrected v1.2.0 BibTeX citation is provided at processed/citation-v1.2.0.bib, and the discrepancy is documented in processed/CITATION-RECONCILIATION.md.

## 6. Scientific suitability for the refinery article

**Accepted use:** high-level EU27 industrial energy-demand context, sector comparisons, industrial electrification context and temperature-category background.

**Not suitable as core refinery/HEN or fouling data:**
- There is no separate petroleum-refining subsector among the 12 reported subsectors.
- Chemicals is a broad chemical-industry subsector, not a proxy for petroleum refining.
- The 100–400°C band cannot be split at 200°C using this dataset. Do not infer a 15–200°C total.
- There are no plant-specific hot/cold stream tables, mass flows, Cp values, enthalpy curves, exchanger tags, duties, areas, U-values, pressure drops, network connectivity, operating time series, fouling resistance or cleaning events.
- EU27 and Member-State aggregates cannot validate refinery-specific energy balances or exchanger fouling models.

Therefore, this dataset is retained as macro-level supporting context only. It must not be mixed into the core refinery stream-level training/validation population or treated as a measured refinery.

## 7. Automated QA and CI

The independent validator checks:
- original ZIP size, MD5, SHA-256 and CRC integrity;
- all 62 archive members and the 56 expected data CSVs;
- 28 geographies per energy type, seven rows and 13 columns per table;
- exact category order and all 12 subsector columns;
- finite, non-negative numeric values;
- 313 unique process-mapping keys and complete category coverage;
- EU27 useful-energy total (1,266.0 TWh) and Chemicals useful-energy total (299.7 TWh);
- version DOI, concept DOI and the stale embedded v1.0.0 citation.

**Dedicated GitHub Actions run:** https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49938852294 — SUCCESS.  
**Tested commit:** 5a161b9bc0e42efe9453d2d37976281b293d21d6  
**Archive and analysis outputs commit:** f7c5db581158ab0665408fe858207f120a729f3c

**Disposition:** ACCEPTED AS EU27 INDUSTRIAL ENERGY CONTEXT; NOT A REFINERY STREAM-LEVEL HEN DATASET; NOT RAW HISTORIAN OR FOULING DATA.
