# Independent PTA cross-implementation validation — protocol v1

**Status:** PASS — dedicated GitHub Actions run `50527364220` completed successfully on 2026-12-19; its JSON/CSV artifact was downloaded and inspected. Commit tested: `516bc3476d6b07587051a209df3e19dc76de32e6`.

## Objective

Check whether the production constant-CP Problem Table Algorithm (PTA) produces the same minimum hot utility, minimum cold utility, and maximum process heat recovery as a separately written shifted-interval integration implementation.

## Cases and execution plan

| Published case lineage | Input file | ΔTmin (°C) | Runs |
|---|---|---:|---:|
| Shiraz distillation (2016) | `datasets/Shiraz-refinery-distillation-2016/processed/published-stream-table.csv` | 22.3 | 1 |
| Zawia reformer (2026) | `datasets/Zawia-refinery-2026/processed/streams.csv` | 10, 15, 20, 25, 30 | 5 |
| Zawiya CDU (2026) | `datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv` | 20 | 1 |
| **Total** | **3 source tables** | | **7 executions** |

The five Zawia ΔTmin settings are sensitivity executions on one case, not five independent datasets or sites. Zawiya CDU publication versions belong to one site lineage and must not be counted as independent refinery replications.

## Independent calculation

The new `scripts/independent_pta_validation.py` constructs shifted temperature endpoints directly, partitions the temperature domain, evaluates hot and cold CP at each interval midpoint, integrates net interval enthalpy, and independently calculates:

- (Q_{H,min}) from the minimum unadjusted cascade;
- (Q_{C,min}) from the terminal adjusted cascade;
- process heat recovery from both hot-side and cold-side identities;
- total hot/cold duties and the overall energy identity residual.

It does not call the production engine to calculate these reference values. It calls the production engine separately only to obtain the values being compared. The comparison includes source-file SHA-256 fingerprints and absolute differences.

## Acceptance criteria

- Absolute differences in QHmin, QCmin, process heat recovery and total duties must be no greater than (10^{-7}) kW (or the independently calculated scale-aware tolerance, whichever is larger).
- Both independent heat-recovery identities must close within the scale-aware tolerance.
- The independently adjusted cascade must not be negative beyond tolerance.
- A deterministic seeded test adds 100 generated sensible-heat stream networks to test the independent implementation against the production engine. These are software test fixtures only; they are not refinery observations and are not used as scientific case-study evidence.

## Reproducibility

```bash
python -m pytest -q tests/test_independent_pta_validation.py
python scripts/independent_pta_validation.py
```

Outputs:

- `results/validation/INDEPENDENT-PTA-CROSSCHECK-v1.json`
- `results/validation/INDEPENDENT-PTA-CROSSCHECK-v1.csv`

Dedicated workflow: `.github/workflows/independent-pta-validation.yml`.

## Executed result — GitHub Actions run 50527364220

- Workflow: [Independent PTA validation](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50527364220); conclusion `success`.
- Python 3.12 environment; compile step succeeded; dedicated pytest suite: **3 passed** in 0.08 s.
- The test suite includes 100 deterministic seeded random sensible-heat networks (seed `20261219`) in addition to the three published-case tests.
- Report generator completed with `status=PASS`, `execution_count=7`; uploaded artifact ID `17324694186` was downloaded and inspected.
- Across all seven executions, each case status is `PASS`; maximum absolute difference across compared targets is **0.0 kW**. The report also records source-file SHA-256 fingerprints.
- Artifact ZIP SHA-256: `64374712999514c75feecf816144bafc47a4ba45a7e3913685087b2e3f8ee5ee`.
- This confirms reproducible software-level agreement for the stated inputs and tested environment; it does not widen the scientific claim boundary below.

## Additional external literature benchmark

A separate external benchmark, not used in the initial three-refinery cross-implementation set, has now been added: modified Tjoe–Linnhoff Case 1 from Xu et al. (2022), *Processes* 10(8), 1459, DOI `10.3390/pr10081459`. At ΔTmin = 19 °C, the independent calculation reproduced QHmin = 12,410.1 kW and QCmin = 10,323.3 kW against published rounded targets of 12,410 and 10,323 kW, respectively; both differences are within the predeclared ±1 kW tolerance. The benchmark test and report generation passed in workflow run `50527925587`; the detailed provenance and precision note is in `research-management/EXTERNAL-HEN-BENCHMARK-VALIDATION-v1.md`.

## Interpretation and limitations

A PASS establishes agreement between two implementations on the same transcribed stream inputs. It does **not** establish that the source tables are correct, that measurements are independently accurate, or that the results represent raw plant historian data. It is not field validation, sensor-level energy-balance validation, temporal fouling validation, or independent cross-refinery validation.

The Shiraz source table contains documented exchanger-side duty discrepancies; those source-level differences remain open and must not be hidden by an algorithmic PASS. Zawia and Zawiya source-lineage caveats remain applicable. The CDU staged-network experiments are separate from this targeting cross-check; an EXP-21 solver status of NOT_SOLVED must not be recast as infeasibility.

## Next validation layers

1. Independently transcribe and reconcile source-reported utility targets and stream duties against original article tables, preserving all discrepancies.
2. Add blind educational and published HEN benchmark cases not used in development, with exact source citations and checksums.
3. Obtain permissioned time-stamped refinery historian data with tag crosswalk, operating modes, laboratory properties and maintenance/cleaning events for temporal validation.
