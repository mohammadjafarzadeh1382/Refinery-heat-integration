# EXP-22 — NRCan composite delayed-coker benchmark regression

**Date:** 2026-12-19  
**Status:** IMPLEMENTED; hosted CI result pending at commit time  
**Benchmark:** Natural Resources Canada / CanmetENERGY, *Energy Recovery at a Delayed Coker Unit* (2012), Tables 1, 2, 4, 5 and 6.

## Purpose

Add a reproducible automated regression around the source-transcribed Canadian delayed-coker example without misrepresenting the composite case as one refinery or treating its exchanger-service rows as a canonical process-stream table.

## Implemented checks

1. Table 1 contains 18 unique equipment/service rows, including 17 exchanger services and fired heater F1.
2. Table 1 utility-side duties reconcile to 42.66 MW existing hot utility and 69.04 MW existing cold utility.
3. Table 4 target utility values reconcile to 39.51 MW hot and 65.89 MW cold.
4. Table 5 independently summed steam and air-cooling cross-pinch duties reconcile to 8.88 MW and 10.58 MW.
5. Table 6 selected-project duty, annual credit and investment reconcile to 9.57 MW, CAN$1,293,000/year and CAN$1,640,000.
6. Segmented 9 barg steam generation is decomposed into BFW sensible preheat (107–180°C; 314 kJ/kg) and latent heat (at 180°C; 2,015 kJ/kg). The mass flow is back-calculated from the published total 14.27 MW and total specific enthalpy increment; it is not source-reported.
7. The PTA engine is exercised on local exchanger E2 only. Effective CP values are derived from the published exchanger duty divided by each side's published terminal temperature span. The pair must reproduce 7.85 MW heat recovery with zero minimum hot/cold utility at ΔTmin=30°C. These are derived effective CPs, not measured properties and not a whole-network PTA run.
8. Source CSV SHA-256 digests are included in the script's JSON output.

## New repository artifacts

- datasets/NRCan-Delayed-Coker-2012/published-selected-projects.csv
- nrcan_benchmark.py
- tests/test_nrcan_delayed_coker_regression.py
- scripts/run_nrcan_benchmark_regression.py
- PTA CI workflow paths and execution step.

## Interpretation and boundaries

This is a deterministic table-arithmetic and local exchanger-pair regression, not a full reproduction of the report's complete Pinch targets from a canonical process-stream inventory. The report's utility segmentation is checked arithmetically, but the PTA engine does not yet support an isothermal latent-heat utility segment directly in the cascade. No measured mass flow, Cp, historian time series, field validation, or whole-network energy-balance closure is claimed. The case is a composite amalgamation of four DCUs, identical to none.

## Acceptance

- Unit tests pass.
- The runner reports status=PASS.
- The dedicated PTA CI run completes successfully.
- The master dataset register and this report are updated with the verified hosted CI result.

A local or hosted test failure must be diagnosed and fixed before marking EXP-22 CI-verified.

## Hosted CI launch record

The PTA workflow was triggered by commits b2c3a83 and 012e9d7 (runs 50481915638 and 50481953129). Both jobs were marked failed by GitHub with runner_id=0 and zero execution steps; no runner was allocated and no test command ran. This is an infrastructure/runner-start failure, not a test assertion result. EXP-22 is therefore implemented but NOT CI-VERIFIED. Retry after runner availability; do not mark PASS until the tests and regression runner actually execute.


## Superseding implementation note (EXP-23, 2026-12-19)

The limitation recorded above was accurate at EXP-22 implementation time. EXP-23 subsequently added `pta_segments.py` with exact isothermal enthalpy events and a dedicated 9 barg BFW sensible/latent unit test. EXP-22 itself remains unchanged in scope: its NRCan case is not a full-network PTA reconstruction, and its hosted CI has not executed because GitHub jobs failed before runner allocation.
