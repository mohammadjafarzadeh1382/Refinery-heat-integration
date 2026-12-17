# Staging sampling coverage report

- Workbook sheets profiled: 84
- Workbook sheets with bounded/incomplete cell extraction: 21
- Omitted nonempty cells lower bound across incomplete sheets: 201,579
- Workbook sampling is deterministic row-major extraction, not random sampling.
- The long-form staging table is a source-cell staging artifact, not a row-level process-observation dataset.
- CSV sources are extracted in full; workbook sheets over their configured cap are incomplete in this staging layer.
- Use dataset-specific normalized exports when available; do not train on this bounded staging table as if it were complete.

| Dataset class | Source file | Sheet | Profiled nonempty cells | Retained cells | Omitted lower bound |
|---|---|---|---:|---:|---:|
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_TS_pressure drop_short-term.xlsx | 20241113_deltaP | 21381 | 5000 | 16381 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_TS_pressure drop_long-term.xlsx | 2024_11_15_AM | 9009 | 5000 | 4009 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_TS_pressure drop_long-term.xlsx | 2024_11_15_PM | 11862 | 5000 | 6862 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_TS_pressure drop_long-term.xlsx | 2024_11_16_PM | 13305 | 5000 | 8305 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_TS_pressure drop_long-term.xlsx | 2024_11_17_PM | 10866 | 5000 | 5866 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_TS_pressure drop_long-term.xlsx | 2024_11_18_AM | 11148 | 5000 | 6148 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_TS_pressure drop_long-term.xlsx | 2024_11_18_PM | 10485 | 5000 | 5485 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_TS_pressure drop_long-term.xlsx | 2024_11_19_AM | 8964 | 5000 | 3964 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_SS_pressure drop_long-term.xlsx | 2024_11_04_AM | 10170 | 5000 | 5170 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_SS_pressure drop_long-term.xlsx | 2024_11_4_PM | 10905 | 5000 | 5905 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_SS_pressure drop_long-term.xlsx | 2024_11_5_AM | 8646 | 5000 | 3646 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_SS_pressure drop_long-term.xlsx | 2024_11_5_PM | 9963 | 5000 | 4963 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_SS_pressure drop_long-term.xlsx | 2024_11_6_AM | 9387 | 5000 | 4387 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_SS_temperatures_long-term.xlsx | 2024_11_04_AM | 30137 | 5000 | 25137 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_11_Raw_data_SS_temperatures_long-term.xlsx | 2024_11_04_PM | 33608 | 5000 | 28608 |
| fouling_experimental | datasets/open-data-2022-plus/raw/18755474/2024_10_Raw_data_SS_pressure drop_short-term.xlsx | 20241029_deltaP | 6609 | 5000 | 1609 |
| refinery_context | datasets/open-data-2022-plus/raw/14059681/The plant-level_ process unit-based carbon emission data for global refineries.xlsx | Sheet1 | 9558 | 5000 | 4558 |
| refinery_context | datasets/open-data-2022-plus/raw/14059681/Figure 4.xlsx | Figure 4d | 20144 | 5000 | 15144 |
| refinery_context | datasets/open-data-2022-plus/raw/14059681/Figure 4.xlsx | Figure 4g | 20144 | 5000 | 15144 |
| refinery_context | datasets/open-data-2022-plus/raw/14059681/Figure 4.xlsx | Figure 4j | 20144 | 5000 | 15144 |
| refinery_context | datasets/open-data-2022-plus/raw/14059681/Figure 4.xlsx | Figure 4m | 20144 | 5000 | 15144 |

## Automated validation

The sheet inventory, sampling audit and omitted-cell lower bound passed the deterministic validator in canonical CI run [50075442783](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50075442783). The reported 201,579 omitted cells remain a lower bound for the 21 incomplete workbook sheets; this does not imply the remaining sources are complete.
