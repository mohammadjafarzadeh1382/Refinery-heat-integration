# EXP-13 — Zawiya CDU one-at-a-time printed-resolution sensitivity

**Date:** 2026-12-18  
**Status at protocol creation:** Registered; awaiting hosted execution and artifact verification.  
**Case:** Zawiya CDU 2026, nine published streams, six hot and three cold.  
**Canonical input:** `datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv`.  
**PTA setting:** constant-CP sensible-heat PTA, `ΔTmin = 20 °C`.

## Research question

Which individual stream-level printed CP and endpoint-temperature fields have the largest effect on the reproduced minimum hot utility, minimum cold utility, maximum process heat recovery, and total process duties when perturbed only within the resolution implied by the source table?

## Pre-specified design

1. Recompute the unperturbed baseline from the canonical nine-stream CSV.
2. For each of nine streams, vary CP, supply temperature, and target temperature independently.
3. For each field, run two endpoints: baseline minus and plus half of the last displayed decimal unit. All other fields remain unchanged.
4. This gives 27 one-factor parameters and 54 perturbed PTA executions, plus one baseline.
5. Integer-displayed temperatures use ±0.5 °C; CP values displayed to three decimal places use ±0.0005 kW/K.
6. Verify that all perturbed streams retain their original hot/cold temperature direction and positive CP. Any excluded parameter must be reported with a reason.
7. Record the signed low/high changes and maximum absolute change for each output metric. Rank fields separately for each metric; do not compare rankings across unlike output units or claim normalized importance.
8. Check the PTA energy-identity residual for every perturbed execution.

## Outputs

- `scripts/run_zawiya_oat_sensitivity.py`
- `results/oat-sensitivity/ZAWIYA-CDU-OAT-DETAIL-2026-12-18.csv`
- `results/oat-sensitivity/EXP-13-ZAWIYA-CDU-OAT-2026-12-18.json`

## Interpretation boundary

This is a deterministic one-at-a-time rounding-resolution sensitivity analysis. It is not a Monte Carlo experiment, confidence interval, empirical measurement uncertainty, sensor-accuracy analysis, process variability study, or raw-Historian validation. Unlike EXP-12, OAT changes one field at a time and does not estimate interactions among simultaneously perturbed fields. Its rankings are conditional on the published stream table, constant-CP PTA assumptions, and ΔTmin = 20 °C.

## Completion criteria

Mark completed only after: (i) exactly 27 parameter rows and 54 endpoint calculations are generated; (ii) source hash and source blob identity are recorded; (iii) energy identity closes within 1e-7 kW for every endpoint; (iv) JSON and CSV parse; and (v) GitHub Actions succeeds on the branch revision containing the experiment.
