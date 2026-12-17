# INA/MOL Rijeka refinery — 2025 industrial fouling evidence

**Dataset ID:** INA-MOL-RIJEKA-FOULING-2025  
**Status:** source-level evidence archived; raw historian data not acquired.  
**Canonical audit:** `literature/INA-MOL-RIJEKA-REFINERY-FOULING-DATASET-AUDIT-2021-2025-2026-12-17.md`

## Primary source

Ujević Andrijić, Ž.; Rimac, N. (2025), “Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting,” *Sensors* 25(16), 4936. DOI: 10.3390/s25164936.  
https://www.mdpi.com/1424-8220/25/16/4936

## Evidence scope

- One industrial shell-and-tube exchanger in the INA/MOL Rijeka CDU preheat-train research context.
- 61,170 process records at 5-minute intervals, covering slightly more than seven months after an overhaul/cleaning.
- Six process variables: hot/cold inlet and outlet temperatures plus hot/cold mass flow.
- Four anonymized crude types A–D; laboratory properties include density, BSW, asphaltene, nitrogen, salt and water.
- First 5,000 records designated as initiation/clean phase; next 1,000 as blind test.
- Missing short segments were locally mean-imputed in the paper.
- Data availability: on request from corresponding authors.

The source PDF is preserved at `datasets/raw-public-binaries/Papers/Rijeka-fouling-2025/sensors-25-04936.pdf`. That PDF is a publication, not the raw operational dataset.

## Restrictions

No raw historian records, timestamps, tag dictionary, laboratory sample timestamps, cleaning work orders or row-level QA outputs are currently stored here. Do not generate surrogate rows or digitize figures and label them raw. The inferred clean/dirty U and fouling resistance are derived/model-dependent quantities.

Related INA/MOL Rijeka studies from 2022 and 2025 are cross-referenced in the canonical audit. Exact data reuse and exchanger identity across publications remain unresolved; do not count them as separate independent datasets without a crosswalk.


## Technical review notes (2026-12-17)

- The selected 61,170-row cycle is post-overhaul through the next shutdown; it is not the whole one-year history described in the article.
- The 5,000-point clean/initiation baseline is based on operator discussions. The next 1,000 points are used to observe early divergence, not as a conventional independent accuracy test set.
- (R_f) is inferred from dirty and model-predicted clean (U), not directly measured. Raw paired hot/cold data and Cp/property alignment are unavailable, so no independent row-level heat-balance reconciliation is possible.
- The article assumes (C_min = m_H c_{p,H}) in its effectiveness derivation; verify against both side heat-capacity rates if source data are acquired.
- Emissions/economic results are estimates based on assumed furnace efficiency and fuel-gas properties.

See the expanded technical limitations in `QA-REPORT.md` and the cross-publication lineage audit in `../../literature/INA-MOL-RIJEKA-REFINERY-FOULING-DATASET-AUDIT-2021-2025-2026-12-17.md`.

## Expanded model-method audit (2026-12-17)

- [Methodology review](METHODOLOGY-REVIEW-2026-12-17.md) documents the initiation-baseline assumption, validation design, feedstock confounding, derived-Rf dependency, heat-capacity assumption, missing pressure-drop channel, and acquisition requirements.
- [Published metric reconciliation](model-metric-reconciliation.csv) checks the LSTM/XGB error-frequency tables against the article narrative. It flags the Table 9 XGB-cold 98.48% vs 95.1% claim, the Table 10 XGB-hot 89.90% vs 83.6% claim, and the 114/166 unrepresented frequency-bin counts.
- Table 4 history-length range differs from the method text (2–25 vs 2–24); retained as an unresolved source discrepancy.
- The review is still source-level. It does not create row-level data or establish external refinery validation.
