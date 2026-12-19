# External HEN benchmark validation — Tjoe–Linnhoff modified Case 1

**Status:** Implemented; automated test passed in GitHub Actions run 50527818962 (4 passed), but the report-generation step in that run failed because the standalone runner did not add the repository root to `sys.path`. The import was corrected in commit `e7216a30164d4ed1b64e27d54b5cc3a41c8e80f1`; follow-up run 50527925587 is pending. Do not mark the complete workflow PASS until the report step and artifact upload succeed.

## Benchmark provenance

Xu et al. (2022), *Processes*, 10(8), 1459, Case Study 1, Table 2. DOI: https://doi.org/10.3390/pr10081459. The article identifies the case as originating with Tjoe and Linnhoff and subsequently modified by Li and Chang. It reports ΔTmin = 19 °C, QHmin = 12,410 kW and QCmin = 10,323 kW. The five-stream input and source notes are archived under `datasets/benchmarks/Tjoe-Linnhoff-modified-Case1-2022/`.

## Reproduction

The independently implemented shifted-interval method, using the displayed CP and temperatures from Table 2, gives:

- QHmin = 12,410.1 kW (difference from rounded published target: 0.1 kW).
- QCmin = 10,323.3 kW (difference from rounded published target: 0.3 kW).

Both are within the predeclared ±1.0 kW tolerance, appropriate because source duties are rounded to integer kW while CP and temperatures are displayed at limited precision. The data are not silently adjusted to force exact agreement.

The benchmark-specific automated test passed as part of the 4-test run. The report runner was subsequently corrected for direct script execution; its end-to-end CI confirmation is pending run 50527925587.

## Scope

This is an external literature benchmark reproduction, not a refinery field dataset, not raw historian data, and not a sensor-level or temporal fouling validation. It is one academic benchmark case, not an independent industrial site.
