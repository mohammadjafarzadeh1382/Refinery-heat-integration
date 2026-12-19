# EXP-21N — Structural audit and next-solve strategy (2026-12-19)

## Purpose

This audit follows the successful CI run `50503238281`. It explains why EXP-21L/21M remain difficult and defines a lower-risk sequence for the next solver experiment. It does not claim a new CDU solution.

## Verified baseline

- GitHub Actions run `50503238281`: both `tests` and `scip_diagnostic` jobs succeeded.
- EXP-21L's SCIP run reached its 300 s time limit with no primal solution: `NOT_SOLVED`.
- The EXP-21L artifact reports 7 parent segments, 21 equal-CP branch segments, 90 candidate branch edges, 9 stages, 15 mandatory branch endpoints, 15 branch-cover cuts and 14 symmetry-breaking constraints.
- The independent toy-network tests passed (4 tests in the SCIP job).
- A time limit is not evidence of infeasibility.

## Model-size reconstruction

The current formulation creates:

| Component | Count |
|---|---:|
| Branch temperature variables | 21 × (9 + 1) = 210 |
| Edge-stage duty variables | 90 × 9 = 810 |
| Edge-stage binary activation variables | 90 × 9 = 810 |
| **Total variables** | **1,830** |
| **Binary variables** | **810** |

Constraint count reconstructed directly from the formulation:

| Constraint family | Count |
|---|---:|
| Initial branch temperatures | 21 |
| Stage-wise branch energy balances | 21 × 9 = 189 |
| At-most-one exchanger per branch per stage | 21 × 9 = 189 |
| Duty activation links | 90 × 9 = 810 |
| Two terminal-approach inequalities per edge-stage | 90 × 9 × 2 = 1,620 |
| Mandatory branch endpoint equalities | 15 |
| Mandatory branch-cover cuts | 15 |
| Adjacent-branch symmetry constraints | 14 |
| **Total** | **2,873** |

The dominant combinatorial block is the 810 binary edge-stage assignments. The current symmetry constraints order aggregate active counts but do not fully remove all equivalent stage/edge permutations. Feasibility emphasis alone does not reduce this model size.\n\n**Count reconciliation:** the EXP-21I archived audit reported 2,858 rows because its builder call did not enable the 15 optional branch-cover cuts. The EXP-21M call enables those cuts, giving 2,873 rows while leaving the variable count unchanged. Thus the 15-row difference is a configuration difference, not evidence of a missing mandatory-endpoint constraint. EXP-21N now instruments both configurations directly and verifies the row-count delta; the assembled matrix export is the authority.

## Important formulation observations

1. **The above-pinch CDU subproblem has an asymmetric topology.** Five hot parent segments and two cold parent segments expand to 15 hot branches and 6 cold branches. Their complete bipartite pairing creates 90 branch edges.
2. **Nine stages multiply the binary search space.** Each candidate branch pair receives a separate binary activation variable at every stage.
3. **The present feasibility mode is still a mixed-integer model.** A zero objective changes search guidance, not the number of binary variables or the strength of the relaxation.
4. **The existing branch-cover cuts are necessary lower bounds, not a complete tightening strategy.** They constrain each mandatory branch's total incident activations but do not directly couple the required heat duty to the available counterpart branches across the whole network.
5. **The model has no incumbent at 300 seconds.** Therefore post-solve physical residuals are unavailable; this must not be reported as a physical-balance failure or infeasibility.

## Recommended next sequence (EXP-21N)

Do not immediately increase the time limit or run several expensive full solves.

### N1 — Formulation audit without optimization

- Capture both exact configurations from the assembled model: EXP-21I baseline without cover cuts and EXP-21M strengthened model with cover cuts. Verify the 15-row difference and export matrix nonzeros.
- Record edge degree per branch and mandatory duty / incident-edge capacity.
- Verify every generated edge has positive feasible capacity and that every mandatory branch has at least one incident edge.
- Add a deterministic test that compares the exported counts with the reconstructed baseline above.

### N2 — Continuous-relaxation diagnostic

