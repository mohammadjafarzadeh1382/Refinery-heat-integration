# Experiment register

An experiment is not DONE merely because an output file exists. Input, code, settings, metric, version, output and limitations must be recorded. Completed status requires a successful reproducible run and verified artifacts.

## Experiment plan

| ID | Experiment | Objective | Data/reference | Required outputs | Status |
|---|---|---|---|---|---|
| EXP-01 | Reproduction Case 24 | Reproduce base benchmark | PINCHCO Case 24 | targets, pinch, curves, error, run log | NOT_STARTED |
| EXP-02 | Case 23 reproduction | Reproduce after source resolution | PINCHCO Case 23 | discrepancy log; C10 quarantined until resolved | BLOCKED |
| EXP-03 | OpenHENS benchmark suite | Evaluate algorithm | OpenHENS | per-case results and provenance | NOT_STARTED |
| EXP-04 | ΔTmin sensitivity | Evaluate minimum approach effect | Audited case | utilities, pinch, area/cost | PARTIAL: Zawia reformer grid executed; no area/cost model |
| EXP-05 | Fouling severity scenarios | Evaluate performance decline | Documented/scenario parameters | U, duty, utility impact | NOT_STARTED |
| EXP-06 | Fouling time-series validation | Evaluate temporal model | Rijeka/REF-X if acquired | temporal holdout metrics | BLOCKED: raw data unavailable |
| EXP-07 | Cleaning strategy comparison | Compare policies | Model and documented costs | TAC, cleaning count, downtime | NOT_STARTED |
| EXP-08 | Uncertainty propagation | Propagate uncertainty | Documented distributions | intervals, variance, robustness | NOT_STARTED: no empirical input distributions |
| EXP-09 | Ablation study | Assess component contribution | Models M0–M5 | comparative metrics | NOT_STARTED |
| EXP-10 | External exchanger/site validation | Assess transferability | Independent licensed data | external test metrics | BLOCKED |
| EXP-11 | Exergy/environmental extension | Supplementary analysis | Valid properties and emission factors | exergy/CO2 analysis | DEFERRED pending core model |
| EXP-12 | Zawiya source-version and displayed-precision propagation | Separate printed CP/T lineage from conflicting source enthalpy; quantify rounding-only numerical sensitivity | Zawiya CDU 2022 and 2026 published stream tables | source-version PTA comparison, 10,000-run seeded precision propagation, hashes and interpretation limits | COMPLETED: 10,000 seeded runs; outputs committed; CI tests/reproduction/experiment/schema validation passed |
| EXP-13 | Zawiya CDU one-at-a-time printed-resolution sensitivity | Rank individual CP and endpoint-temperature fields by impact on PTA targets | Canonical Zawiya CDU 2026 nine-stream table; ΔTmin 20 °C | 27 OAT parameters, 54 endpoint runs, per-metric rankings, hashes and CI-verified JSON/CSV | COMPLETED: 27 parameters / 54 endpoint runs; zero exclusions; energy-identity residual ≤1.46×10⁻¹¹ kW; per-cell CP resolution metadata corrected; push CI run 50193353774 passed |
| EXP-14 | Primary-source transcription cross-check for PTA cases | Compare archived case tables and reported targets directly with the primary source PDFs; identify transcription and metadata discrepancies | Shiraz 2016, Zawia reformer 2026, Zawiya CDU 2022/2026 | Row-level source comparison, CP×ΔT checks, citation corrections and unresolved-source register | COMPLETED AS SINGLE-REVIEWER DESK AUDIT: all four stream tables cross-checked; no numeric transcription mismatch found; Shiraz pagination conflict logged; independent second-person review remains open |
| EXP-15 | Independent algorithmic cross-implementation verification of PTA | Recompute targets without importing the PTA engine and review the governing equations | Shiraz 2016, Zawia reformer 2026 (five ΔTmin values), Zawiya CDU 2026 | Independent interval-overlap cascade, target comparison, energy-identity checks and limitations | COMPLETED: all seven executions reproduced at displayed precision; separate calculation path; second-person review and industrial validation remain open |

| EXP-20 | Heat-match feasibility formulation and scope gate | Specify exchanger-level terminal approach, branch splitting/recombination, pinch isolation and validation requirements before numerical allocation | EXP-18 segments and EXP-19 overlap screen; constant-CP assumptions | Mathematical formulation, superstructure contract, validation tests and claim boundaries | DESIGN SPECIFIED ONLY: no optimizer or numerical allocation run; EXP-19 overlap list is incomplete as a general match graph |

