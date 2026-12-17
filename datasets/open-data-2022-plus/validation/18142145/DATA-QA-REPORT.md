# Data-quality and scientific-suitability report — refinery decarbonization v11

**Review date:** 17 December 2026  
**Current data record:** Zenodo 18142145 (v11), https://doi.org/10.5281/zenodo.18142145  
**Historical data record:** Zenodo 14059681 (v3)  
**Shared concept DOI:** https://doi.org/10.5281/zenodo.11200961  
**Associated article:** Ma et al. (2026), *Nature Chemical Engineering*, 3, 298–310. https://doi.org/10.1038/s44286-026-00394-z.

## 1. Acquisition and version lineage

The v11 archive contains seven XLSX workbooks and two uncertainty CSV files. The seven workbooks have same-named counterparts in v3; the two uncertainty CSV files are new in v11. The original source workbooks remain unchanged in `raw/18142145/` and the v3 files remain preserved in `raw/14059681/`.

The Zenodo records API conceptdoi field identifies v3, v11 and model-code record 18142127 under concept DOI 10.5281/zenodo.11200961. The landing pages separately display 10.5281/zenodo.11200978 in related-work/identifier metadata; it is not the concept DOI for this version family. This is a true version-lineage comparison, not two unrelated datasets.

## 2. Process-unit emissions table

The exported process-unit emissions workbook contains 1,062 refinery records and nine source data fields:

- refinery number;
- region;
- configuration type;
- CO₂ emissions from furnaces and boilers (kg/bbl);
- CO₂ emissions from SMR (kg/bbl);
- CO₂ emissions from FCC (kg/bbl);
- hydrogen produced by SMR (kg/bbl);
- coke produced by FCC (kg/bbl);
- CO₂ emissions from refinery fuel gas (RFG) (kg/bbl).

All 1,062 rows have a unique refinery number from 1 to 1,062. No blank cells were found in the nine data fields in this exported table. The records cover ten regions and ten detailed configuration labels.

### Configuration-label crosswalk

The process-unit workbook and Figure 4a have the same 1,062 refinery IDs in the same row order. Their configuration labels are not always written at the same level of detail. The ID-based crosswalk is exact for all rows:

| Process-unit workbook label | Figure 4a label | Records |
|---|---|---:|
| Deep coking (FCC) | Deep (FCC) | 70 |
| Deep cracking (FCC) | Deep (FCC) | 51 |
| Deep coking (FCC&GO-HC) | Deep (FCC&GO-HC) | 147 |
| Deep cracking (FCC&GO-HC) | Deep (FCC&GO-HC) | 110 |
| Hydroskimming | Hydroskimming | 503 |
| `Mediumn (FCC&GO-HC)` | Medium (FCC&GO-HC) | 66 |
| Medium (FCC) | Medium (FCC) | 96 |
| Deep coking (GO-HC) | Deep (GO-HC) | 3 |
| Deep cracking (GO-HC) | Deep (GO-HC) | 4 |
| Medium (GO-HC) | Medium (GO-HC) | 12 |

The string `Mediumn` is preserved as found in the source; it is a probable spelling error, not silently corrected source data. The crosswalk should be applied only in a derived table, retaining the original label and refinery ID.

Machine-readable derived files: [REFINERY-ID-CROSSWALK.csv](REFINERY-ID-CROSSWALK.csv) joins all 1,062 records by refinery ID; [CONFIGURATION-CROSSWALK.csv](CONFIGURATION-CROSSWALK.csv) records the ten detailed-to-aggregated label mappings. Both are regenerated and checked by the refinery audit workflow.

The FCC emissions and coke-production fields each contain 519 zero values. These are source values, not missing-value markers; retain them as zero unless the paper or source documentation establishes a different interpretation.

## 3. Version comparison: v3 versus v11

The workbook comparison is recorded in `RELATED-DEPOSIT-COMPARISON.csv`.

- `Real-world examples.xlsx` is byte-identical across versions.
- The process-unit carbon-emissions workbook has zero changed non-empty cells in the cell-level comparison, although its file SHA-256 differs. The numerical cell content therefore appears unchanged; the binary difference should not be interpreted as a data-value change.
- `The future economic costs and learning rates...` workbook has 720 changed non-empty cells.
- Figure 2 and Figure 3 contain multiple changed cells.
- Figure 4 contains substantive changes, including 962 changed cells in Figure 4a. In sheets 4d/4g/4j/4m, the comparison reports a major row-count change from 14,055 non-empty rows in v3 to 356 in v11. This requires interpretation against the article before combining the versions.
- Figure 5 contains substantial cell-level changes.
- The two uncertainty CSVs are new in v11.

