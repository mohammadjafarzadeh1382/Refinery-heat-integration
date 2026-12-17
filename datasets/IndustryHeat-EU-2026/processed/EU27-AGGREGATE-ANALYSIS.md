# IndustryHeat-EU v1.2.0 — EU27 aggregate analysis

- EU27 final energy consumption across 12 subsectors: 2222.588 TWh.
- EU27 useful energy demand across 12 subsectors: 1266.026 TWh.
- Chemicals final energy consumption: 513.097 TWh.
- Chemicals useful energy demand: 299.707 TWh.
- 56 country/aggregate CSV tables; 7 categories × 12 subsectors per table.
- Process-category mapping: 313 rows; Feedstock is excluded from output demand categories.

## Interpretation boundary

This is EU27/member-state sectoral final and useful energy demand, not refinery process-stream data. The 12 subsectors do not include a separate petroleum-refining subsector. The Chemicals subsector is not interchangeable with refinery operations. The 100–400°C category cannot be split at 200°C from this dataset; do not infer a 15–200°C subtotal. Final energy consumption and useful energy demand are independent JRC-IDEES outputs, not an efficiency conversion calculated in this repository.

The archive includes process-category mapping and rebuild code, but the underlying JRC-IDEES-2023 workbooks are not bundled in this Zenodo ZIP. Rebuilding the source CSVs from scratch requires the matching JRC-IDEES-2023 source workbooks.

## Citation note

Use the version DOI 10.5281/zenodo.22728673 for v1.2.0 and concept DOI 10.5281/zenodo.17414345. The original citation.bib and dataset_description.json contain a stale v1.0.0 DOI; the original files are preserved unchanged and a corrected citation is supplied in processed/citation-v1.2.0.bib.