| EXP-21F | Extended-time CDU above-pinch diagnostic | Rerun only the unresolved above-pinch CDU subproblem with the EXP-21E/21C formulation unchanged and a 300 s limit | Zawiya CDU 2026; 3 equal-CP branches; 9 stages; ΔTmin 20°C; 90 candidate branch edges | Solver status/message and, only if primal solution exists, match schedule and balances | EXECUTED / NOT_SOLVED: two runs reached 300 s with no primal solution. EXP-21F execution and deterministic output both passed in run 50313160437. |

| EXP-21E | Independent CDU pinch-zone subproblem diagnosis | Determine whether the nine-stage CDU solve difficulty is localized above or below the pinch by solving two mathematically disjoint zone-specific MILPs | Zawiya CDU 2026; EXP-18 segments; EXP-21C fixed equal split; 3 branches; 9 stages; ΔTmin 20°C | Per-zone solver classification, match schedule, branch/parent balances, deterministic outputs, tests and hosted CI artifact | NUMERICAL RESULTS AND DETERMINISTIC OUTPUT VERIFIED in run 50313160437: below FEASIBLE (10 matches; 17,716.679 kW local recovery); above NOT_SOLVED at 120 s. JSON/CSV generator alignment passed byte-for-byte regeneration. |
| EXP-21G | CDU above-pinch active-match-count objective diagnostic | Test whether minimizing active exchanger-stage binaries finds a primal solution where EXP-21F zero-objective feasibility timed out; constraints and bounds remain unchanged | Zawiya CDU 2026 above pinch; 3 equal-CP branches; 9 stages; ΔTmin 20°C; 90 candidate branch edges; 300 s | Solver status, primal/optimality flags, active schedule and branch/parent balances if a finite primal exists; tests and hosted artifact | EXECUTED / NOT_SOLVED: 300 s time limit reached; no primal solution or objective value. CI run 50313160437 passed tests and execution. Tracked output added; dedicated deterministic check is in the subsequent workflow. |
| EXP-21H | CDU above-pinch branch-permutation symmetry reduction | Reduce label-permutation symmetry among identical equal-CP branches while retaining one representative per physical branch-permutation orbit | Zawiya CDU 2026 above pinch; 7 parent segments; 21 branch segments; 90 candidate branch edges; 3 branches; 9 stages; ΔTmin 20°C; 300 s | Symmetry-constraint count, solver/primal/optimality status, schedule and residuals if incumbent; baseline-vs-reduced toy optimum test; deterministic output and artifact | COMPLETED IMPLEMENTATION / FULL-CASE NOT_SOLVED: 14 valid ordering constraints; toy equivalence and deterministic regeneration passed. Full CDU MILP reached 300 s with no primal incumbent (not infeasible). CI run 50327507040 passed |

## Experiment execution template

- Experiment ID:
- Run ID:
- Date/time:
- Research question and hypothesis:
- Dataset IDs and exact file versions:
- Data split and leakage controls:
- Code commit:
- Environment/dependencies:
- Solver/model and settings:
- Random seed:
- Metrics and acceptance criteria:
- Output paths:
- Results, including failed runs:
- Deviations and limitations:
- Reviewer/status:

| EXP-16 | Pinch, heat-cascade and composite-curve coordinate audit | Independently reconstruct shifted pinch locations, interval cascades and separate hot/cold composite-curve coordinates | Three refinery source lineages; seven PTA executions | Pinch summary, 81-row interval cascade, separate composite-curve coordinates, existing figure-coordinate checks | COMPLETED: all stored pinch locations and interval cascade values reproduced; composite curves exported with independent origins (not horizontally aligned); second-person and plant validation remain open |

| EXP-17 | Horizontally aligned composite-curve reconstruction and utility-gap verification | Independently reconstruct T–H composite coordinates and translate at the internal pinch | Zawia reformer 2026 (ΔTmin 25°C); Zawiya CDU 2026 (ΔTmin 20°C); Shiraz assessed as no-internal-pinch boundary case | Aligned coordinate CSV, utility-gap summary, two SVG figures, derivation and limits report | COMPLETED computationally for two internal-pinch cases: pinch coordinates coincide after QCmin translation; upper/lower endpoint gaps reproduce QHmin/QCmin. Shiraz excluded from pinch anchoring; no plant validation or second-person review |

| EXP-18 | Pinch-based HEN feasibility screen and stream segmentation | Split each stream at the shifted pinch; check above/below zone duties and aggregate CP inequalities | Zawia reformer 2026 (ΔTmin 25°C); Zawiya CDU 2026 (ΔTmin 20°C) | Stream-segment CSV, aggregate CP/duty summary, feasibility-screen report | COMPLETED AS PRELIMINARY SCREEN: all four aggregate CP inequalities have the expected sign and zone duty balances recover QHmin/QCmin. No detailed exchanger matches or HEN topology claimed |


