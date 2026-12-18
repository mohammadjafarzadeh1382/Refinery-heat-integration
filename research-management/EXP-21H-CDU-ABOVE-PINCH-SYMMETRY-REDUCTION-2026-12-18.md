# EXP-21H — Branch-permutation symmetry reduction for CDU above pinch

**Date:** 2026-12-18  
**Parent:** EXP-21G  
**Question:** Can a mathematically valid symmetry-breaking rule reduce the branch-and-bound search enough to obtain a primal solution for the unresolved CDU above-pinch MILP?

## Motivation and model

EXP-21F (zero objective) and EXP-21G (minimize active exchanger-stage binaries) both reached 300 s without a primal solution. EXP-21H retains the EXP-21G objective, all variables, bounds, thermodynamic constraints, stage constraints and terminal-approach constraints. It adds only ordering constraints for interchangeable equal-CP branches.

For each parent segment, its parallel branches have identical:
- parent CP and fixed branch CP;
- shifted-temperature interval and initial temperature;
- zone and stream role;
- allowable matching relationships, because the candidate graph is complete across the hot and cold branches within that zone.

Branch labels therefore have no physical meaning. For each branch, define its active-stage count as the sum of all incident exchanger-stage binary variables. The symmetry breaker requires these counts to be non-increasing with branch number:
`count(B1) >= count(B2) >= ... >= count(Bn)`.

This is a valid orbit representative rule: any feasible labelled solution can independently permute the identical branches within each parent segment so their integer active-stage counts are sorted. Thus at least one representative of every physically distinct branch-permutation orbit satisfies the added inequalities. It removes label permutations, not physical exchanger choices.

## Controlled comparison

- Case: Zawiya CDU 2026, above pinch only.
- 7 parent segments; 21 branch segments; 90 candidate branch edges.
- 3 equal-CP branches per parent; 9 stages; ΔTmin = 20 °C.
- Objective: same as EXP-21G, minimize active exchanger-stage binary variables.
- Time limit: 300 s.
- Baseline: EXP-21G without symmetry-breaking constraints, NOT_SOLVED at 300 s.
- Expected symmetry constraints: two adjacent-branch inequalities for each parent segment with three branches (up to 14 in this case).

## Validation requirements

- Test a small feasible instance with and without branch symmetry reduction and verify that feasibility and objective value are preserved.
- Check the exact number of added inequalities and deterministic JSON output.
- If a primal incumbent appears, validate every terminal gap, branch energy balance, parent recombination and mandatory endpoint residual.
- Distinguish a feasible incumbent from a proven optimum; timeout without primal remains NOT_SOLVED.

## Interpretation limits

- The symmetry rule preserves physical feasibility only under the stated identical-branch construction and complete within-zone candidate graph.
- It does not relax equal branch fractions or add split optimization, mixing, cross-pinch matches, area, UA, hydraulics, cost or fouling.
- INFEASIBLE, if proven, rejects only this declared superstructure.
- No complete CDU network, plant-wide optimum or independent industrial validation is claimed.

## References

1. Sherali, H. D., & Smith, J. C. (2001). Improving discrete model representations via symmetry considerations. *Management Science*, 47(10), 1396–1407. https://doi.org/10.1287/mnsc.47.10.1396.10260.
2. Margot, F. (2010). Symmetry in integer linear programming. In *50 Years of Integer Programming 1958–2008*, 647–686. https://doi.org/10.1007/978-3-540-68279-0_17.
3. Ali, A. M., et al. (2026). Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery. https://doi.org/10.5281/bjwzfy38.
4. SciPy developers. scipy.optimize.milp API: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html.

The references support the general symmetry-breaking and solver methodology; they do not validate the industrial dataset or numerical result.


## Initial CI test correction

The first EXP-21H CI attempts exposed a test-harness scope mismatch, not a symmetry-breaker infeasibility: the reduced model runner correctly filtered the above-pinch rows, while the baseline side of the toy equivalence test accidentally passed both above- and below-pinch rows into the shared solver. This doubled the baseline candidate scope and made the objective values incomparable (2 versus 4). The test now filters the baseline to the same above-pinch rows before comparing feasibility and objective value. Hosted CI run 50327507040 completed successfully. The toy baseline-versus-symmetry test, exact 14-constraint count, compile/tests and deterministic output regeneration all passed. On the full CDU above-pinch MILP, HiGHS again reached the 300 s limit with no primal solution (Status 13; primal_status=None): EXP-21H remains NOT_SOLVED, not INFEASIBLE. The symmetry breaker therefore passes its mathematical/test and reproducibility checks, but did not obtain a primal incumbent or demonstrate a runtime benefit on this case.


## Hosted CI result — 18 December 2026

- Workflow run [50327507040](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50327507040) completed successfully on the PR branch. Compilation, full unit tests, EXP-19/20A/21/21B/21C/21D/21E/21F/21G/21H execution, all deterministic regeneration checks, sensitivity experiments, JSON Schema validation and artifact upload passed.
- EXP-21H added exactly 14 branch-count ordering inequalities (two per each of seven parent segments). The controlled toy test passed with and without symmetry reduction and preserved feasibility/objective.
- Full CDU above-pinch MILP: 7 parent segments, 21 branch segments, 90 candidate branch edges, 3 equal-CP branches, 9 stages, 300 s. HiGHS returned Status 13 / time limit, with no primal solution, no incumbent and no objective value. Classification is `NOT_SOLVED`, not infeasible.
- The symmetry-breaking formulation and deterministic output are verified; however, no solver-performance improvement or industrial HEN feasibility is demonstrated by this run.
- Artifact ID: `17243303677`; SHA-256: `45a5588566353ad41aecad20287227f74a02259ee6255d8adbaf1db58029d434`.
