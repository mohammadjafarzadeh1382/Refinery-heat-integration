# Rijeka 2025 refinery fouling dataset — raw-data acquisition specification

## Published dataset description
Željka Ujević Andrijić and Nikola Rimac, *Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting*, Sensors 25(16), 4936 (9 August 2025), DOI: https://doi.org/10.3390/s25164936.

Article: https://www.mdpi.com/1424-8220/25/16/4936

The paper reports 61,170 observations at five-minute sampling for six variables. The public article contains descriptive statistics and metadata, not the row-level historian file. Its Data Availability Statement says the data are available on request from the corresponding authors.

## Required delivery package
Request the source files in their original form, plus a non-proprietary CSV export if the historian export is proprietary.

### Required columns
- timestamp_original
- timestamp_timezone_or_UTC_offset
- hot_mass_flow_kg_s
- cold_mass_flow_kg_s
- hot_inlet_temperature_K
- hot_outlet_temperature_K
- cold_inlet_temperature_K
- cold_outlet_temperature_K

### Required quality and event metadata
- original historian tag for each variable
- instrument ID, measurement location and engineering range
- raw value and engineering-unit conversion, where applicable
- missing-value flag and original missing-value code
- imputed value flag and imputation method, without overwriting raw values
- sensor maintenance/calibration periods
- exchanger cleaning/overhaul start and end dates
- operating mode / throughput / feed-type change flags
- feed/crude blend identity mapped to anonymized codes A–D
- process shutdown, startup, trip and abnormal-operation event log
- clock basis, daylight-saving treatment and timestamp gaps
- permitted research use, redistribution and publication terms

## Variable dictionary
The six published variable names, physical descriptions, units, sample counts, cadence and timestamp availability are in `processed/time-series-variable-dictionary.csv`.

## Published descriptive summaries
`processed/process-data-summary.csv`, `processed/crude-oil-properties-summary.csv` and `processed/exchanger-geometry.csv` are transcriptions of published summary tables/metadata. They are not raw time-series observations.

## Minimum validation on receipt
1. Confirm exactly 61,170 valid timestamps or obtain the authors' explanation for any row-count difference.
2. Check 5-minute cadence, duplicates, timezone, daylight-saving transitions and missing intervals.
3. Preserve raw and preprocessed files separately; do not overwrite raw values with imputed values.
4. Recalculate six-variable summary statistics and compare with the article's Table 2.
5. Check hot/cold temperature directions and mass-flow plausibility; do not infer exchanger duty without Cp/composition and a stated enthalpy basis.
6. Cross-reference event logs to the clean-start/overhaul period and feed transitions.
7. Record source file hashes, delivery date, provider, licence and permission.

## Contact
Use the corresponding-author details on the publisher article. No request or email is claimed to have been sent by this repository update.
