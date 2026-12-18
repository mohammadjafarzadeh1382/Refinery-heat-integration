# EXP-13 — Zawiya CDU one-at-a-time printed-resolution sensitivity

**Date:** 2026-12-18  
**Status:** COMPLETED after hosted execution and artifact verification (2026-12-18); source-cell precision metadata correction is being re-run through CI.  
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
5. Integer-displayed temperatures use ±0.5 °C. CP perturbations use half of the last displayed decimal unit separately for each source cell: for example, H-3 CP = 95.13 uses ±0.005 kW/K, whereas H-1 CP = 68.711 uses ±0.0005 kW/K. The detailed CSV records the exact half-unit for every field.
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

## Execution record

- CI push run: [50192118339](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50192118339) — successful, including unit tests, reference-case reproduction, EXP-12, EXP-13, schema validation, generated-output commit and artifact upload.
- Code/protocol commit: `f9ecbb543c35aceec934afdd9cf5d8472b6fec6b`.
- Generated-output commit: `72faff0a501762fa72101d169f857cc137e51ef4`.
- Output JSON Git blob SHA-1: `9a6380567f8a27a09d50ac5f8f3923964ad3dfc5`.
- Output CSV Git blob SHA-1: `fd97f5978b9f152b38b4bca60450f0211759ddd7`.
- Source CSV SHA-256: `18b20104863cbec94cbbaf3e7cf94c5e009d9762fb49d500b4a885ce04660337`; source Git blob SHA-1: `43756ac2f8000cfc8e6afa002b7a5a6ef28bee08`.
- 27 parameters and 54 perturbation endpoints were computed; no exclusions were necessary.
- Maximum absolute energy-identity residual across the 54 endpoints: (1.46\times10^{-11}) kW.
- Baseline: QHmin 23,457.156 kW; QCmin 10,882.814 kW; heat recovery 47,800.391 kW; total hot duty 58,683.205 kW; total cold duty 71,257.547 kW.

### Dominant one-at-a-time effects

| Output | Most influential field | Maximum absolute change (kW) |
|---|---|---:|
| QHmin | C-2 supply temperature (tie with C-2 target temperature) | 119.282 |
| QCmin | H-6 target temperature | 114.798 |
| Heat recovery | C-1 supply temperature | 100.563 |
| Total hot duty | H-6 supply or target temperature | 114.798 |
| Total cold duty | C-2 supply or target temperature | 119.282 |

For comparison, the largest CP-only effects were 0.345 kW (QHmin), 0.460 kW (QCmin), 0.345 kW (heat recovery), 0.695 kW (total hot duty), and 0.108 kW (total cold duty). These contrasts are conditional on the source's different printed resolutions (±0.5 °C versus ±0.0005 kW/K); they are not normalized physical sensitivities.

The OAT results show that the integer-displayed endpoint temperatures dominate this specific rounding-resolution analysis. They do not establish that the corresponding process variables are intrinsically more uncertain in operation. EXP-13 is complementary to EXP-12: it isolates individual fields and does not quantify interactions among simultaneous perturbations.
