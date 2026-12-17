# Zawiya CDU 2022 vs 2026 — PTA scenario eligibility and sensitivity disposition

**Audit date:** 2026-12-18  
**Branch:** `feature/pta-engine-v0.1`  
**Status:** source-version arithmetic reconciliation complete; alternate 2022 PTA run intentionally not performed.

## 1. Decision

Keep the 2026 nine-stream publication as the sole canonical Zawiya CDU PTA input. Treat the 2022 publication as a conflicting historical source version, not as a valid alternate PTA input. The 2024 and 2026 publications reproduce the same nine-stream values at displayed precision and are one data lineage for the same refinery unit.

Do not modify the 2026 base case. Do not construct a 2022 input by selectively changing C-1/C-2 duties while retaining the same CP and endpoint temperatures. That would create a thermodynamically inconsistent hybrid dataset.

## 2. Source-version evidence

| Item | 2022 Rahouma et al. | 2024 Rashed et al. | 2026 Ali et al. |
|---|---:|---:|---:|
| Hot streams | 6 | 6 | 6 |
| Cold streams | 3 | 3 | 3 |
| C-1 source duty magnitude (kW) | 17,296.8 | 19,308.09 | 19,308.09 |
| C-2 source duty magnitude (kW) | 53,915.2 | 51,529.60 | 51,529.60 |
| QHmin at ~20°C ΔTmin (kW) | 23,831.5 | 23,457.156 | 23,457.156 |
| QCmin at ~20°C ΔTmin (kW) | 10,882.8 | 10,882.814 | 10,882.814 |

The 2022, 2024 and 2026 publications identify the same Zawiya atmospheric crude-distillation unit and reuse the same nine stream IDs, CP values and endpoint temperatures. The 2024 and 2026 tables match at displayed precision. These are publication/data versions, not three independent plants or campaigns.

## 3. Row-level arithmetic conflict

Using the 2022 printed CP and endpoint temperatures:

- C-1: CP·|Ts−Tt| = 201.126 × 96 = **19,308.096 kW**, versus the 2022 table's **17,296.8 kW**; difference **+2,011.296 kW** (+11.628% relative to the recalculated value).
- C-2: CP·|Ts−Tt| = 238.563 × 216 = **51,529.608 kW**, versus the 2022 table's **53,915.2 kW**; difference **−2,385.592 kW** (−4.425% relative to the recalculated value).
- The remaining seven rows agree with CP·ΔT within small printed-rounding differences.

The two cold-side errors partly offset, but do not cancel. The 2022 table's cold-duty sum is 71,631.8 kW; its CP·ΔT sum is 71,257.547 kW. The 2022 hot-duty sum is 58,683.5 kW; its CP·ΔT sum is 58,683.205 kW.

Therefore, the 2022 source provides two mutually incompatible candidate bases: (a) the listed CP and endpoint temperatures, or (b) the printed C-1/C-2 enthalpy changes. The standard constant-CP PTA requires a self-consistent set of stream CP and temperature endpoints. The published 2022 utility target cannot be independently reproduced from the published CP/T table.

## 4. Reported target sensitivity (descriptive, not a second PTA run)

Comparing the reported utility targets only:

- QHmin: 23,831.5 → 23,457.156 kW, a decrease of **374.344 kW** (approximately **1.57%** of the 2022 reported target).
- QCmin: 10,882.8 → 10,882.814 kW, an increase of **0.014 kW**, effectively unchanged at the precision of the 2022 report.
- Reported net utility difference (QHmin−QCmin): 12,948.7 → 12,574.342 kW, a decrease of **374.358 kW**.

This is a source-reported version comparison. It is not a controlled one-variable sensitivity experiment: the 2022 C-1/C-2 enthalpy values are inconsistent with the CP/T values, and the original 2022 HINT input/workbook is unavailable. The observed target difference must not be attributed to an isolated stream-duty change or interpreted as a causal effect estimate.

For reference, the 2022 CP·ΔT-derived net process deficit is 12,574.342 kW, matching the 2024/2026 target net at displayed precision. This arithmetic coincidence strengthens the inconsistency diagnosis but does not establish which hidden input or calculation produced the 2022 reported QHmin.

## 5. PTA eligibility matrix

| Candidate | Eligible as canonical PTA input? | Permitted use | Reason |
|---|---|---|---|
| 2026 published nine-stream table | **Yes** | Base-case PTA reproduction at ΔTmin=20°C | Internally consistent to displayed precision; independently rerun in repository |
| 2024 published table | Not an independent case | Lineage corroboration of 2026 | Matches 2026 at displayed precision |
| 2022 CP/T values plus 2022 printed C-1/C-2 duties | **No** | Source discrepancy audit only | Inconsistent inputs; cannot be combined as a valid constant-CP stream set |
| 2022 CP/T values with recalculated duties | Not as a reproduction of 2022 reported result | Clearly labelled arithmetic reconstruction only, if later needed | Recalculation changes the source duties and cannot reproduce the reported 2022 target |
| 2022 reported utility targets | **No** | Historical reported-result comparison | Original HINT input and calculation details unavailable |

## 6. Required evidence to reopen the 2022 case

Request one or more of:

1. Original HINT project/input export used for the 2022 targeting.
2. Author-confirmed corrected C-1 and C-2 duties, with revision date and source basis.
3. Clarification whether the 2022 CP values, endpoint temperatures or enthalpy changes were transcribed from different operating/design bases.
4. The exact ΔTmin and utility-targeting settings used for the reported 2022 result.

Until received, preserve all original published values and do not overwrite or average them.

## 7. Claims boundary

This comparison supports a documented publication-version discrepancy and an arithmetic consistency audit. It does not provide raw historian evidence, independent sensor validation, a second refinery cohort, temporal fouling evidence, cleaning-event validation, or a controlled causal sensitivity result. The 2026 PTA result remains a reproduction from published process-stream data, not independent plant measurement validation.

## 8. Provenance files reviewed

- `datasets/Zawiya-refinery-CDU-2022-Rahouma/streams/published-stream-table.csv`
- `datasets/Zawiya-refinery-CDU-2022-Rahouma/validation/stream-duty-reconciliation.csv`
- `datasets/Zawiya-refinery-CDU-2022-Rahouma/validation/cross-source-stream-version-reconciliation.csv`
- `datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv`
- `datasets/Zawiya-refinery-CDU-2026/validation/stream-energy-balance-check.csv`
- `research-management/ZAWIYA-CDU-2022-2026-SOURCE-VERSION-CROSSWALK-2026-12-18.md`
- `research-management/ZAWIYA-CDU-2026-PTA-SOURCE-AND-VERSION-AUDIT-2026-12-18.md`

Primary references and page-level locations are documented in the source-version crosswalk and dataset READMEs.