Do not overwrite v3 with v11. Retain the comparison file, source checksums and version-specific workbooks.

## 4. Technology-cost table: screening flags

The technology-cost workbook contains 51 annual rows covering 2021–2070. It reports multiple cost series in 2020 US dollars per barrel, per tonne of CO₂ and per kilogram of hydrogen. Several learning-rate columns contain negative values. The largest-magnitude value is -0.47758 in the final US2020/bbl series for 2022; its associated predicted value rises from 66.46 in 2021 to 98.2 in 2022. This is a source-recorded increase, not proof of corruption. The workbook does not identify the technology for this final series in its extracted header, so map it to the supplementary table/model input before interpreting it as a technology learning rate. Do not clip or replace it.

## 5. Real-world examples

The workbook contains 13 data records, including refinery-related CCS projects, pilot/demonstration facilities and other industrial examples. It is a contextual case list, not a time-series operating dataset or a complete refinery project inventory. Facility status, capture rates, dates and references need record-by-record verification before use as current operational facts.

## 6. Scientific suitability

**Suitable for:**
- plant-level and process-unit-level emissions baselining;
- comparing refinery configuration and regional decarbonization pathways;
- contextualizing emissions from furnaces/boilers, SMR and FCC;
- technology-cost and uncertainty-scenario analysis;
- selecting refinery classes for follow-up stream-level data acquisition.

**Not suitable by itself for:**
- reconstructing hot and cold process streams;
- calculating Pinch targets, heat duties or heat-capacity flow rates;
- exchanger-network design or retrofit optimization;
- fouling/coking degradation validation;
- training a refinery process-historian model.

The process-unit intensity fields are reported in kg/bbl. They are not annual plant emissions and cannot be summed into annual emissions without a compatible throughput basis. The article's process-emission boundary and excluded electricity-related emissions must also be retained when describing the dataset.

## 7. Remaining validation

1. Verify the interpretation of Figure 4d/4g/4j/4m version changes against the article's supplementary information.
2. Reconcile the technology-cost learning-rate outlier and all negative learning rates with source formulas.
3. Confirm the configuration crosswalk against the paper's definitions.
4. Verify the 13 real-world examples and their present-day status from primary project sources.
5. Keep all raw data immutable and perform any normalization in separate derived outputs.

**Disposition:** USEFUL REFINERY CONTEXT DATA; PROCESS-UNIT EMISSIONS TABLE PASSES STRUCTURAL COMPLETENESS AND ID-CROSSWALK CHECKS; COST AND VERSION-CHANGE FLAGS REMAIN OPEN. NOT A STREAM-LEVEL HEN DATASET.


## Process-unit intensity vector replication audit — 2026-12-17

A reproducible audit of the 1,062-row refinery-ID crosswalk found:
- 1,062 unique refinery IDs.
- 52 unique six-field vectors across furnace/boiler, SMR, FCC and RFG CO2 intensities plus H2 and coke outputs.
- 1,052 rows (99.06%) belong to vectors repeated at least twice; only 10 vectors are singletons; the largest vector group contains 166 refinery rows.
- Within each of the ten detailed process configurations, only 3–6 unique vectors occur.

This is strong evidence that the six process-unit intensity fields behave as a limited set of configuration/archetype-derived values rather than 1,062 independent measured observations. The associated 2026 paper describes its 2020 baseline process-unit emissions inventory as PRELIM-model-based (Ma et al., Nature Chemical Engineering, 2026, DOI 10.1038/s44286-026-00394-z).

**ML implication:** a random refinery-row split can place identical six-field vectors in train and test. Any model using these fields must use grouped evaluation by intensity-vector hash, raw process configuration and region, with the number of unique groups reported. These data remain suitable for process-unit emissions and decarbonization screening, not heat-exchanger design or fouling prediction.

Reproducible outputs are stored in `process-unit-intensity-replication/`; CI run 50076438377 completed successfully.
