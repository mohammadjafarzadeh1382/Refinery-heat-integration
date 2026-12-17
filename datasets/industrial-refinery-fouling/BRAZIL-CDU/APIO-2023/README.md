# Brazilian CDU fouling monitoring — Apio et al. (2023)

**Dataset ID:** BRAZIL-APIO-CDU-EKF-2023  
**Status:** source-level industrial case evidence only; raw data not acquired.

## Primary source

Apio, A., Martinelli, G. B., Trierweiler, L. F., Farenzena, M., & Trierweiler, J. O. (2023). “Fouling monitoring of a heat exchanger network of an actual crude oil distillation unit by constrained extended Kalman filter with smoothing.” *Chemical Engineering Communications*, 210(12), 2229–2248. DOI: [10.1080/00986445.2023.2202316](https://doi.org/10.1080/00986445.2023.2202316).

- Publisher page: https://www.tandfonline.com/doi/full/10.1080/00986445.2023.2202316
- Published online: 22 April 2023.

## What the public source establishes

- A real refinery crude-oil distillation unit preheating-train case.
- A constrained extended Kalman filter with smoothing is used to estimate unavailable process measurements and fouling resistance.
- The motivation is missing process measurements (including temperatures and flow rates) and incomplete knowledge of oil physical/chemical properties.
- Funding acknowledgement includes the Brazilian National Petroleum, Natural Gas and Biofuels Agency (ANP) and Petrobras.

## What is not established publicly

The accessible publisher metadata and abstract do not disclose the refinery identity, exchanger count, stream/exchanger tags, raw observation count, time span, sampling cadence, data dictionary, cleaning log, raw historian files, or a public dataset repository. Do not infer these from the separate Soares et al. (2025) southeastern-Brazil 25-exchanger study.

## Reproduction and data-handling rules

- Keep original measured values, missing-value masks, Kalman estimates and smoothed values in separate fields.
- Never relabel estimated values as raw plant Historian observations.
- Request the process model, constraints, state/measurement equations, covariance matrices, initialization, smoothing window and data-quality rules before attempting reproduction.
- The case is industrial method evidence, not an openly reproducible raw-data benchmark.

## Files

- `source-evidence.csv`: ten source-attributed facts and explicit non-disclosure limits.
- `validate_source_evidence.py`: structural evidence-ledger validator.
- `QA-REPORT.md`: scope and acceptance report.

Run:
```bash
python datasets/industrial-refinery-fouling/BRAZIL-CDU/APIO-2023/validate_source_evidence.py
```

**Lineage:** separate from the Soares et al. (2025) 25-exchanger / 57,225-record Brazil study. No shared refinery or data overlap is established.
