# EXP-24 — Complete HEN synthesis: formulation and data-readiness gate

**Date:** 2026-12-21  
**Base:** `feature/pta-engine-v0.1` at `4fc9002cf3a22c884a1b6112cd653c67887aadce`  
**Working branch:** `feature/hen-complete-synthesis-v1`  
**Status:** Scope and data audit opened; no complete-network solution is claimed.

## 1. Objective

Advance beyond EXP-21's fixed equal-split staged feasibility MILP toward a general heat-exchanger-network synthesis (HENS) formulation. The target model must select exchanger matches, stage assignments, stream splits and bypasses, intermediate temperatures, utility duties, and a declared objective. It must distinguish:
- thermodynamic feasibility;
- topology optimality for a specified superstructure;
- economic optimality for a fully parameterized cost model;
- plant feasibility, which additionally requires hydraulic, mechanical, control and operating data.

A solver result is only globally optimal for the mathematical formulation actually encoded and only when the solver proves optimality.

## 2. Current baseline and limitations

EXP-21/21B/21C use restricted superstructures. EXP-21C fixes the number of parallel branches and assigns equal heat-capacity flow to each branch. EXP-21D–21N investigate stage depth, branch symmetry, cover cuts and the CDU above-pinch MILP. The above-pinch CDU model has not produced a primal incumbent in the recorded 300 s experiments; the LP relaxation is not a physical network.

The existing approach therefore does not yet provide a general topology optimization with decision-variable split fractions, complete utility integration, area/capital cost and operating cost.

## 3. Available data and admissible uses

### 3.1 Zawiya CDU 2026

The published stream table contains nine process streams (six hot, three cold), supply and target temperatures, heat-capacity flow rates and printed enthalpy changes. It supports a constant-CP sensible-heat thermal synthesis model and comparison of alternative topologies under declared assumptions.

It does **not** provide a complete economic/mechanical design basis. The archived table does not supply stream-specific heat-transfer coefficients, viscosity/density/pressure, allowable pressure drops, exchanger material/design constraints, utility supply/return conditions and prices, or exchanger capital-cost correlations. Accordingly, a minimum-total-annualized-cost (TAC) claim for this CDU cannot be supported from the current stream table alone.

### 3.2 OpenHENS benchmark archive

The repository archives 18 CSV cases and one workbook, representing 213 process-stream records. The CSVs include temperatures, heat-capacity flow rates, heat-transfer coefficients and a stream-cost column; the archive includes generic and non-refinery cases. Each case must retain its source identity and sector classification. The OpenHENS archive is appropriate for algorithmic verification and literature benchmark comparisons, not for treating every case as a refinery.

## 4. Target mathematical formulation

The implementation should be developed in separate, testable layers.

### Layer A — thermal network synthesis

Use a stage-wise superstructure with:
- binary match-selection variables for hot/cold stream pairs at each stage;
- continuous exchanger duties;
- stream temperature variables at stage boundaries;
- explicit hot/cold stream energy balances;
- at-most-one-match-per-stream-per-stage constraints;
- minimum terminal temperature approach constraints at both exchanger ends;
- stream splitting and bypass/recombination with parent enthalpy conservation;
- hot/cold utility variables and correct pinch placement;
- explicit upper bounds and valid, pair-specific activation constants.

The formulation must not silently impose equal splits if split fractions are claimed to be optimized. Any linearization or discretization of split fractions must be declared, tested against a small nonlinear reference, and its approximation error reported. A fixed-split MILP remains a restricted benchmark, not the general model.

### Layer B — area and cost

Where heat-transfer coefficients and utility data are available, calculate exchanger area using a documented heat-transfer relation and a valid temperature-driving-force treatment. For counter-current exchangers, use LMTD or a justified approximation; do not use an arbitrary constant U. Include area-dependent capital cost and utility operating cost only when the required coefficients and annual operating assumptions are sourced.

If nonlinear area equations are approximated piecewise-linearly, report breakpoints, approximation error and sensitivity. If the solver handles a nonconvex MINLP, report solver/version, bounds, gap, incumbent and termination status.

### Layer C — practical constraints

Add pressure-drop, velocity, exchanger-type, material, fouling allowance, cleaning and control constraints only when the necessary physical data are available. These cannot be inferred from stream CP and temperatures.

## 5. Objective and comparison protocol

Do not combine incomparable metrics into an arbitrary weighted score. Use either:
1. a sourced TAC objective; or
2. a lexicographic thermal objective: first satisfy/approach the PTA utility targets, then minimize exchanger count, then minimize area proxy under explicitly stated assumptions.

Benchmark comparisons must use identical stream tables, ΔTmin, utility assumptions, stage limits and feasibility tolerances. Report at minimum: feasibility, QH, QC, heat recovery, active exchanger count, total area (if valid), objective value, best bound, MIP gap, wall time and maximum constraint residual.

## 6. Required verification gates

1. Analytical one-hot-stream and two-stream cases with hand-computable duties.
2. Published small HEN cases with known topology/utility targets.
3. Independent implementation cross-check on at least one benchmark.
4. Split-fraction and parent-stream energy conservation tests.
5. Both terminal approach checks on every active exchanger.
6. Pinch rule checks and utility accounting.
7. Deterministic output/provenance tests.
8. Sensitivity to stage count, split discretization (if used), ΔTmin and solver limits.
9. A complete audit of infeasible, unbounded, time-limited and incumbent statuses.

## 7. Immediate work sequence

- First implement and validate the general thermal topology model on small OpenHENS/Yee–Grossmann benchmarks.
- Then run a benchmark matrix across the admissible OpenHENS cases and compare against published targets and, where possible, OpenHENS results.
- Only after those gates pass, apply the thermal model to the nine-stream Zawiya CDU.
- Keep area/TAC optimization disabled for Zawiya until utility prices, U-values/design correlations and annualization assumptions are obtained from traceable sources.
- Preserve EXP-21 outputs as historical restricted-superstructure experiments; do not overwrite or relabel them as complete HEN synthesis.

## 8. Claim boundary

At the creation of this document, no new complete HEN model has been implemented or solved, no PR has been merged, and no new solver result exists. The branch is a separate development line. A complete HEN result will be reported only after code, tests, benchmark outputs and solver evidence are committed and independently checked.
