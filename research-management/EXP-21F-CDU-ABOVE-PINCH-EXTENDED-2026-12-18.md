# EXP-21F — Extended-time CDU above-pinch solve

**Date:** 2026-12-18  
**Parent experiment:** EXP-21E  
**Question:** Does the CDU above-pinch subproblem produce a primal solution when the time limit is increased, without changing its mathematical formulation?

## Baseline

EXP-21E above-pinch used 3 equal-CP branches per parent segment, 9 serial stages, 90 candidate branch edges and a 120 s limit. HiGHS returned time limit with no primal solution. Its classification remains NOT_SOLVED.

## EXP-21F design

- Isolate only the Zawiya CDU above-pinch segments.
- Preserve the EXP-21E/21C formulation, branch policy, stage count, candidate-edge construction, temperature bounds and terminal constraints.
- Increase the time limit to 300 s.
- Record solver message and status without recoding time limit as infeasible.
- Export the complete primal match schedule and branch/parent balances only if the solver returns a valid solution.
- Compare with EXP-21E baseline; do not overwrite EXP-21E files.

## Interpretation

FEASIBLE means a solution exists in this declared above-pinch fixed-split, nine-stage structure. INFEASIBLE is accepted only if the solver proves infeasibility. A timeout or any status without a primal solution remains NOT_SOLVED. Even a feasible above-pinch solution combined with EXP-21E's below-pinch feasible solution establishes feasibility only for the disjoint fixed-input subproblems and stated assumptions; it is not a full equipment design, global optimum, or industrial validation.

## References

1. Ali, A. M., Sultan Husayn, R. H., Omar, N. M. A., & Abdullah, A.-B. (2026). Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery: A Comparison of Pinch Analysis and a Simplified Superstructure Approach. *Alqalam Almoner Journal of Humanities and Applied Sciences*, 2(2), 154–177. https://doi.org/10.5281/bjwzfy38. Source data: Table 1, printed pp. 157–158.
2. Papoulias, S. A., & Grossmann, I. E. (1983). A structural optimization approach in process synthesis—II: Heat recovery networks. *Computers & Chemical Engineering*, 7(6), 707–721. https://doi.org/10.1016/0098-1354(83)85023-6.
3. SciPy developers. `scipy.optimize.milp` API and solver status documentation: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html.
4. Huangfu, Q., & Hall, J. A. J. (2018). Parallelizing the dual revised simplex method. *Mathematical Programming Computation*, 10(1), 119–142. https://doi.org/10.1007/s12532-017-0130-5.

The literature references contextualize the model and solver; they do not validate the CDU data or EXP-21F outcome.


## Hosted result — EXP-21F (run 50299319580)

- The above-pinch CDU subproblem was executed twice by the workflow at the declared 300 s time limit. Both executions returned NOT_SOLVED: HiGHS reported time limit reached (Status 13) with primal_status=None.
- Model dimensions remained 7 parent segments, 21 equal-CP branch segments, 90 candidate branch edges, 3 branches per parent segment and 9 stages. No primal match schedule, heat-recovery value, utility value or energy residual is available.
- Increasing the time limit from EXP-21E's 120 s to 300 s did not resolve the solve. It does not prove infeasibility.
- EXP-21F execution and its own deterministic regeneration step both passed in run [50299319580](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50299319580). The overall workflow later failed at the separate EXP-21E tracked-output comparison; do not describe the overall run as successful.
- Artifact [17229281140](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50299319580) was uploaded despite the later failure. The archive SHA-256 is 46fc33abcc9f85f0da855a3e08acd385708710c1545d42bd2e98c2df6299a477.
- Conclusion: the unresolved bottleneck persists in the above-pinch MILP under the unchanged fixed-split nine-stage formulation. A next formulation experiment may test an objective-based search strategy, but must preserve a zero-objective baseline and separately verify that the feasible set is unchanged.

**Claim boundary:** EXP-21F is a computational solver-performance diagnostic on published-table-derived segments. It is not proof of physical HEN infeasibility, a complete CDU design, an industrial validation or an optimized network.
