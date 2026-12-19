# External HEN benchmark validation — Tjoe–Linnhoff modified Case 1

**Status:** PASS — GitHub Actions run `50527925587` completed successfully on 2026-12-19; all tests, both report generators and artifact upload succeeded. The JSON artifact was downloaded and inspected.

## Benchmark provenance

Xu et al. (2022), *Processes*, 10(8), 1459, Case Study 1, Table 2. DOI: https://doi.org/10.3390/pr10081459. The article identifies the case as originating with Tjoe and Linnhoff and subsequently modified by Li and Chang. It reports ΔTmin = 19 °C, QHmin = 12,410 kW and QCmin = 10,323 kW. The five-stream input and source notes are archived under `datasets/benchmarks/Tjoe-Linnhoff-modified-Case1-2022/`.

## Reproduction

The independently implemented shifted-interval method, using the displayed CP and temperatures from Table 2, gives:

- QHmin = 12,410.1 kW (difference from rounded published target: 0.1 kW).
- QCmin = 10,323.3 kW (difference from rounded published target: 0.3 kW).

Both are within the predeclared ±1.0 kW tolerance, appropriate because source duties are rounded to integer kW while CP and temperatures are displayed at limited precision. The data are not silently adjusted to force exact agreement.

The benchmark-specific automated test passed as part of the 4-test run. The standalone runner import was corrected, then end-to-end CI run `50527925587` completed successfully. Artifact ID: `17325667435`; artifact SHA-256: `1436d465704f40ab0b02fa77532395a77505ab3e0c92e72f0cfa25d96acf3713`. The downloaded report confirms `status=PASS`, source input SHA-256 `0423a32cf0011ee072382b071051ba2ce3272de0d343c9f109857c889e44bdbb`, and the numerical values above.

## Scope

This is an external literature benchmark reproduction, not a refinery field dataset, not raw historian data, and not a sensor-level or temporal fouling validation. It is one academic benchmark case, not an independent industrial site.
