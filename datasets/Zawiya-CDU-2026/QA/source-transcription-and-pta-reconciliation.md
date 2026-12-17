# Zawiya CDU 2026 — source transcription and PTA reconciliation

**Status:** transcription and numeric reproduction completed; independent source review pending.

## Source locations
Ali et al. (2026), *Alqalam Almoner Journal of Humanities and Applied Sciences*, Vol. 2, Issue 2, September 2026.
- Table 1: printed pp. 157–158 (PDF page indices 3–4), nine process streams.
- Table 2 and Section 4.1: printed p. 163 (PDF page index 9), utility targets and pinch.
- PDF: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/download/181/170/311
- DOI as printed by journal: https://doi.org/10.5281/bjwzfy38
- Journal landing: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/view/181

## Transcription checks
The archived CSV contains six hot streams and three cold streams. Each row preserves source CP and source enthalpy-change magnitude. CP×|Ts−Tt| reproduces all six hot-stream ΔH values to printed precision. For cold streams:
- C1: CP×ΔT = 19,308.096 kW vs source ΔH = 19,308.090 kW; residual +0.006 kW.
- C2: CP×ΔT = 51,529.608 kW vs source ΔH = 51,529.600 kW; residual +0.008 kW.
- C3: exact to displayed precision, 419.843 kW.
- Total CP×ΔT cold duty = 71,257.547 kW; source ΔH sum = 71,257.533 kW; residual +0.014 kW.
- Total hot duty = 58,683.205 kW on both bases.

These small residuals are consistent with displayed CP rounding as stated in the source. They are not independent measured-duty checks.

## PTA reproduction at source ΔTmin
Using constant-CP sensible-heat PTA and ΔTmin=20 °C:
- QHmin = 23,457.156 kW.
- QCmin = 10,882.814 kW.
- Maximum process heat recovery = 47,800.391 kW.
- Pinch temperatures: 126 °C hot / 106 °C cold, consistent with the paper.
- PTA QHmin−QCmin = 12,574.342 kW.
- CP×ΔT net cold-minus-hot process duty = 12,574.342 kW.
- Source ΔH net cold-minus-hot = 12,574.328 kW; difference from target identity = 0.014 kW due to the two rounded cold CP values.

The reported targets reproduce to displayed precision. This validates the PTA implementation against this published case calculation, not the underlying refinery measurements.

## Earlier publication lineage and unresolved version conflict
- Rahouma et al. (2022) report QHmin=23,831.5 kW and QCmin=10,882.8 kW at ΔTmin=20 °C.
- Rashed et al. (2024) report QHmin=23,457.156 kW and QCmin=10,882.814 kW.
- Ali et al. (2026) report the same 2024 target values and explicitly state that the hot-utility target is 374.3 kW below the 2022 value while cold utility is essentially identical. The 2026 article says this indicates different stream data/net heat balance; it does not resolve the row-level crosswalk to the 2022 table.
- Therefore, 2026 is selected as the primary PTA transcription because it publishes a complete nine-stream Table 1 and independently reproducible target. 2022 is retained as a conflicting source-version record, not silently reconciled or combined.
- The 2024 and 2026 publications share the same target values and likely belong to the same publication lineage; do not count them as independent validation cases.

## Claim limits and open items
- No raw historian tags, timestamps, sampling cadence, flow/pressure/composition, fouling resistance history or cleaning-event labels.
- No independent sensor-level energy balance.
- The 20 °C TAC optimum cannot be independently reconstructed because cost-model assumptions are not itemized in the article.
- The 2026 paper reports 29 shells target, 14 equipment units for pinch design and 18 units/34 shells for the superstructure network. These are distinct metrics and must not be conflated.
- CC BY-NC 4.0 is shown by the journal page; attribution and non-commercial restriction apply.
- Independent second-person transcription review and source-version stream crosswalk remain pending.
