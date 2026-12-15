# Refinery CDU preheat-train fouling study (published summary data)

## Source
Željka Ujević Andrijić and Nikola Rimac, “Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting,” *Sensors*, 25(16), 4936 (9 August 2025). DOI: https://doi.org/10.3390/s25164936
Article: https://www.mdpi.com/1424-8220/25/16/4936

## What is archived here
- `processed/process-data-summary.csv`: the six process variables' reported descriptive statistics (61,170 samples per variable).
- `processed/crude-oil-properties-summary.csv`: article-reported laboratory property summaries for four confidential crude blends A–D.
- `processed/exchanger-geometry.csv`: published geometry and service details for the examined exchanger.\n- `processed/published-source-metadata.csv`: structured metadata for the six channels, 61,170 observations, five-minute interval and published exchanger geometry; contains no raw time-series readings.
- `DATA-AVAILABILITY.txt`: exact availability limitation.

## Critical limitation
The article reports 61,170 operating observations sampled at five-minute intervals over slightly more than seven months. However, its Data Availability Statement says that the data are available **on request from the corresponding authors**. The raw time-series file was not publicly downloadable at this acquisition step and is not included here. The CSV files in this folder are only the published summary tables/metadata transcribed from the open article; they are not the raw 61,170-row time series.

The study concerns a real CDU preheat-train exchanger and real plant operating data, but the raw dataset should only be used after the authors provide it and its reuse conditions are clarified. Do not generate or infer the missing time-series records from the reported summary statistics.

## Potential research use
This source can support method design for fouling-aware modeling, selection of measured variables, realistic scale and variability checks, and exchanger geometry context. It cannot yet serve as a row-level time-series training/validation dataset.

## Time-series variable dictionary and acquisition protocol
- `processed/time-series-variable-dictionary.csv` records the six published channels, units, role, count and five-minute interval. Exact absolute timestamps and timezone are not present in the publicly available article tables.
- `RAW-DATA-REQUEST-SPECIFICATION.md` defines the required raw/preprocessed files, sensor metadata, event flags, timestamp conventions and intake checks.
- The row-level 61,170-observation series remains author-request-only. The dictionary is a schema/provenance aid and contains no fabricated readings.
