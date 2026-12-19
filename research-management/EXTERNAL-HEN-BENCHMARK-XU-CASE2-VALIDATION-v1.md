# External HEN benchmark validation — Xu et al. (2022), Case Study 2

**Status:** Implemented; automated validation is queued/running in GitHub Actions run `50528173941`. Do not report a PASS until the test, report generation and artifact inspection complete.

## Source and target

Xu et al. (2022), *Processes*, 10(8), 1459, Section 5.2, Table 4, DOI: https://doi.org/10.3390/pr10081459. The article reports five hot streams, one cold stream, ΔTmin = 10 °C, QHmin = 10,958 kW and QCmin = 0 kW.

## Reproduction from displayed stream data

The independent shifted-interval method gives QHmin = 10,956.8 kW and QCmin = 0.0 kW. Differences from published rounded targets are 1.2 kW and 0.0 kW, within the declared ±2.0 kW tolerance. The difference is retained rather than correcting or tuning input values.

Input table and precision audit: `datasets/benchmarks/Xu-2022-CaseStudy2/`.
Runner: `scripts/external_hen_benchmark_case2_validation.py`.
Test: `tests/test_external_hen_benchmark_case2_validation.py`.

This is a literature benchmark, not an operating refinery historian, field validation, or temporal fouling dataset.
