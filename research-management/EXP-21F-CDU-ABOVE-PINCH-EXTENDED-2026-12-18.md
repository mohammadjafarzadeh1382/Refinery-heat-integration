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
