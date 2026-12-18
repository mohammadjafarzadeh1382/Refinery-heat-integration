# EXP-21G — Active-match-count objective diagnostic for CDU above pinch

**Date:** 2026-12-18  
**Parent:** EXP-21F  
**Question:** Can a nonzero objective that minimizes the number of active exchanger-stage binaries help HiGHS find a primal solution for the unresolved CDU above-pinch MILP?

## Model and controlled change

- Case: Zawiya CDU 2026, above-pinch segments only.
- Fixed inputs: 3 equal-CP branches per parent segment, 9 stages, 90 candidate branch edges, ΔTmin = 20 °C.
- Solver limit: 300 s per execution.
- Constraints, variable bounds, branch construction, terminal approaches, mandatory endpoints and pinch isolation are inherited unchanged from the EXP-21C/21F formulation.
- Only the objective changes: minimize the sum of active exchanger-stage binary variables.
- If the solver returns a time-limit incumbent, it is accepted only when the primal vector exists and is finite. Such a solution is classified FEASIBLE but not optimal; the solver message and optimality flag remain explicit.
- A solver-proven infeasible status remains INFEASIBLE. A timeout without a primal vector remains NOT_SOLVED.

This is an objective change, not symmetry reduction. The feasible set is intended to be identical because no constraints or bounds are changed; code review and tests must verify that only the objective vector and incumbent-acceptance policy differ.

## Why this test is useful

EXP-21F reached the 300 s limit without a primal solution under a zero objective. Minimizing active assignments can guide the branch-and-bound search toward sparse schedules. It may also make proving optimality harder; a valid incumbent is therefore reported separately from an optimality proof.

## Required outputs and checks

- Solver status, message, objective value, primal availability and optimality proof flag.
- Complete active match schedule and branch/parent balances only when a valid primal solution is available.
- Terminal-gap, branch-energy, parent-enthalpy and mandatory-branch residual checks from the shared solver.
- Two unit tests, deterministic JSON output and hosted CI artifact.

## Interpretation limits

- FEASIBLE is local to this fixed-split, nine-stage, above-pinch superstructure.
- A time-limit incumbent is feasible, not optimal.
- INFEASIBLE rejects only this declared superstructure, not every possible CDU HEN.
- No plant-wide recovery, full CDU network, exchanger area, cost, fouling prediction or independent industrial validation is claimed.

## References

1. Ali, A. M., Sultan Husayn, R. H., Omar, N. M. A., & Abdullah, A.-B. (2026). Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery: A Comparison of Pinch Analysis and a Simplified Superstructure Approach. *Alqalam Almoner Journal of Humanities and Applied Sciences*, 2(2), 154–177. https://doi.org/10.5281/bjwzfy38.
2. Papoulias, S. A., & Grossmann, I. E. (1983). A structural optimization approach in process synthesis—II: Heat recovery networks. *Computers & Chemical Engineering*, 7(6), 707–721. https://doi.org/10.1016/0098-1354(83)85023-6.
3. SciPy developers. scipy.optimize.milp API and solver status documentation: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html.
4. Huangfu, Q., & Hall, J. A. J. (2018). Parallelizing the dual revised simplex method. *Mathematical Programming Computation*, 10(1), 119–142. https://doi.org/10.1007/s12532-017-0130-5.

The references contextualize the model and solver only; they do not validate the data or numerical outcome.


## Hosted result — EXP-21G (18 December 2026)

- Workflow run [50313160437](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50313160437) completed successfully; all test, EXP-21G execution and the surrounding EXP-21E/21F deterministic checks passed.
- The above-pinch MILP (7 parent segments, 21 branch segments, 90 candidate branch edges; 3 equal-CP branches; 9 stages) reached the 300 s time limit.
- HiGHS returned `NOT_SOLVED`, Status 13, `primal_status=None`. No objective value, primal incumbent, match schedule, process recovery, utility or energy residual is available.
- The active-match-count objective did not produce a primal solution within the same 300 s limit. It did not establish infeasibility and did not improve on EXP-21F's zero-objective baseline classification.
- Machine-readable output is tracked at `results/hen-screening/EXP-21G-CDU-ABOVE-PINCH-MIN-MATCHES-2026-12-18.json`. Artifact ID: 17236905258; artifact name: `pta-and-sensitivity-outputs-50313160437`.
- A subsequent CI workflow change enables byte-for-byte deterministic verification of this tracked JSON. That new verification run must pass before deterministic reproducibility of EXP-21G is marked verified.

**Interpretation:** This objective-only search change was unsuccessful as a primal-solution discovery strategy under the declared time budget. It is not evidence that the underlying fixed-split superstructure is infeasible, and it is not a full CDU network result.
