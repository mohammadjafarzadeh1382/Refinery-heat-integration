# INA/MOL Rijeka — 2025 high-frequency fouling dataset

## Status
Raw file is not publicly attached to the paper. The Data Availability Statement says the data are available on request from the corresponding authors. This repository stores the published summary tables, not the 61,170 observations.

## Source
Ujević Andrijić, Ž. & Rimac, N. (2025). “Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting.” Sensors, 25(16), 4936. DOI: https://doi.org/10.3390/s25164936
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC12390047/
- Publisher: https://www.mdpi.com/1424-8220/25/16/4936
- Corresponding author: Nikola Rimac, nrimac@fkit.unizg.hr
- Co-author: Željka Ujević Andrijić, zujevic@fkit.unizg.hr

## Related earlier Rijeka study
Ujević Andrijić, Bolf, Rimac & Brzović (2022), “Fouling Detection in Industrial Heat Exchanger Using Number of Transfer Units Method, Neural Network, and Nonlinear Finite Impulse Response Models.” Heat Transfer Engineering 43(21), 1852–1866. DOI https://doi.org/10.1080/01457632.2021.2016149. The article confirms continuously measured temperatures and flow rates from the INA/MOL Rijeka plant history database, but the accessible publication record does not state a row count or provide the raw file. It is the same refinery but should not be assumed to be the exact same exchanger/time window as the 2025 dataset without author confirmation.

## Verified scope
- Plant: INA/MOL Rijeka refinery, Croatia.
- Equipment: one industrial shell-and-tube exchanger, TEMA AES.
- Hot fluid: atmospheric residue; cold fluid: reduced crude.
- Source: plant history database.
- Sampling: 5 minutes.
- Selected operating run: 61,170 observations, slightly over seven full months, selected from one year of refinery production; from after overhaul/cleaning to next shutdown.
- Six channels: hot and cold mass flow; hot and cold inlet and outlet temperatures.
- Preprocessing: paper reports removal/replacement of outliers and local mean imputation for short missing-value segments. Raw and cleaned versions and exact masks are not public.

## Published numeric material stored
- ../published-summary/rijeka-2025-process-statistics.csv — exact Table 2 descriptive statistics.
- ../published-summary/rijeka-2025-exchanger-geometry.csv — exact Table 1 geometry.
- ../published-summary/rijeka-2025-crude-lab-statistics.csv — exact Table 3 crude laboratory statistics.

These are publication-level summaries, not substitute raw records.

## Request
Request original 61,170-row CSV/XLSX with timestamps; raw and cleaned versions; historian tags, units, sensor locations and timezone; missing/outlier masks and preprocessing log; overhaul/cleaning/shutdown events; crude-batch labels A–D and lab sample dates; data-use and redistribution permissions.

Do not infer timestamps or synthesize records from published means, standard deviations, minima or maxima.
