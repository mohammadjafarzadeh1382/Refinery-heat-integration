# Zawiya CDU 2026 — PTA source transcription and reproduction QA

**Status:** source table transcribed and target independently reproduced from the published inputs; second-person review pending.

## Primary reference
Ali, A. M., Sultan, R. H., Omar, N. M. A., & Abduallah, A.-B. (2026). “Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery: A Comparison of Pinch Analysis and a Simplified Superstructure Approach.” *Alqalam Almoner Journal of Humanities and Applied Sciences*, Vol. 2, Issue 2, September 2026, printed pp. 154–177. DOI as displayed by the journal: https://doi.org/10.5281/bjwzfy38.

- Journal landing: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/view/181
- PDF: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/download/181/170/311
- Stream data: Table 1, printed pp. 157–158 (PDF page indices 3–4).
- PTA targets: Table 2 and Section 4.1, printed p. 163 (PDF page index 9).
- Licence on journal landing: CC BY-NC 4.0.

## Input transcription
Canonical input: `datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv`.
- Nine streams: six hot and three cold.
- PTA fields: stream ID, type, supply temperature, target temperature, CP.
- The source enthalpy-change magnitude is retained in the CSV but is not used by PTA as an input; the PTA derives duty from CP × |Ts−Tt|.
- Git blob SHA-1: `43756ac2f8000cfc8e6afa002b7a5a6ef28bee08`.
- SHA-256: `18b20104863cbec94cbbaf3e7cf94c5e009d9762fb49d500b4a885ce04660337`.

## Row-level duty check
All six hot rows reproduce their source ΔH values to displayed precision. Cold-side CP×ΔT residuals:
- C-1: +0.006 kW.
- C-2: +0.008 kW.
- C-3: 0.000 kW.
- Total cold CP×ΔT = 71,257.547 kW; source ΔH total = 71,257.533 kW; residual = +0.014 kW.
- Total hot duty = 58,683.205 kW on both bases.

The 0.014 kW cold-side residual is consistent with the rounding of displayed CP values and is explicitly discussed in the paper. It is not independent plant energy-balance evidence.

## PTA reproduction
Constant-CP sensible-heat PTA at the paper's reported `ΔTmin = 20 °C` gives:
- QHmin = 23,457.156 kW.
- QCmin = 10,882.814 kW.
- Maximum process heat recovery = 47,800.391 kW.
- Pinch temperatures = 126 °C hot / 106 °C cold.
- Internal pinch boundary = shifted 116 °C, corresponding to the above hot/cold pinch temperatures.

These values match the article's Table 2 targets to displayed precision. This is an algorithmic reproduction of a published stream table, not validation of the original plant measurements. The TAC optimum at 20 °C is accepted as source-reported only; the article does not itemize the economic assumptions sufficiently for independent TAC reconstruction.

## Publication-version lineage
The 2026 paper identifies the same CDU case previously reported by Rahouma et al. (2022):
- Rahouma et al. (2022): QHmin = 23,831.5 kW; QCmin = 10,882.8 kW at ΔTmin=20 °C.
- Rashed et al. (2024): QHmin = 23,457.156 kW; QCmin = 10,882.814 kW.
- Ali et al. (2026): same targets as the 2024 version and a complete nine-stream table.

The 2026 paper quantifies the 2022 hot-utility difference as approximately 374.3–374.4 kW and says the net heat deficits differ because the stream data differ, not because of ΔTmin or the targeting algorithm. The older and newer stream versions must not be merged. The 2022 C-1/C-2 source-duty inconsistencies remain preserved in the separate 2022 archive. The 2024 and 2026 publications share the same stream table/targets and must not be counted as independent refinery cases.

## Claim and licence limits
- No raw historian export, timestamps, tag dictionary, pressure, composition, flow series, fouling-resistance history or cleaning-event labels.
- No independent sensor-level validation.
- No economic or operational ranking of the network designs is supported without common area, capital, operating-cost and operability data.
- CC BY-NC 4.0 applies; attribution and non-commercial restriction must be preserved.
- Independent second-person transcription review and a row-by-row 2022/2024/2026 crosswalk remain required.
