# SOPC Suez atmospheric distillation unit — evidence register

## Primary source
Abo-mousa et al. (2023), *Graphical analysis and revamping of crude distillation units under variable operational scenarios*, Case Studies in Chemical and Environmental Engineering 8, 100490. DOI: https://doi.org/10.1016/j.cscee.2023.100490. Open institutional copy: https://discovery.ucl.ac.uk/id/eprint/10180304/

The paper explicitly identifies SOPC (Suez Oil Petroleum Company, Suez, Egypt) as the source of actual industrial data. The unit processes more than 5,000 t/day and is studied in two operating modes.

## Archived data
- `published-utility-benchmarks.csv`: aggregate utilities and pinch targets explicitly reported in the article. Values are not raw historian records.
- No stream-level CSV is supplied because the underlying data are marked confidential and the supplementary workbook was not retrieved in this audit.

## Supplementary stream data mentioned by the paper
- Table S1: first mode, stream supply/target temperatures, duties, flow rates and specific heat capacities.
- Table S5: second mode, same categories.
- The article states that supplementary data can be found online via the DOI, but the UCL repository copy inspected here only exposed the main PDF. The paper's data-availability statement says: "The data that has been used is confidential." Therefore the exact supplement file has not been verified/downloaded here. Do not invent rows from figures.

## Eligibility
Useful now for aggregate-level HEN/pinch/utility benchmarking and mode-to-mode comparisons. Not currently suitable for independent per-stream energy-balance closure, time-series fouling prediction, or field validation. Retrofit savings are model/scenario results, not independently measured realized post-retrofit outcomes.

## Critical lineage note
Do not merge with Hussein et al. (2021), *Retrofitting design of heat exchanger networks using Aspen-HYSYS*, which describes a “Middle East Petroleum Refinery” with ten exchangers. The 2021 article does not prove that its plant is SOPC.

## Source-internal numeric discrepancies
- Mode 1 cooling: prose components sum to 26.0941 MW (reported as 26.09 MW), but Table 3 reports 25.816 MW for base-case cold utility. Both are archived as separate source values.
- Mode 2 hot utility: components 23.94 + 4.30 MW = 28.24 MW, while the conclusion states 28.28 MW. The 0.04 MW discrepancy is retained.
- Do not merge plant base, simulated base, graphical solution and Aspen solution into one baseline.
