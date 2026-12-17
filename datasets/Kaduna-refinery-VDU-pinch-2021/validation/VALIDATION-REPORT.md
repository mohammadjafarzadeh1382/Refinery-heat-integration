# Kaduna VDU stream-table validation

- Status: **PASS**
- Generated (UTC): 2026-12-17T02:36:39+00:00
- Source: Bello and Zangeri (2021), Table 1, IOSR Journal of Engineering 11(8), pp. 20–26.
- Scope: arithmetic / transcription / unit-conversion validation only; not independent measurement validation.

## Stream-level checks

| Stream | Role | ΔT (K) | CP (million kJ/h/K) | Source ΔH (million kJ/h) | CP×ΔT | Relative residual (%) |
|---|---|---:|---:|---:|---:|---:|
| Cold 1 | cold | 1.400 | 32.84 | 45.97 | 45.976000 | 0.013052 |
| Cold 2 | cold | 142.000 | 0.323 | 45.97 | 45.866000 | 0.226235 |
| Cold 3 | cold | 17.000 | 0.261 | 4.44 | 4.437000 | 0.067568 |
| Cold 4 | cold | 16.000 | 0.278 | 4.44 | 4.448000 | 0.180180 |
| Hot 1 | hot | 134.000 | 0.258 | 34.62 | 34.572000 | 0.138648 |
| Hot 2 | hot | 99.000 | 0.35 | 34.62 | 34.650000 | 0.086655 |
| Hot 3 | hot | 48.000 | 0.087 | 4.19 | 4.176000 | 0.334129 |
| Hot 4 | hot | 45.000 | 0.093 | 4.19 | 4.185000 | 0.119332 |

## Aggregate cross-check

| Side | Sum of source stream ΔH (10⁶ kJ/h) | TDE Table 3 (10⁶ kJ/h) |
|---|---:|---:|
| Hot | 77.62 | 77.62 |
| Cold | 100.82 | 100.82 |

These totals are source TDE-side stream sums. They are **not** the minimum PDM utility targets. At ΔTmin=25°C, the paper reports PDM hot/cold utility targets of 49.62/26.44 × 10⁶ kJ/h.

## Source and scientific boundaries

- The source specifies four hot and four cold streams from the VDU PFD; its equation defines ΔH = CP×(Tt−Ts).
- The maximum row-wise CP×|ΔT| residual is **0.334129%**. This indicates internal arithmetic consistency only.
- Every duty remains tagged as formula-derived / non-independent. It must not be used as an independently measured heat-duty target.
- No raw historian tags/timestamps, uncertainty bounds, compositions, exchanger geometry/connectivity, fouling resistance or cleaning history are supplied by this extract.
- No explicit open redistribution licence was identified; citation and rights review remain required.

## Source-reported PDM targets and literature discrepancy register

| Quantity | Source value | Evidence location | Status |
|---|---:|---|---|
| Initial ΔTmin | 10°C | Table 1 shifted temperatures / methods | Source reported |
| Optimum ΔTmin | 25°C | Abstract / trade-off section / results | Source reported |
| Initial PDM hot utility | 41.26 × 10⁶ kJ/h | Fig. 3 / Fig. 5 | Source reported |
| Initial PDM cold utility | 18.08 × 10⁶ kJ/h | Fig. 3 / Fig. 5 | Source reported |
| Optimum PDM hot utility | 49.62 × 10⁶ kJ/h | Fig. 4 / Fig. 6 / Table 3 | Source reported |
| Optimum PDM cold utility | 26.44 × 10⁶ kJ/h | Fig. 4 / Fig. 6 / Table 3 | Source reported |
| TAC at 10°C | 1.690 × 10⁶ USD/y | Fig. 5 / results | Source reported |
| TAC at 25°C | 1.662 × 10⁶ USD/y | Trade-off prose, printed p. 22 | Conflicts with abstract and Fig. 6 |
| TAC at 25°C | 1.663 × 10⁶ USD/y | Abstract / results / Fig. 6 | Source reported; preserve alongside 1.662 |

Additional source metadata issue: the PDF front matter states “Received 10 August 2021; Accepted 05 August 2021”, where the acceptance date precedes the received date.

## Reproducibility

Run: `python datasets/Kaduna-refinery-VDU-pinch-2021/validate_kaduna_vdu.py`
Generated machine-readable output: `validation/validation-summary.json`.
