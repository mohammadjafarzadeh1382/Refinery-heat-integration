# EXP-21E — Independent CDU pinch-zone subproblem diagnosis

**Date:** 2026-12-18  
**Case:** Zawiya CDU 2026 (nine published streams; EXP-18 segmentation)  
**Reference basis:** ΔTmin = 20 °C; three equal-CP branches per parent pinch-zone segment; nine serial stages; 120 s solver limit per subproblem.  
**Solver:** SciPy `milp` / HiGHS, reusing the EXP-21C fixed-split serial-stage formulation.

## Research question

Does the EXP-21D nine-stage CDU solve difficulty arise from one pinch zone, or is it present in both above- and below-pinch subproblems when they are solved independently?

## Decomposition validity

The decomposition is mathematically valid for the *declared EXP-21C superstructure* because (i) cross-pinch exchanger edges are prohibited, (ii) parent CP and equal branch fractions are fixed inputs rather than shared decision variables, and (iii) there are no inter-zone mixing, recombination or shared decision constraints. Each stream's above- and below-pinch portions are distinct fixed segments. The two MILPs therefore have disjoint decision-variable sets.

This is not a universal statement that every physical HEN can be decomposed without coupling. If variable split fractions, cross-pinch transfer, shared equipment, inter-zone mixing or plant-wide constraints are introduced, the decomposition must be revisited.

## Procedure

1. Load the EXP-18 shifted pinch-zone segmentation.
2. Retain only Zawiya CDU 2026 rows.
3. Build one above-pinch and one below-pinch input set.
4. Independently expand each parent segment into three equal-CP branches.
5. Solve each zone with nine serial stages and a 120-second limit.
6. Preserve solver classification: FEASIBLE, INFEASIBLE only for solver proof status, otherwise NOT_SOLVED.
7. Export per-zone summary, match schedule, branch balances, parent balances and JSON provenance/result payload.

## Required interpretation

- FEASIBLE is local to the specified fixed-split, nine-stage, one-exchanger-per-branch-per-stage superstructure.
- INFEASIBLE rejects that zone's declared structure, not all possible HENs.
- NOT_SOLVED (including time limit without a primal solution) is neither feasible nor infeasible.
- If both zones are FEASIBLE, this supports feasibility of their union only under the fixed and disjoint decomposition assumptions above; it is not an area/economic/global network optimum or industrial validation.
- No result is to be inferred until hosted CI output and artifacts are inspected.

## Outputs

- `scripts/run_exp21e_cdu_pinch_zone.py`
- `tests/test_exp21e_cdu_pinch_zone.py`
- `results/hen-screening/EXP-21E-CDU-PINCH-ZONE-SUMMARY-2026-12-18.csv`
- `results/hen-screening/EXP-21E-CDU-MATCHES-2026-12-18.csv`
- `results/hen-screening/EXP-21E-CDU-BRANCH-BALANCES-2026-12-18.csv`
- `results/hen-screening/EXP-21E-CDU-PARENT-BALANCES-2026-12-18.csv`
- `results/hen-screening/EXP-21E-CDU-PINCH-ZONE-2026-12-18.json`


## Hosted CI result and numerical audit (run 50296802908)

**Hosted workflow:** https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50296802908  
**Conclusion:** success. Compile, full unit-test suite, all earlier experiment runs, EXP-21D, EXP-21E, deterministic regeneration checks, JSON schema validation and artifact upload all passed.  
**Artifact:** `pta-and-sensitivity-outputs-50296802908`, artifact ID `17226842831`, SHA-256 `8b1f39637a92ddd6cfbc7c63985bc647d20f82270a8c31b6bad0b80372273a3d`.

### Per-zone results

| Metric | Above pinch | Below pinch |
|---|---:|---:|
| Parent segments | 7 | 7 |
| Equal-CP branch segments | 21 | 21 |
| Candidate branch edges | 90 | 90 |
| Stages | 9 | 9 |
| Solver status | NOT_SOLVED | FEASIBLE (HiGHS optimal) |
| Active exchanger-stage assignments | none returned | 10 |
| Process heat recovery | not available | 17,716.679 kW |
| Maximum terminal-gap violation | not available | 0 °C |
| Maximum branch energy residual | not available | 9.095×10⁻¹³ kW |
| Maximum parent enthalpy residual | not available | 1.819×10⁻¹² kW |
| Mandatory-branch residual | not available | 0 kW |

The above-pinch MILP reached its 120 s limit with no primal solution (`HiGHS Status 13; primal_status=None`). It is **NOT_SOLVED**, not infeasible. No match schedule, heat recovery, utility result or residual can be inferred for that zone.

