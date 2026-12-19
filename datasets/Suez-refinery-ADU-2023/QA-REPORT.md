# Suez ADU 2023 — source and aggregate scenario QA

**Review date:** 2026-12-17  
**Dataset class:** published industrial refinery aggregate/scenario case  
**Disposition:** ACCEPTED FOR AGGREGATE HEN SCENARIO COMPARISON; STREAM-LEVEL DATA BLOCKED; NOT RAW HISTORIAN.

## 1. Source and provenance

Abo-mousa et al. (2023), “Graphical analysis and revamping of crude distillation units under variable operational scenarios,” *Case Studies in Chemical and Environmental Engineering*, 8, 100490. DOI: https://doi.org/10.1016/j.cscee.2023.100490. Public full text is linked in the dataset README and UCL repository record.

The study concerns the atmospheric distillation unit at Suez Oil Petroleum Company (SOPC), Egypt. The authors report actual industrial operating data supplied by SOPC and an ADU capacity above 5,000 tonnes/day. Two modes are analysed: without and with a naphtha stabilizer. The article licence is CC BY-NC-ND 4.0; do not redistribute adapted/derivative material or use commercially without checking the licence and obtaining any required permission.

## 2. Data boundary

The paper refers to supplementary Table S1 for mode 1 hot/cold stream supply and target temperatures, heat duties, flow rates and specific heat capacities (Section 3.1.1, printed p. 4), and supplementary Table S5 for the corresponding mode 2 stream data (Section 3.2.1, printed p. 7). Tables S2–S4 provide column, side-stripper and pump-around simulation inputs. The main article reports Table 3 on printed p. 4 and Table 4 on printed p. 8; its Data Availability statement on printed p. 9 says the data used are confidential. No publicly downloadable S1/S5 workbook was verified in this review.

Consequently, this package contains only the visible aggregate/system results already transcribed in:
- `processed/published-system-summary.csv`
- `processed/operational-scenario-results.csv`
- `processed/source-consistency-notes.csv`

No individual stream rows, tag names, timestamps, flow rates, Cp values, exchanger-level duty series or Historian records have been inferred or fabricated. The 11 exchangers reported for Mode 1 are a published equipment count, not 11 time-series records.

## 3. Mode 1 — without naphtha stabilizer

### Published values retained separately

| Evidence location | Hot utility (MW) | Cold utility (MW) | Interpretation |
|---|---:|---:|---|
| Table 3 existing case | 23.94 | 25.816 | Tabulated base case |
| Table 3 graphical solution | 20.71 | 22.80 | Tabulated graphical target |
| Section 3.1 cooler narrative | — | 26.0941 | 3.5081 MW water cooler + 22.586 MW air cooler |
| Section 3.1 prose / conclusion target | 20.71 | 22.86 | Narrative target; not identical to Table 3 |
| Conclusion pinch | — | — | Hot pinch 257°C; cold pinch 232°C |

The cooler components sum to 26.0941 MW, which rounds to 26.09 MW. This is 0.2781 MW above the Table 3 base cold utility of 25.816 MW. The discrepancy is retained; the two baselines are not interchangeable.

### Recalculation

- Hot utility reduction from Table 3: (23.94 − 20.71) / 23.94 = **13.49%**, consistent with the published 13.5%.
- Cold utility reduction using Table 3 values: (25.816 − 22.80) / 25.816 = **11.69%**, not the published 12.3%.
- Using the narrative cooler sum and narrative target: (26.0941 − 22.86) / 26.0941 = **12.40%**, close to the published 12.3% after source rounding.
- Using narrative baseline and Table 3 target gives a different result again. Therefore the published cold-saving percentage appears to use a different baseline/target pair than the Table 3 pair. No preferred value is silently substituted.

The crude temperature before the fired heater is reported as 253°C in the existing case and 266°C for the Table 3 graphical solution. The article reports 11 heat-exchanger units for this mode.

## 4. Mode 2 — with naphtha stabilizer

### Table 4 values

| Case | Hot utility (MW) | Cold utility (MW) | Payback |
|---|---:|---:|---:|
| Existing | 28.24 | 30.3941 | — |
| Manual, without HP steam | 23.207 | 25.347 | 1.26 y |
| Graphical, without HP steam | 22.2743 | 24.412 | 0.98 y |

The Table 4 graphical solution reduces hot utility by **21.13%** and cold utility by **19.68%** relative to the Table 4 existing case. These reproduce the published 21.1% and 19.6% at source precision/rounding.

The Table 4 columns for alternatives “with HP steam” report cost/payback information but do not provide corresponding hot/cold duty values. Those missing duty cells remain missing; they are not reconstructed.

### Conflicting narrative and conclusion values

- Section 3.2.3.2 reports graphical hot utility of 22.937 MW, which is **0.6627 MW above** the Table 4 graphical value 22.2743 MW.
- The conclusion gives hot/cold targets of 22.2/24.35 MW, differing from Table 4 by −0.0743/−0.062 MW.
- The conclusion reports existing hot utility of 28.28 MW, while Table 4 reports 28.24 MW (difference +0.04 MW).
- The conclusion pinch temperatures are 195°C hot and 170°C cold.
- The crude is reported at 253°C before the fired heater in the existing case and 260.3°C for the Table 4 graphical case; the feed before the reboiler is 170°C existing and 179.8°C graphical.

These are source discrepancies, not corrected values. See `processed/source-consistency-notes.csv` for the existing structured record.

## 5. Scientific suitability

**Suitable for:**
- comparing published aggregate utility targets across two ADU operating modes;
- discussing pinch temperatures, utility savings, revamping costs and payback at case-study level;
- qualitative/aggregate HEN methodology comparisons.

**Not suitable for:**
- stream-level composite-curve reconstruction from this repository alone;
- exchanger-by-exchanger duty or fouling reconstruction;
- supervised fouling prediction, cleaning-event classification or pressure-drop trend modelling;
- independent validation against plant Historian.

The article's use of actual industrial data does not make the confidential underlying measurements publicly available. A published steady-state scenario table is not a timestamped historian panel.

## 6. Reproducibility and acceptance

Machine-readable evidence remains source-literal in the three CSV files listed above. A focused recalculation table is stored in `validation/scenario-recalculation.csv`. The QA is arithmetic and provenance review of published aggregate values; it is not a re-run of Aspen HYSYS or an independent reproduction of the authors' HEN synthesis.

**Open items:** obtain S1 only through an authorized route; confirm reuse permissions before any derivative redistribution; resolve Table 3/prose and Table 4/narrative conflicts from an authoritative author clarification if possible.

## 7. Final classification

`CLOSED_FOR_AGGREGATE_EVIDENCE_QA; TABLE_S1_CONFIDENTIAL_AND_NOT_OBTAINED; SOURCE_SCENARIO_CONFLICTS_PRESERVED; NOT_STREAM_LEVEL_HEN; NOT_RAW_HISTORIAN; NOT_FOULING_VALIDATION`.
