# Suez Oil Petroleum Company – crude atmospheric distillation unit HEN retrofit (2023)

## Primary source
Amany G. Abo-mousa, Dina A. Kamel, Hany A. Elazab, Mamdouh A. Gadalla and Mai K. Fouad (2023), “Graphical analysis and revamping of crude distillation units under variable operational scenarios,” *Case Studies in Chemical and Environmental Engineering*, 8, 100490.
- DOI: https://doi.org/10.1016/j.cscee.2023.100490
- UCL repository: https://discovery.ucl.ac.uk/id/eprint/10180304/
- Open full text: https://discovery.ucl.ac.uk/id/eprint/10180304/1/1-s2.0-S2666016423001950-main.pdf
- Published online 20 September 2023.
- Licence on article: CC BY-NC-ND 4.0.

## Industrial origin
The paper uses actual industrial data supplied by Suez Oil Petroleum Company (SOPC), Egypt. It concerns an atmospheric crude distillation unit processing more than 5,000 tonnes/day of crude under two operating modes: without naphtha stabilizer and with naphtha stabilizer. The authors say the HEN model was validated using actual plant data.

## Data availability – important
The article refers to supplementary Table S1 for mode 1 hot/cold stream supply and target temperatures, heat duties, flow rates and specific heat capacities (Section 3.1.1, printed p. 4), and supplementary Table S5 for mode 2 stream data (Section 3.2.1, printed p. 7). Tables S2–S4 are additional column/side-stripper/pump-around model inputs. Table 3 is printed p. 4, Table 4 p. 8, and the Data Availability statement on p. 9 explicitly says: “The data that has been used is confidential.” The reviewed UCL repository record provides the main article PDF; no downloadable S1/S5 workbook was verified during this acquisition. Therefore:
- No hot/cold stream CSV has been created.
- No values from the confidential Tables S1/S5 have been guessed or reconstructed.
- Only aggregate quantities and visible results from Tables 3 and 4 are transcribed in `processed/`.
- Full stream-level data require permission/access from the corresponding authors or SOPC, and confirmation that supplementary files may be reused.

## Archived files
- `processed/published-system-summary.csv`: unit-level capacity, base utility demand, exchanger count and pinch/target temperatures.
- `processed/operational-scenario-results.csv`: visible results from Tables 3 and 4 including utilities, crude temperatures, savings, costs, capex and payback.
- `processed/source-consistency-notes.csv`: differences between Table values and narrative/conclusion values in the paper.
- `DATA-AVAILABILITY.txt`: exact limit on the confidential stream table.

## Main published results
**Mode 1 – without naphtha stabilizer:** Table 3 gives base utility demand of 23.94 MW hot and 25.816 MW cold. The graphical solution reports 20.71 MW hot and 22.80 MW cold, 13.5% and 12.3% savings, capital cost $337,989.83 and payback 0.8 years. The article prose separately reports 26.09 MW current cold utility and 22.86 MW cold target; these differ from Table 3 and are kept in the source-consistency file.

**Mode 2 – with naphtha stabilizer:** Table 4 reports a base case of 28.24/30.3941 MW hot/cold utility. The manual solution without HP steam reports 23.207/25.347 MW and payback 1.26 years. The graphical solution without HP steam is tabulated as 22.2743/24.412 MW, with 21.1%/19.6% savings and 0.98-year payback. Table 4 also reports separate with-HP-steam cost-saving/payback alternatives, but it does not provide corresponding hot/cold duty entries for those two columns; those cells are left blank.

The narrative in Section 3.2.3.2 instead gives 22.937 MW hot utility and 7.497 MW water-cooling duty plus 17.851 MW air-cooler load; the conclusion gives hot/cold targets of 22.2/24.35 MW. These are not identical to Table 4 values. All are preserved separately in `source-consistency-notes.csv`; do not silently select one as the unique target.

## Licence and reuse
The article is CC BY-NC-ND 4.0. This permits non-commercial redistribution of the unmodified article with attribution, but restricts adapted/derivative redistribution. This folder contains independently authored metadata and aggregate transcription, not a copy of the article or the confidential supplementary stream table. Review the original licence before distributing derivatives or using the source commercially.


## Engineering QA update — 17 December 2026

- Detailed aggregate scenario and provenance review: [QA-REPORT.md](QA-REPORT.md).
- Transparent recalculation of published utility savings: [validation/scenario-recalculation.csv](validation/scenario-recalculation.csv).
- Mode 1 Table 3 hot saving reproduces (13.49%); cold saving from Table 3 values is 11.69%, not the published 12.3%. The prose cooler sum and narrative target give 12.40%, indicating a different source basis.
- Mode 2 Table 4 graphical savings reproduce at 21.13% hot and 19.68% cold. Conflicting Section 3.2.3.2 and conclusion values are retained, not corrected.
- No confidential S1 stream table, raw Historian or stream-level values were obtained. The case remains aggregate-only.
