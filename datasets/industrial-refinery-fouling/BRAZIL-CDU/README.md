# Brazilian refinery CDU — 25-exchanger fouling dataset (Soares et al., 2025)

**Dataset ID:** BRAZIL-CDU-FOULING-2025  
**Status:** source-evidence review complete; raw CSV not acquired.  
**Canonical audits:** `literature/BRAZIL-2025-25-EXCHANGER-INDUSTRIAL-DATASET-AUDIT-2026-12-17.md`; cross-case closeout and arithmetic: `literature/BRAZIL-PETROBRAS-COMPREHENSIVE-AUDIT-AND-CALCULATION-RECONCILIATION-2026-12-17.md`

## Primary source

Soares, A., Moret, M. A., Pinheiro, O., & Pessoa, F. L. P. (2025). “Computational Model to Optimize the Prediction of Fouling in the Deposition Process During Oil Pre-Processing in Heat Exchanger Networks Based on Machine Learning.” *Journal of Bioengineering, Technologies and Health*, 8(4), 363–369. DOI: [10.34178/jbth.v8i4.523](https://doi.org/10.34178/jbth.v8i4.523).

- Publisher page: https://www.jbth.com.br/index.php/JBTH/article/view/523
- Publisher PDF: https://www.jbth.com.br/index.php/JBTH/article/download/523/454

## Source-reported scope

- One anonymized refinery in southeastern Brazil.
- 25 shell-and-tube exchangers arranged in seven branches (A–G).
- Operating-history dates: 2014-09-01 to 2021-07-25.
- 57,225 records in a CSV, as reported by the authors.
- Variables include hot/cold inlet and outlet temperatures, hot/cold flow rates, operational overall heat-transfer coefficients and a fouling/deposition target Rf.
- The raw data are confidential and are not publicly downloadable in the article.

The 57,225 figure is not independently verified against the raw CSV. Sampling cadence, timestamp/time zone, per-exchanger record counts, exact field names and units, exchanger tags and cleaning-event log are not published.

## Critical model limitations

- The reported R² values are modest: DNN 0.3049, LSTM 0.29458 and Hybrid 0.29720. Do not describe these as strong predictive validation.
- The article describes MinMax and Standard scaling before the 80/20 split. If scalers were fit on all rows, this leaks test-distribution information.
- Chronological train/test splitting is not demonstrated.
- LSTM/hybrid model summaries show a sequence dimension of one; genuine multi-step temporal learning is not established.
- The target Rf equation and units are not disclosed. Operational U variables are predictors, so target leakage/circularity must be checked.
- Rows with Rf≤0 and other inconsistent values were removed, but counts and row IDs are not supplied.
- A sharp Rf decline near observation index 2,000 is attributed speculatively to cleaning/maintenance or operating change; no event log confirms it.

## Published metric arithmetic re-check

The published RMSE values reproduce sqrt(MSE) to rounding for DNN, LSTM and Hybrid. DNN has the best reported MSE/RMSE/R², while Hybrid has the lowest MAE; therefore the paper's model-ranking prose must be interpreted metric-by-metric. The 2,520-day inclusive date span gives 22.708 records per calendar day in aggregate, but this is not a sampling cadence or row-grain inference.

## Evidence and validation

- `source-evidence.csv`: 45 source-attributed claims and limitations.
- `validate_source_evidence.py`: structural checks of the evidence ledger only.
- `QA-REPORT.md`: source re-check and model-readiness disposition.
- Full audit: the canonical literature report above.

Run:
```bash
python datasets/industrial-refinery-fouling/BRAZIL-CDU/validate_source_evidence.py
```

The calculation ledger is `literature/BRAZIL-PETROBRAS-CALCULATION-RECONCILIATION-2026-12-17.csv`. This dataset is accepted as an industrial multi-exchanger evidence family and data-access lead. It is **not** raw historian data, a validated time-series benchmark, or an independently reproduced ML result.

## Separate Brazilian CDU publication

Apio et al. (2023), DOI 10.1080/00986445.2023.2202316, is documented separately under `APIO-2023/`. It uses constrained extended Kalman filtering on an actual CDU preheat train and addresses unavailable measurements. The two publications are not merged: common country/sector context does not establish common refinery, tags or historian rows.
