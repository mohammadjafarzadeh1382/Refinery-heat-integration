# QA report — Brazil 25-exchanger refinery fouling evidence (2025)

**Review date:** 2026-12-17  
**Scope:** source-level and methodology audit; the confidential raw CSV was not acquired.

## Source and structure checks

- Publisher DOI and full article identified: 10.34178/jbth.v8i4.523.
- Source reports one anonymized refinery in southeastern Brazil, 25 shell-and-tube exchangers and seven branches A–G.
- Source reports 57,225 records from 2014-09-01 through 2021-07-25; these counts and dates are transcribed, not independently verified against the raw CSV.
- Forty-five evidence rows are stored in source-evidence.csv.
- Validator checks evidence count/IDs, selected case counts, date range, reported model metrics, data-access status and explicit methodology qualifications.

## Scientific and modelling review

1. No raw CSV, exact sampling cadence, timestamp/time zone, row count by exchanger, tag dictionary, field-level units or cleaning log is publicly available.
2. The exact Rf definition, units, measurement/calculation lineage and clean-reference method are not reported. Operational U variables are also predictors, so target leakage/circularity is a potential risk until the target equation and U fields are clarified.
3. The paper describes MinMaxScaler and StandardScaler before the 80/20 split. If fit on the complete dataset, the test distribution leaks into preprocessing. The scaler fit scope is not documented.
4. Chronological split boundaries are not reported. Future-time performance is therefore unverified.
5. The visible LSTM/hybrid input sequence dimension is one. The article does not document a multi-step window, so recurrent temporal learning is not established.
6. R² values are 0.3049 (DNN), 0.29458 (LSTM) and 0.29720 (Hybrid): modest fit, not strong model validation.
7. The paper says rows with Rf≤0 and inconsistent values were removed, but gives no counts, row IDs or reproducible physical rule. Preserve raw rows and add quality flags if data are obtained.
8. The sharp drop around observation index 2,000 is not matched to a timestamp or maintenance record. It must not be labelled a cleaning event.
9. The source narrative is inconsistent about whether DNN or Hybrid is best overall; the metric table shows DNN has the best MSE/RMSE/R² and Hybrid the best MAE.

## Published metric arithmetic re-check

Recomputed sqrt(MSE) from the three published MSE values:
- DNN: 0.135462 versus published RMSE 0.13549.
- LSTM: 0.136492 versus published RMSE 0.13649.
- Hybrid: 0.136235 versus published RMSE 0.13624.

All differences are consistent with rounded MSE values. DNN has the lowest MSE/RMSE and highest R²; Hybrid has the lowest MAE. This is a metric-specific ordering, not a universal model winner. The article's narrative inconsistency should be corrected by specifying which metric is meant. The full arithmetic and cross-case disposition are in `literature/BRAZIL-PETROBRAS-COMPREHENSIVE-AUDIT-AND-CALCULATION-RECONCILIATION-2026-12-17.md` and `literature/BRAZIL-PETROBRAS-CALCULATION-RECONCILIATION-2026-12-17.csv`.

## Acceptance

**PASS — source-evidence ledger structure and transcription consistency.**  
**ACCEPTED AS — source-attributed multi-exchanger refinery evidence and data-access lead.**  
**NOT ACCEPTED AS — raw Historian, reproducible temporal benchmark, independent external validation, or verified model-performance claim.**

## Open items

- Obtain the confidential CSV with written research-use permission.
- Verify timestamps, cadence, branch/exchanger mapping and row counts.
- Obtain the complete data dictionary, Rf equation and U provenance.
- Confirm scaler fit scope, split rule, sequence construction and training code.
- Re-run preprocessing with time-ordered splits, train-only scalers and leakage ablation.
- Match Rf discontinuities to maintenance and operating events.
- Reproduce per-exchanger/branch results with confidence intervals.

The validator's PASS does not certify the underlying process measurements or the reported model performance.
