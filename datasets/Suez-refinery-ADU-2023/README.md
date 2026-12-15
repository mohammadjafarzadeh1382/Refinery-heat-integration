# Suez Oil Petroleum Company – crude atmospheric distillation unit HEN retrofit (2023)

## Primary source
Amany G. Abo-mousa, Dina A. Kamel, Hany A. Elazab, Mamdouh A. Gadalla and Mai K. Fouad (2023), “Graphical analysis and revamping of crude distillation units under variable operational scenarios,” *Case Studies in Chemical and Environmental Engineering*, 8, 100490.
- DOI: https://doi.org/10.1016/j.cscee.2023.100490
- UCL repository: https://discovery.ucl.ac.uk/id/eprint/10180304/
- Open full text: https://discovery.ucl.ac.uk/id/eprint/10180304/1/1-s2.0-S2666016423001950-main.pdf
- Available online: 20 September 2023.
- Licence: CC BY-NC-ND 4.0 (the article PDF states this explicitly).

## Industrial origin
The paper uses actual industrial data supplied by Suez Oil Petroleum Company (SOPC), Egypt. It concerns an atmospheric crude distillation unit processing more than 5,000 tonnes/day of crude under two operating modes: without naphtha stabilizer (reformer operating) and with naphtha stabilizer (LPG separated from naphtha). The paper says its HEN simulation was validated against real plant data.

## Data availability – important
The article explicitly states: “The data that has been used is confidential.” It references supplementary Table S1 as containing supply/target temperatures, heat duties, flow rates and specific heat capacities, but no publicly accessible supplementary file was verified during this acquisition. Therefore:
- No hot/cold stream CSV has been created.
- No values from the confidential Table S1 have been guessed or reconstructed.
- Only aggregate quantities and the fully visible results in Tables 3 and 4 are transcribed in `processed/`.
- Full stream-level data would require permission/access from the corresponding authors or SOPC.

This is a valuable refinery case for which the desired stream variables are known to exist, but the raw supporting table is not presently available in this repository.

## Archived files
- `processed/published-system-summary.csv`: unit-level capacity, base utility demand, exchanger count and pinch/target temperatures.
- `processed/operational-scenario-results.csv`: the visible numerical results from Tables 3 and 4, including utility, energy savings, cost, capex and payback values.
- `DATA-AVAILABILITY.txt`: exact limits on the unavailable confidential streams table.

## Main published results
**Mode 1 – without naphtha stabilizer:** existing hot utility is 23.94 MW; graphical target is 20.71 MW, with cold utility 22.8 MW in Table 3. The paper's targeting discussion gives a cold target of 22.86 MW. It reports 13.5% hot-utility savings and 12.3% cold-utility savings, with $337,989.83 capital cost and 0.8-year payback for the graphical solution.

**Mode 2 – with naphtha stabilizer:** base hot/cold utilities are 28.24/30.3941 MW. The graphical solution without HP steam reports 22.937 MW hot utility, 25.347 MW cold utility, 18.7%/19.6% energy savings and 0.98-year payback. With HP steam, the paper reports 22.937 MW hot utility, 24.412 MW cold utility and 0.28-year payback.

The article's Table 4 and prose contain several scenarios with and without HP steam; the CSV preserves the table's column structure explicitly. Do not merge the different cases or compare payback without considering utility configuration and the capital/operating assumptions.

## Licence and reuse
CC BY-NC-ND 4.0 permits non-commercial redistribution of the unmodified article with attribution, but not adapted/derivative redistribution. This repository therefore records selected bibliographic metadata and independently authored aggregate-data notes, but does not reproduce the article or the confidential supplementary stream table. Review the original licence before distributing any derivative extraction or using the source commercially.
