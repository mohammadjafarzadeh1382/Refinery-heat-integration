# REF-X 1,240-day refinery preheat-train dataset — primary-source evidence and limits

## Primary sources

1. Federico Lozano Santamaría (2020), *Optimization of refinery preheat trains undergoing fouling: control, cleaning scheduling, retrofit and their integration*, PhD thesis, Imperial College London, Department of Chemical Engineering, June 2020.
   - Public source PDF: https://files.core.ac.uk/download/511316852.pdf
   - The thesis declares CC BY-NC-ND 4.0 unless otherwise indicated. The original PDF may be retained and redistributed only unchanged, non-commercially, with attribution and the licence link.
   - Relevant printed pages: 136–141 (Chapter 4.5, real-plant validation), 212 onward (Chapter 7 online optimization).
2. Federico Lozano-Santamaria and Sandro Macchietto (2022), “Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling,” *Heat Transfer Engineering*, 43(15–16), 1349–1364. DOI: https://doi.org/10.1080/01457632.2021.1963537.
   - Public full text: https://www.tandfonline.com/doi/full/10.1080/01457632.2021.1963537
   - CC BY-NC-ND 4.0.
3. Federico Lozano-Santamaria et al. (2020), “Stability of Optimal Closed-Loop Cleaning Scheduling and Control with Application to Heat Exchanger Networks under Fouling,” *Processes*, 8(12), 1623. DOI: https://doi.org/10.3390/pr8121623.
   - Public full text: https://www.mdpi.com/2227-9717/8/12/1623

## Verified measurement scope from the thesis

The thesis describes the industrial REF-X preheat-train measurement set as follows:

- Operating period: 3.5 years.
- Number of daily-average time points: 1,240.
- Number of flow indicators: 5.
- Number of temperature indicators: 17.
- Total channel values if represented as a complete rectangular panel: 1,240 × 22 = 27,280 point-values.
- Measurement frequency: daily averages.
- Measurement scope: for each exchanger (not each shell), inlet flow rates and tube-/shell-side temperatures.
- The thesis identifies five physical exchangers, with four double-shell exchangers represented as nine model sections in the dynamic model.
- Direct pressure measurements were not available for the plant case. Pressure-drop profiles in parts of the validation are predicted/soft-sensed by the distributed model and must not be re-labelled as measured historian data.

The 2022 paper independently describes the plant measurements as daily-average flow rates and stream temperatures over 1,240 days. The 2020 *Processes* paper also uses this REF-X preheat-train case and describes a 1,240-day closed-loop analysis. These publications are complementary descriptions of the same industrial case; do not count them as separate 1,240-day datasets.

## Published preprocessing / quality-control information

The thesis reports:
- Abnormal observations were filtered.
- Missing measurements were estimated using a time-series approach.
- A Hodrick–Prescott filter was used with smoothing parameter 1,300; observations outside the 95% confidence interval were discarded.
- A separate heat-duty consistency check compared duties inferred from tube-side and shell-side measurements. When an outlier was discarded, all measurements for that exchanger at that time point were discarded.
- Reported excluded fractions were 1.64% of tube-side flow observations, 1.46% of shell-side flow observations, 2.14% of tube-side temperature observations, and 1.98% of shell-side temperature observations.
- The thesis notes a systematic difference between tube-side and shell-side duties, potentially associated with physical-property specifications or unmodelled heat losses.

These percentages and methods are source-reported summaries. They do not reconstruct the individual raw/filtered/imputed values or the timestamps.

## Data dictionary requirements for the actual delivery

The 22 channels must be obtained with their original historian tags and units, not guessed from plot colours or graph labels. On receipt, the dataset should contain:
- timestamp and exact date/time basis;
- five original flow-indicator columns, with flow type and units (mass or volumetric);
- seventeen original temperature-indicator columns, with stream side, inlet/outlet location and units;
- exchanger/stream/tag crosswalk;
- original raw values;
- original quality codes and sensor maintenance/calibration flags, if available;
- separate filtered values, excluded-point mask, imputed values and imputation method;
- cleaning, shutdown, startup, bypass and operating-mode events;
- licence/data-use agreement and SHA-256 for each delivered file.

Do not assume the five flow channels all have the same physical basis; the thesis example explicitly discusses volumetric flow for E01A/B. Original units and tag mapping must be retained.

## Current acquisition result

The thesis and papers are public and can provide provenance, channel counts, and preprocessing details. The row-level 1,240 × 22 historian panel is **not published as a downloadable data file** in these sources. No time series is synthesized from figures or summary percentages. The corresponding author / refinery data owner must supply the raw and processed exports and authorize their use.

## Source-integrity note

The thesis and the 2022 paper carry CC BY-NC-ND 4.0 terms. Preserve any downloaded source PDF unchanged. The source figures and tables are not digitized or transformed into new data records in this folder.