| EXP-19 | Pinch-zone stream-pair compatibility screening | Enumerate hot/cold stream-segment pairs with positive shifted-temperature overlap within the same pinch zone; create a candidate graph for constrained duty allocation | Zawia reformer 2026 (ΔTmin 25°C); Zawiya CDU 2026 (ΔTmin 20°C); EXP-18 stream segmentation | Reproducible candidate-pair CSV, generation script, unit test and interpretation report | COMPLETED FOR NECESSARY-CONDITION SCREENING: 29 candidate pairs (Zawia 1 above/9 below; Zawiya CDU 9 above/10 below). No duty allocation, exchanger matching or feasible HEN topology claimed |


| EXP-20A | Pairwise single-exchanger thermodynamic duty bounds | Compute isolated counter-current exchanger duty upper bounds for every same-pinch-zone hot/cold segment pair without using EXP-19 overlap as a hard filter | EXP-18 shifted-temperature segments; constant-CP sensible-heat assumptions | Pairwise CSV, reproducible script, analytical tests and scope report | COMPLETED: 30 pairwise bounds regenerated; run `50273732306` passed all 15 workflow steps; CSV committed and archived as an Actions artifact. Values remain independent pairwise bounds, not jointly achievable network duties |

| EXP-21 | Joint heat-duty allocation on pinch-constrained parallel-branch superstructure | Solve shared hot/cold branch fractions and exchanger duties jointly; enforce parent CP conservation, both terminal approaches, recombination and pinch utility rules | EXP-18 shifted segments; Zawia reformer ΔTmin 25°C; Zawiya CDU ΔTmin 20°C | LP model, match/stream-balance/summary outputs, infeasibility diagnostics, tests and reproducible CI | IMPLEMENTED; first hosted tests/model run and artifact passed. Zawia Reformer feasible (4 matches); Zawiya CDU infeasible in this restricted superstructure with local sink-capacity bottlenecks. run `50276006300` passed all workflow steps, including 31 tests and deterministic EXP-21 output comparison; artifact uploaded. No global HEN or industrial feasibility claim |



| EXP-21D | CDU stage-depth feasibility test from mandatory-pass lower bound | Explore whether increased serial depth changes feasibility after EXP-21C failure and quantify a necessary pass-count / cold-branch slot lower bound | Zawiya CDU 2026; EXP-18 shifted segments; 3 equal branches; 9 stages; ΔTmin 20°C | Analytical pass-count lower bound, 9-stage MILP, branch/parent balances, tests and deterministic CI | COMPLETED EXPERIMENT / NOT_SOLVED: corrected lower bound includes six above-pinch cold branches (C-1 and C-2): 24 mandatory passes versus 30 slots at 5 stages and 54 at 9 stages; it does not explain EXP-21C infeasibility. Nine-stage MILP reached the 120-second time limit with no primal solution; this is neither feasible nor infeasible. PR run 50290557951 passed all 42 tests and model execution. Tracked-output deterministic rerun pending. No global HEN or industrial feasibility claim |
| EXP-21C | Fixed equal parallel split with serial staged exchanger branches | Test a declared linear split-and-stage MILP without bilinear split-fraction × duty terms; compare against EXP-21B | EXP-18 shifted segments; 3 equal branches per parent segment; 5 stages; Zawia ΔTmin 25°C; Zawiya CDU ΔTmin 20°C | MILP, branch/parent enthalpy checks, match schedule, deterministic outputs, tests and CI | COMPLETED AND CI-VERIFIED: Zawia Reformer feasible (17 assignments; 4,177.4669 kW recovery; terminal/branch/parent residual checks pass); Zawiya CDU infeasible in the declared 3-branch/5-stage structure. PR run 50289137429 passed all 40 tests, model rebuilds, tracked-output deterministic checks and artifact upload. No global HEN or industrial feasibility claim |
| EXP-21B | Serial staged exchanger superstructure without stream splitting | Test whether sequential exchangers per stream segment remove EXP-21 CDU infeasibility while retaining fixed parent CP, one match per segment per stage and pinch isolation | EXP-18 shifted segments; Zawia Reformer ΔTmin 25°C; Zawiya CDU ΔTmin 20°C; three stages | MILP feasibility solver, staged match schedule, stream-balance outputs, tests and deterministic CI | COMPLETED AND CI-VERIFIED: Zawia Reformer feasible (4 assignments; 4,177.4669 kW); Zawiya CDU infeasible in the declared three-stage no-split structure. PR run 50281700183 passed all 35 repository tests, rebuilds and deterministic output checks. No global HEN or industrial feasibility claim |