The below-pinch result has ten active exchanger-stage assignments. Its process heat recovery is a local subproblem total only; it must not be added to or interpreted as a complete CDU network recovery while the above-pinch problem remains unresolved.

### Numerical audit of the feasible below-pinch solution

- All ten reported matches are below-pinch and obey the model's two counter-current terminal inequalities; the smallest reported terminal gap is 0 °C in shifted coordinates, equivalent to the imposed actual ΔTmin of 20 °C under EXP-18 shifted-temperature convention.
- Parent-stream recombination closes to floating-point precision; maximum absolute parent enthalpy residual is 1.819×10⁻¹² kW.
- Maximum branch duty-balance residual is 9.095×10⁻¹³ kW.
- Every below-pinch cold branch reaches its required endpoint; maximum mandatory-branch residual is zero.
- The model uses fixed equal one-third branch fractions. It does not optimize split ratios or allow inter-stage mixing/recombination.

### Interpretation and next diagnostic

The current evidence localizes the computational bottleneck to the **above-pinch MILP** under the same 3-branch/9-stage structure and 120 s limit. It does not identify a thermodynamic infeasibility. The below-pinch model is feasible, but a complete CDU feasibility conclusion is unavailable until the above-pinch subproblem is solved or proved infeasible.

Next experiment EXP-21F should isolate the above-pinch case and investigate solver performance without changing thermodynamic assumptions: first rerun with a longer time limit and capture solver diagnostics; then test a mathematically valid symmetry-reduced formulation for identical equal-CP branches. Any changed formulation must be separately identified and compared against the baseline. Do not silently overwrite EXP-21E.

## References and reproducibility sources

1. Ali, A. M., Sultan Husayn, R. H., Omar, N. M. A., & Abdullah, A.-B. (2026). Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery: A Comparison of Pinch Analysis and a Simplified Superstructure Approach. *Alqalam Almoner Journal of Humanities and Applied Sciences*, 2(2), 154–177. https://doi.org/10.5281/bjwzfy38. Input source: Table 1, printed pp. 157–158; see `datasets/Zawiya-refinery-CDU-2026/README.md`.
2. EXP-21C formulation and implementation: `research-management/EXP-21C-FIXED-SPLIT-STAGED-SUPERSTRUCTURE-2026-12-18.md` and `scripts/solve_fixed_split_staged_heat_duty_allocation.py`.
3. EXP-21D depth test and lower-bound analysis: `research-management/EXP-21D-CDU-NINE-STAGE-FEASIBILITY-TEST-2026-12-18.md` and `scripts/run_exp21d_cdu_stage_depth.py`.
4. Papoulias, S. A., & Grossmann, I. E. (1983). A structural optimization approach in process synthesis—II: Heat recovery networks. *Computers & Chemical Engineering*, 7(6), 707–721. https://doi.org/10.1016/0098-1354(83)85023-6.
5. Virtanen, P., Gommers, R., Oliphant, T. E., et al. (2020). SciPy 1.0: Fundamental Algorithms for Scientific Computing in Python. *Nature Methods*, 17(3), 261–272. https://doi.org/10.1038/s41592-019-0686-2.
6. Huangfu, Q., & Hall, J. A. J. (2018). Parallelizing the dual revised simplex method. *Mathematical Programming Computation*, 10(1), 119–142. https://doi.org/10.1007/s12532-017-0130-5.
7. SciPy developers. `scipy.optimize.milp` API and solver status definitions: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html.
8. HiGHS project. Solver software and citation guidance: https://highs.dev/.

**Citation discipline:** references 4–6 describe solver/optimization context; they do not validate the refinery data or establish industrial feasibility. The case inputs remain published-table data, not historian measurements.


## EXP-21E deterministic-output audit correction (18 December 2026)

A later workflow run ([50299319580](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50299319580)) executed EXP-21E successfully but failed the byte-for-byte regeneration step for two tracked files only: the JSON result payload and the summary CSV. The cause was a manual serialization/schema reconstruction that did not match the current generator (including renamed fields, additional per-subproblem metadata and one trailing empty CSV field). The model outcome itself did not change.

Both tracked files have now been aligned to the generator's exact schema and serialization. The other three EXP-21E CSV outputs did not differ. A fresh hosted CI run is required before calling deterministic reproducibility re-verified. The earlier successful EXP-21E run and artifact remain the numerical provenance for the result.


The corrected JSON and summary CSV are now committed against the generator output; this documentation commit also requests a fresh push-triggered CI verification. The corrected files are not considered deterministic-CI-verified until that run completes successfully.
