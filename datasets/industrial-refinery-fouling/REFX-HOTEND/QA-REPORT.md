# QA report — REF-X / Imperial hot-end refinery preheat-train evidence

**Review date:** 2026-12-17  
**Scope:** Lozano-Santamaria & Macchietto (2022) and Diaz-Bejarano et al. (2019).

## 1. Publication and network lineage

The 2022 five-exchanger hot-end network and 2019 E04 shell-side fouling case share the same refinery hot-end context and exchanger identifiers E04, E02AB and E05AB. The 2019 paper explicitly places E04 in the same network as E02AB and E05AB; the 2022 paper describes a five-exchanger network with four double-shell exchangers based on previously published HEN/operating conditions.

**Disposition:** high-confidence related network family; exact timestamp/row overlap between the 1,240-day and 1,174-day histories is not proven. Keep the two source windows separate and do not concatenate or count them as independent refinery datasets.

## 2. 2022 industrial network case

- Five exchangers, four of them double-shell.
- Plant flow and stream temperatures reported as daily averages over 1,240 days.
- One continuous control degree of freedom: crude flow split between parallel branches.
- Table 3 reports exchanger configuration, geometry, fouling and cleaning parameters; Table 4 reports stream inlet conditions and physical-property parameters.
- The paper also compares two dynamic models over 37 exchangers in eight networks. These are model-comparison cases and must not be counted as 37 independent plant Historian datasets.
- For the industrial case, Model B optimizes cleaning and flow split over a one-year scenario; Model A simulates the same decisions. The reported operating-cost difference is 1.4%. This is model-to-model validation, not comparison against an independently observed future operating outcome.

## 3. 2019 E04 shell-side fouling case

- One single-shell E04 at the hot end; E02AB and E05AB are adjacent double-shell exchangers in the same network.
- 1,174 days of daily average inlet/outlet temperatures and flow rates for both fluids.
- Estimation period P1: 445 days. Prediction periods P2+P3: 729 days, including two intermediate cleanings.
- Gross-error filtering is applied. Remaining heat-balance residual is reported within ±10%.
- The duty used in fouling analysis is the average of tube-side and shell-side calculated duties, not an exact direct heat-duty measurement.
- Fouling resistance is apparent and model-derived; shell-side deposit parameters are estimated using measured temperatures/flows and assumptions from adjacent units.
- The paper reports about 40% of E04 resistance on the shell side at the end of P1, shell-side deposit thickness about 2.5 mm, and tube-to-baffle clearance blockage after 120 days. These are model estimates, not direct physical deposit measurements.
- Fluid Cp, conductivity, viscosity and density are calculated locally over time using correlations.

The 445/729 split is a same-site temporal prediction test and is valuable evidence. It is not independent external validation on another refinery.

## 4. Data availability and limitations

No complete raw 1,240-day or 1,174-day Historian file was found in the repository or public source pages. The papers publish summary tables, plots and derived/modelled outputs, but not the row-level time series, complete timestamps, tag dictionary or raw quality flags.

Daily averages are reported; the original subdaily sampling cadence is unknown. The two data windows may overlap or represent different cuts of the same plant history. Do not treat them as independent without author confirmation.

The 2022 article is CC BY-NC-ND 4.0. Preserve attribution and do not publish altered figures or derivative visualizations without rights review.

## 5. Acceptance

**PASS:** 24-row source-evidence ledger and source-lineage checks.  
**ACCEPTED AS:** high-value industrial refinery temporal-validation case family and dynamic fouling model reference.  
**NOT ACCEPTED AS:** public raw Historian dataset, independently verified 1,240-day CSV, or external refinery validation set.

## 6. Open actions

1. Request the 1,240-day daily data, exact date range, tags, units and missingness mask.
2. Request the 1,174-day E04 dataset and exact relationship to the 1,240-day record.
3. Request Table 3/Table 4 machine-readable files and original source data.
4. Obtain cleaning-event dates and raw measured outlet temperatures to reproduce the 445/729 temporal test.
5. Reconcile tube-side and shell-side heat duties independently and inspect ±10% balance residuals.
6. Obtain written permission before redistributing derivative figures or datasets.


## 2020 publication cross-check

Lozano Santamaria & Macchietto (2020), *Processes* 8(12), 1623, DOI 10.3390/pr8121623, is an additional same-network publication. It reports five physical exchangers represented by nine model sections and 1,240 daily-average operating days; Tables A2/A3 provide geometry, fouling, cleaning and economic parameters transcribed in `datasets/refinery-preheat-train-2020/` under CC BY 4.0. The 2022 dynamic-model paper is a related publication of the same network and must not be counted as an independent plant. The 2019 E04 paper shares the E04/E02AB/E05AB hot-end context; exact row overlap remains unverified.


## Comprehensive primary-source audit closeout (2026-12-17)

Full findings: literature/PREEM-REFX-COMPREHENSIVE-PRIMARY-SOURCE-AUDIT-2026-12-17.md.

Key corrections and controls:
- 1,240-day/22-channel network record = 5 flow + 17 temperature indicators; 27,280 channel-time values. Figure 15 is a 10-channel inlet subset, not the complete dataset.
- Thesis model-fitting subset of days 250–450 is 200 days. Keep distinct from 2019 E04 paper's 445-day P1 estimation + 729-day P2/P3 forward prediction (1,174 days).
- The E04 article's remaining heat-balance residual is within ±10% after gross-error filtering; analysis duty is the average of tube-side and shell-side calculations. The thesis separately notes nonzero systematic duty mismatch potentially due to physical-property specifications or unmodelled heat loss.
- Pressure drop is not a direct measured plant validation variable in the thesis; soft-sensor/model predictions are not measured pressure.
- E04's shell-side 40% Rf share, ~2.5 mm deposit and 120-day tube-to-baffle blockage are model estimates, not measured deposit/clearance observations.
- 2022 37 exchangers/eight HENs refers to model comparison; it is not 37 independent plant datasets. The 1.4% cost comparison is Model B optimization versus Model A simulation of the same decisions.
- The Table 3 CSV is a transcription from the rendered table; publisher CSV export was not obtained. Table 4 is separate. 2020 A2/A3 tables are model inputs/assumptions, not raw historian.
- Closeout: public-source review complete; raw historian and author-confirmed overlap crosswalk remain unavailable.
