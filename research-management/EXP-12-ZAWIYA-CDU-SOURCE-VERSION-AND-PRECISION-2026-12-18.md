# EXP-12 — Zawiya CDU source-version and displayed-precision experiment

**Status:** Implemented; awaiting hosted execution.  
**Date:** 2026-12-18  
**Case lineage:** Zawiya atmospheric crude-distillation unit, 2022/2024/2026 publications.  
**Canonical input:** 2026 nine-stream published table.  
**Historical comparator:** 2022 nine-stream published table.  
**Method:** constant-CP sensible-heat PTA at ΔTmin = 20 °C.

## Research questions

1. Are the 2022 and 2026 published CP/temperature stream bases identical at displayed precision?
2. Does PTA on the 2022 CP/T-only table yield a different result from the canonical 2026 input?
3. How sensitive are the 2026 PTA targets to the decimal precision displayed in the source table?

## Eligibility and interpretation rules

The 2022 publication's C-1 and C-2 enthalpy changes conflict with its own CP × |ΔT| values. Therefore:
- Do not feed the inconsistent 2022 enthalpy column into PTA.
- Do not overwrite or correct source values.
- Label PTA on 2022 CP/T values as an **arithmetic reconstruction**, not reproduction of the 2022 reported PTA.
- Use the 2026 table as the canonical input.
- Treat the 2022/2024/2026 publications as one source lineage, not independent plants.

## Part A — source-version comparison

The script checks exact equality of stream ID, role, supply temperature, target temperature and CP between the 2022 and 2026 tables, then executes PTA on each CP/T table.

If equality passes, identical deterministic PTA targets are expected. This shows that the 2022 reported QHmin discrepancy cannot be explained by the CP/T values printed in its stream table. It does not identify the hidden input or calculation that produced the 2022 reported target.

## Part B — displayed-precision propagation

The canonical 2026 table is perturbed 10,000 times using fixed seed 20261218. Each CP and temperature is independently sampled from a uniform interval extending half of its last displayed decimal unit above and below the printed value. Integer temperatures therefore receive ±0.5 °C bounds; CP values displayed to three decimals receive ±0.0005 kW/K and those displayed to two decimals receive ±0.005 kW/K.

For QHmin, QCmin, heat recovery and total process duties, report baseline, minimum, 2.5th percentile, median, mean, 97.5th percentile, maximum and sample standard deviation.

### Critical interpretation boundary

This is a **display-rounding propagation experiment only**. Independent uniform rounding errors are a transparent computational convention, not a measured error distribution. The resulting percentiles are not confidence intervals, instrument accuracy, process variability or measurement uncertainty. Correlations between printed quantities and hidden source precision are not represented. The experiment cannot establish true physical uncertainty.

## Reproducibility

Run:

```bash
python scripts/run_source_version_sensitivity.py
```

The script writes:
- `results/source-sensitivity/ZAWIYA-CDU-SOURCE-VERSION-PTA-2026-12-18.csv`
- `results/source-sensitivity/ZAWIYA-CDU-DISPLAY-PRECISION-SENSITIVITY-2026-12-18.csv`
- `results/source-sensitivity/EXP-12-ZAWIYA-CDU-DISPLAY-PRECISION-2026-12-18.json`

It records input SHA-256 values, sample count, seed and interpretation warning. It fails closed if the two CP/T source bases are not identical.

## Acceptance criteria

- The source CP/T comparison passes exactly or the script stops.
- Both PTA executions complete without imputation.
- PTA energy identity residuals remain within engine tolerance.
- Exactly 10,000 seeded perturbations complete.
- Outputs contain the fixed seed, sample count, source hashes and interpretation warning.
- No Monte Carlo interval is described as empirical uncertainty or confidence interval.

## Known limitations

- One steady-state case; no raw Historian or time series.
- The 2022 published target remains unreproduced.
- Uniform independent perturbations are not a physical uncertainty model.
- The experiment tests numerical sensitivity to printed precision, not design economics or operational decision consequences.
- No economic materiality threshold is imposed without independent cost and decision evidence.
