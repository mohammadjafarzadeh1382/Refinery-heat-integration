# Source and scientific-scope review — latest refinery decarbonization dataset (Zenodo v11)

**Review date:** 17 December 2026  
**Zenodo version record:** https://zenodo.org/records/18142145  
**Version DOI:** https://doi.org/10.5281/zenodo.18142145  
**Concept DOI:** https://doi.org/10.5281/zenodo.11200961  
**Version:** v11, published 3 January 2026.  
**Associated peer-reviewed article:** Ma, S.; Meng, J.; Lei, T.; Tian, K.; Liang, X.; Jing, L.; El-Houjeiri, H.; Liang, D.; Chen, P.; Guan, D. (2026). “The decarbonization pathways and mitigation cost of global oil refineries.” *Nature Chemical Engineering*, 3, 298–310. DOI https://doi.org/10.1038/s44286-026-00394-z. Published 15 May 2026.  
**License shown for the data version:** CC BY 4.0 (verify the exact license field in the acquired Zenodo metadata manifest).

## 1. Why this is the priority refinery source

This is a refinery-specific global plant-level decarbonization dataset associated with a peer-reviewed 2026 article. The study integrates refinery-specific operating characteristics with dynamic technology costs to estimate decarbonization pathways and mitigation costs.

The article reports coverage of 1,062 detailed refineries, including 855 operational refineries in 2020 representing 99.66% of global refining capacity, and 207 projected new refineries through 2035.

The study evaluates four energy-efficiency improvement measures: distillation efficiency, flue-gas waste-heat recovery, circulating cooling-water optimization, and furnace/boiler efficiency. It also evaluates nine decarbonization options: bio-crude, post-combustion CCS and oxy-combustion for furnaces/boilers, post-combustion CCS and oxy-combustion for FCC, post-combustion CCS for SMRs, eSMR with CCS, biomass gasification and solar-PV electrolysis. The model projects pathways from 2021 to 2070. The paper's stated process-emission boundary focuses on furnaces/boilers, FCC and SMR; emissions from electricity consumption are excluded. This is directly relevant to refinery-level energy efficiency and decarbonization context, but it does not automatically provide exchanger-level process-stream measurements for Pinch/HEN design.

## 2. Version lineage and repository policy

The repository also contains Zenodo record 14059681, shown as v3 and published in November 2024, but its concept DOI is 10.5281/zenodo.11200978. Record 18142145 has a different concept DOI, 10.5281/zenodo.11200961, and is paired with the separate model-code record 18142127 under that same concept DOI. Therefore these are related deposits with similar titles/authors, not a single DOI version chain. Record 18142145 is the v11 data release reported in the Zenodo record listing and is associated with the final 2026 peer-reviewed paper.

**Do not merge or overwrite either deposit.** Preserve the distinct records separately:
- Record 14059681 (v3, concept DOI 10.5281/zenodo.11200978): `raw/14059681/` — 2024 related deposit.
- Record 18142145 (v11, concept DOI 10.5281/zenodo.11200961): `raw/18142145/` — 2026 data release associated with the final article.
- Record 18142127 (concept DOI 10.5281/zenodo.11200961): `raw/18142127/` — associated model-code archive.

A file-level comparison between 14059681 and 18142145 is still useful, but it must be described as a comparison of related deposits, not a version-to-version diff within one concept DOI.

## 3. v11 files and intended content

The v11 record includes:
- Figure2.xlsx
- Figure3.xlsx
- Figure4.xlsx
- Figure5.xlsx
- Real-world examples.xlsx
- The future economic costs and learning rates of technologies from 2021 to 2070.xlsx
- The plant-level, process unit-based carbon emission data for global refineries.xlsx
- Uncertainty of economic cost.csv
- Uncertainty of emissions.csv

The process-unit workbook is the key source for refinery plant/process-unit emissions. The figure workbooks and real-world examples support the article's analyses. The two uncertainty CSVs are important for uncertainty-aware modelling and should not be discarded.

## 4. Scientific-use boundary

**Suitable for:**
- refinery-level and process-unit-level emissions baselining;
- comparing refinery decarbonization pathways and technology costs;
- energy-efficiency and decarbonization scenario context;
- uncertainty-aware analysis of mitigation costs and emissions;
- selecting refinery/process-unit classes for follow-up heat-integration data collection.

**Not sufficient by itself for:**
- reconstructing hot/cold process streams;
- calculating exchanger duties, heat-capacity flow rates or Pinch targets;
- training a process historian model;
- validating fouling, coking or heat-transfer degradation;
- designing an exchanger network without stream-level temperatures, flows, heat capacities and exchanger mapping.

Do not convert annual plant/process-unit emissions into stream-level heat duties. Preserve the distinction between plant-level emissions, process-unit emissions, energy-efficiency scenarios and actual process-stream measurements. Also preserve the paper's stated boundary that electricity-consumption emissions are excluded; do not describe the reported process emissions as a complete refinery carbon footprint.

## 5. Model-code relationship

The separate Zenodo record 18142127 contains the model-code archive associated with the refinery decarbonization work. The code archive should be versioned separately from the data, inventoried without executing untrusted code, and reviewed for:
- source files and language/runtime;
- required input workbooks and file paths;
- parameter and technology-cost tables;
- emissions and cost calculation routines;
- scenario assumptions and calibration;
- output files and reproduction instructions;
- license and third-party dependencies.

## 6. Reproducibility

- Historical v3 record: `raw/14059681/`.
- Current v11 data record: `raw/18142145/`.
- Model-code record: `raw/18142127/`.
- Data profiler and version-diff audit: to be added after acquisition.
- Peer-reviewed article DOI: 10.1038/s44286-026-00394-z.

**Interim disposition:** PRIORITY REFINERY-SPECIFIC DECARBONIZATION / PROCESS-UNIT EMISSIONS SOURCE; NOT AN EXCHANGER-STREAM DATASET. PRESERVE V3 AND V11 SEPARATELY AND AUDIT THE MODEL CODE.
