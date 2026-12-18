# EXP-20 — Heat-match feasibility formulation and scope gate

**Date:** 2026-12-18  
**Branch:** `feature/pta-engine-v0.1`  
**Status:** FORMULATION / DESIGN AUDIT ONLY — no numerical match allocation or HEN feasibility claim.

## 1. Purpose

Define the minimum physically meaningful constraints required before converting EXP-19 stream-pair candidates into exchanger duties. This experiment deliberately does not run an optimizer. The purpose is to prevent a temperature-overlap screen or a simplified interval allocation from being mislabeled as a feasible heat-exchanger network.

## 2. Important correction to EXP-19 interpretation

EXP-19 enumerates stream-segment pairs whose **shifted-temperature ranges overlap** within the same pinch zone. This is a useful subset of pairs that can approach the specified minimum temperature difference somewhere along their temperature ranges. It is **not a complete match-candidate graph**: two streams may exchange heat with a terminal approach greater than ΔTmin even when their shifted-temperature intervals do not overlap.

Accordingly:
- the 29 rows are overlap-qualified screening pairs, not all physically possible hot/cold matches;
- absence from the CSV must not be interpreted as proof that a pair cannot exchange heat;
- presence in the CSV is not proof of exchanger feasibility, adequate duty, or a feasible network;
- EXP-19 must not be used as a hard candidate filter in a later synthesis model unless the filter is expanded and independently proven complete for the chosen superstructure.

## 3. Single-exchanger thermodynamic constraints

For a counter-current exchanger connecting one hot branch and one cold branch, with constant branch heat-capacity flow rates:

\[
Q_{ij}=C_{H,ij}(T_{H,in}-T_{H,out})
      =C_{C,ij}(T_{C,out}-T_{C,in}), \qquad Q_{ij}\ge 0.
\]

The two terminal temperature differences must satisfy:

\[
T_{H,in}-T_{C,out}\ge \Delta T_{min},
\]
\[
T_{H,out}-T_{C,in}\ge \Delta T_{min}.
\]

These endpoint inequalities are necessary for a counter-current exchanger under the constant-CP, no-phase-change assumptions. A positive shifted-temperature overlap alone does not impose both inequalities for a selected duty.

## 4. Stream splitting and recombination

For a parallel split of a parent stream into branches, define nonnegative split fractions:

\[
\alpha_{ij}\ge 0,\qquad \sum_j\alpha_{ij}=1,
\]
\[
C_{H,ij}=\alpha_{ij}C_{H,i}
\]

(and analogously for cold-stream branches). Each branch duty must close against its own branch CP and inlet/outlet temperatures. Where branches recombine, the mixed outlet temperature must satisfy the enthalpy-weighted mixing balance:

\[
T_{mix}=\frac{\sum_j C_jT_{j,out}}{\sum_j C_j}.
\]

The network model must not silently duplicate a parent stream's full CP across multiple exchangers. A branch split is a partition of the parent heat-capacity flow, not a replication.

## 5. Pinch-zone restrictions

- Above-pinch process matches may connect only above-pinch hot and cold segments.
- Below-pinch process matches may connect only below-pinch hot and cold segments.
- A physical stream crossing the pinch must be represented by separate thermal segments on the two sides; no exchanger may connect those two segments across the pinch.
- Utility placement follows the pinch rules: hot utility above the pinch and cooling utility below the pinch. Any formulation that requires hot utility below or cooling utility above indicates a pinch-rule violation or an inconsistent model boundary.

## 6. Why a simple interval LP is not accepted as EXP-20

Allocating heat independently in identical shifted-temperature bins can conserve local energy but does not, by itself, guarantee:
1. two terminal ΔTmin inequalities for each exchanger;
2. a consistent branch inlet/outlet temperature profile across all duties assigned to that exchanger;
3. non-duplicated CP after stream splitting;
4. physically valid branch recombination;
5. a connected, implementable exchanger topology.

Such an interval model may be used later as a relaxation or upper-bound diagnostic, but its objective value must not be called an achievable HEN heat recovery or a feasible network.

## 7. Minimum model contract for the next implementation

A first executable model must declare its superstructure explicitly and include:
- match/exchanger identity and same-zone eligibility;
- branch split fractions with parent-stream conservation;
- exchanger duty and hot/cold branch outlet temperatures;
- both terminal approach constraints for every selected exchanger;
- parent-stream energy balances and branch mixing balances;
- explicit hot/cold utility residuals with correct pinch-side placement;
- a no-cross-pinch rule enforced structurally, not merely reported after solving;
- solver name/version, tolerances, status, infeasibility diagnostics and complete input hashes.

If the chosen superstructure requires discrete exchanger selection, a mixed-integer formulation or an explicitly enumerated topology is required. If the chosen equations are nonlinear, solver capability and global/local optimality limits must be documented. No solver dependency is to be added until the repository environment and model class are checked.

## 8. Required validation tests before any case run

1. **Single-exchanger analytical case:** recover exact duty and verify both terminal approaches.
2. **Duty conservation:** hot-side duty equals cold-side duty for every exchanger within a declared tolerance.
3. **Parent CP conservation:** split fractions sum to one; branch CP sums to parent CP.
4. **Mixing conservation:** recombined enthalpy equals the sum of branch outlet enthalpies.
5. **Pinch isolation:** deliberately supplied cross-pinch match is rejected.
6. **Terminal-approach failure:** a duty that violates either terminal constraint is rejected.
7. **No-overlap but feasible pair:** ensure the candidate generator/model does not discard a pair solely because shifted ranges do not overlap when a greater-than-ΔTmin match is thermodynamically possible.
8. **Infeasible case:** solver must report infeasible; no forced or fabricated match may be emitted.
9. **Scale and permutation invariance:** consistent unit scaling and input row reordering must not change feasibility or objective beyond tolerance.

## 9. Scope and claim boundary

Even a successful solution of the first declared superstructure would establish feasibility only for that superstructure and its assumptions. It would not establish a globally optimal HEN, industrial constructability, exchanger area, pressure-drop adequacy, fouling performance, control operability, or economic optimality. Those require additional design data and separate studies.

## 10. Decision

**EXP-20 is not complete as a numerical experiment.** This document is a formulation gate. EXP-19 remains a preliminary overlap screen; no duty allocation has been executed. The next step is to select and formally specify a limited, testable exchanger superstructure before implementation.
