# EU28 Industrial Process and Waste Heat Data

**Canonical dataset folder:** `datasets/EU28-industrial-waste-heat-2020/`  
**Source:** Marina, A.; Spoelstra, S.; Zondag, H.; Wemmers, A. (2020), *Industrial process and waste heat data for EU28*, Mendeley Data, Version 1.  
**DOI:** https://doi.org/10.17632/gyxjmvzbx8.1  
**Dataset page:** https://data.mendeley.com/datasets/gyxjmvzbx8/1  
**File:** `Dataset_Industrial_Process_and_Waste_Heat.xlsx`  
**Licence:** CC BY 4.0 (publisher record).

This folder is retained as a short alias/navigation entry. The original workbook, source metadata, raw-grid exports, inventory and QA belong in the canonical `EU28-industrial-waste-heat-2020/` folder to avoid duplicating the same dataset as two independent sources.

The workbook was recovered into `datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx` (83,341 bytes; SHA-256 `c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e`). The workbook inspection and export are complete. Both worksheets have been preserved as raw cell-grid CSVs, all 213 structured source rows and 62 process/product groups have been extracted, and the independent validator passed. Original workbook bytes remain unchanged. CI run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49937681171 (SUCCESS).

**Scientific boundary:** the dataset collates process and residual/waste-heat temperatures and quantities across paper, chemical, refinery and food sectors. In the chemical/refinery sectors, the relevant process/waste heat quantities are specifically distillation-column reboiler/condenser duties. It is not a full refinery hot/cold stream table or exchanger historian dataset. Use it for sector-level waste-heat and industrial heat-pump screening, not direct HEN synthesis or fouling validation.


**Deduplication note (17 December 2026):** this directory is a navigation alias only. It is not a second dataset. All source files, processed tables, QA and CI outputs are maintained in the canonical directory `datasets/EU28-industrial-waste-heat-2020/`. The two paths must count as one source in inventories and analyses.