- Solve the identical linear model with activation variables relaxed to continuous [0,1].
- Use a strict short time limit and record primal status, residuals and objective (zero objective for feasibility).
- If the LP relaxation itself cannot produce a feasible point, inspect physical constraints and input data before further MILP tuning.
- If LP is feasible quickly, the remaining difficulty is primarily integrality/search or weak relaxation; do not infer that the integer model is feasible from the LP result.

### N3 — Controlled symmetry and stage sensitivity

- Compare the current aggregate symmetry constraints against a stronger, mathematically valid lexicographic ordering of equivalent branches.
- Evaluate reduced stage counts only as separate restricted-superstructure diagnostics. A feasible result at fewer stages is a valid result for that restricted network; failure at fewer stages is not proof that the nine-stage model is infeasible.
- Preserve the original physical assumptions and report all restrictions explicitly.

### N4 — Full MILP only after N1–N3

Run one full CDU attempt only after the diagnostic identifies a defensible reduction. Keep a primal incumbent only after terminal-gap, branch-energy, parent-enthalpy and mandatory-duty residual checks pass.

## Acceptance and reporting rules

- `FEASIBLE` requires a primal solution and successful physical residual checks.
- `INFEASIBLE` requires a solver proof.
- A time limit without a primal solution remains `NOT_SOLVED`.
- A feasible solution applies only to the fixed equal-CP, above-pinch, staged superstructure. It is not a complete refinery HEN design, an economic optimum, or independent industrial validation.

## Current status

**N1 and N2 are completed and artifact-verified. N3 and N4 remain open.** EXP-21N solves only the continuous relaxation; it does not solve the full CDU MILP or establish integer feasibility.


## EXP-21N implementation checkpoint

- Added `scripts/run_exp21n_cdu_structural_lp_audit.py` to intercept the actual model builder before integer optimization, capture both matrix configurations, and solve only the continuous relaxation of the cover-cut model.
- Added `tests/test_exp21n_cdu_structural_lp_audit.py` to verify 1,830 total variables, 810 binaries, 2,858 baseline rows and 2,873 rows with the 15 cover cuts.
- Added the EXP-21N run and deterministic JSON check to `.github/workflows/pta-ci.yml`; push/PR path filters and artifact collection include the new experiment.
- This experiment does not run the full CDU MILP and does not claim an integer-feasible network. The numerical output is archived at `results/hen-screening/EXP-21N-CDU-ABOVE-PINCH-STRUCTURAL-LP-AUDIT-2026-12-19.json` and in workflow artifact `pta-and-sensitivity-outputs-50508740185`.

## EXP-21N numerical result — verified 2026-12-19

The captured matrix and root-LP output were verified in the successful workflow artifact from run 50508740185. The JSON is now committed at `results/hen-screening/EXP-21N-CDU-ABOVE-PINCH-STRUCTURAL-LP-AUDIT-2026-12-19.json`.

| Metric | Baseline, no cover cuts | Strengthened, 15 cover cuts |
|---|---:|---:|
| Total variables | 1,830 | 1,830 |
| Binary variables | 810 | 810 |
| Continuous variables | 1,020 | 1,020 |
| Constraint rows | 2,858 | 2,873 |
| Matrix nonzeros | 12,132 | 12,942 |
| Matrix density | 0.00231963 | 0.00246158 |

The 15 cover cuts add exactly 15 rows and 810 nonzero coefficients without changing the variable set. The 60-second continuous root-LP relaxation with cover cuts returned **OPTIMAL** (HiGHS status 7), with objective/lower bound 24.000000000000018 active-match units and 84 fractional activation variables.

**Interpretation:** this is a continuous-relaxation lower-bound/structure diagnostic only. The 84 fractional variables show that the LP point is not an integer activation pattern. LP optimality does not prove integer feasibility, and the full CDU above-pinch MILP remains **NOT_SOLVED** after the separate 300-second SCIP run. No exchanger schedule, physical allocation, full-network recovery or infeasibility proof follows from EXP-21N.

**Completed:** N1 structural matrix capture and count reconciliation; N2 continuous-relaxation diagnostic.  
**Open:** N3 controlled symmetry/stage sensitivity; N4 any full MILP attempt, only after a justified formulation reduction.
