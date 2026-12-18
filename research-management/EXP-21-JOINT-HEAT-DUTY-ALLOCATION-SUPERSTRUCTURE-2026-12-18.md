# EXP-21 — Joint heat-duty allocation on a pinch-constrained parallel-branch superstructure

**Date:** 2026-12-18  
**Branch:** `feature/pta-engine-v0.1`  
**Status:** COMPLETED; hosted CI run `50276006300` passed, including 31 tests, case execution, deterministic EXP-21 output comparison and artifact upload.  
**Input:** `results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv`  
**Code:** `scripts/solve_joint_heat_duty_allocation.py`

## 1. Scope and declared superstructure

EXP-21 advances from isolated pairwise bounds (EXP-20A) to a joint continuous linear program. For each thermal segment, its parent heat-capacity flow is partitioned among parallel branches. Each branch can serve at most one counter-current exchanger in the enumerated same-pinch-zone match superstructure. A branch with zero allocated duty is a bypass.

This is deliberately a restricted superstructure:
- constant heat-capacity flow (CP), sensible heat only;
- counter-current exchangers;
- parallel splitting, one exchanger per active branch, and enthalpy-conserving recombination;
- continuous match duties and split fractions; no binary exchanger-count or topology-selection variables;
- no series train / intermediate-temperature cascade within a branch;
- no area, pressure drop, hydraulics, control, fouling, cost or constructability model.

A feasible result therefore means feasible **within this declared superstructure and assumptions**, not globally feasible or optimal HEN synthesis.

## 2. Mathematical formulation

For hot segment i and cold segment j, with parent heat-capacity rates C_i and C_j, shifted bounds [H_L,H_U] and [C_L,C_U], and minimum approach ΔTmin, an eligible pair must be in the same pinch zone and have positive terminal headroom:

`G_ij = H_U - C_L > 0`.

For each candidate edge e=(i,j), the LP variables are hot and cold branch fractions `alphaH_e, alphaC_e` and exchanger duty `Q_e`, all nonnegative. For each parent segment, branch fractions sum to one:

`sum_e alphaH_e = 1` for every hot segment, and `sum_e alphaC_e = 1` for every cold segment.

The branch CP rates are `CH_e = alphaH_e * C_i` and `CC_e = alphaC_e * C_j`. Both branch energy availability and both counter-current terminal approaches are imposed linearly:

`Q_e <= CH_e * min(H_U-H_L, G_ij)`

`Q_e <= CC_e * min(C_U-C_L, G_ij)`.

These four bounds are equivalent to:
- hot branch available sensible heat;
- cold branch available sensible heat;
- hot-in / cold-out terminal approach;
- hot-out / cold-in terminal approach.

The terminal outlet temperatures are reconstructed from the solved duty:
`TH_out = TH_in - Q_e/CH_e` and `TC_out = TC_in + Q_e/CC_e`.
The shifted-coordinate headroom embeds ΔTmin, so both actual terminal approaches must be at least ΔTmin.

## 3. Parent-stream energy and recombination

For each segment, the active branch CP fractions plus bypass fraction equal one. The recombined outlet temperature is the CP-weighted mean of active branch outlets and bypass inlet temperature. The parent balance is independently checked:

Hot: `C_parent * (T_in - T_mix) = sum_e Q_e`.

Cold: `C_parent * (T_mix - T_in) = sum_e Q_e`.

The LP is a feasibility formulation: the pinch-side duty equalities fix total process duty, so maximizing total duty would be a constant and misleading objective. The solver output records branch fractions, branch CP rates, branch inlet/outlet temperatures, duty, both terminal approaches, parent CP conservation and parent energy-balance residuals. Infeasible cases also carry explicit local mandatory-segment capacity-deficit diagnostics where such a necessary-condition failure can be established.

## 4. Pinch isolation and utility placement

Candidate edges are generated structurally only between hot and cold segments in the same zone. No above-to-below or below-to-above exchanger variable exists.

Pinch utility rules are enforced as equalities:
- above pinch, each hot segment's available process duty must be fully recovered; the remaining above-pinch cold demand is hot utility;
- below pinch, each cold segment's demand must be fully met by process heat; remaining below-pinch hot duty is cooling utility.

The model cannot silently place hot utility below the pinch or cooling utility above the pinch. An infeasible LP is reported as infeasible for this superstructure; it is not repaired with a fabricated match. A local necessary-capacity diagnostic checks whether each pinch-mandatory segment has enough counterpart capacity among matches whose terminal headroom can accommodate that segment's full temperature span. This diagnostic can prove a local bottleneck when the available counterpart capacity is below the required duty; passing it is not sufficient to prove global feasibility.

## 5. Six implementation gates

1. **Parent stream conservation:** split fractions sum to one; branch CP sums to parent CP, with bypass included.
2. **Joint duty allocation:** every exchanger duty is solved in one LP, and each stream segment's duties share its finite parent CP allocation.
3. **Terminal approaches:** both counter-current terminal inequalities are enforced and rechecked from reconstructed outlet temperatures.
4. **Pinch isolation:** only same-zone pairs are generated; mandatory pinch-side duties enforce correct utility placement.
5. **Recombination:** branch outlets are recombined by CP-weighted enthalpy balance; parent energy residuals are checked.
6. **Feasibility diagnostics and reproducibility:** SciPy `linprog` with HiGHS, explicit solver status, deterministic CSV/JSON outputs, unit tests and hosted CI.

## 6. Interpretation of solver status

- `FEASIBLE_RESTRICTED_SUPERSTRUCTURE`: a joint allocation satisfies the declared continuous parallel-branch superstructure.
- `INFEASIBLE`: no solution exists in this restricted superstructure for the supplied case and constraints. This does **not** prove that no HEN exists; series arrangements, different branch topologies or other exchanger-network structures are outside this model.

A feasible solution is not a claim of global optimality. The LP finds a feasible allocation subject to mandatory pinch-side duty equalities; it does not optimize network topology, exchanger count, area, cost or utility targets. Utility targets are diagnostic consistency checks.

## 7. Validation suite

The tests cover:
- a hand-checkable single exchanger with both terminal approaches;
- a parent hot stream split across two branches and recombined;
- below-pinch cold-demand satisfaction and cooling-utility residual;
- structural rejection of cross-pinch matches;
- explicit reporting of terminal-approach infeasibility;
- a feasible pair with zero shifted overlap (no EXP-19 hard filter);
- input permutation invariance;
- split-fraction, CP and parent-energy residuals.

## 8. Files and outputs

- `scripts/solve_joint_heat_duty_allocation.py`
- `tests/test_joint_heat_duty_allocation.py`
- `results/hen-screening/EXP-21-JOINT-HEAT-DUTY-ALLOCATION-SUMMARY-2026-12-18.csv`
- `results/hen-screening/EXP-21-JOINT-HEAT-DUTY-ALLOCATION-MATCHES-2026-12-18.csv`
- `results/hen-screening/EXP-21-PARENT-STREAM-BALANCES-2026-12-18.csv`
- `results/hen-screening/EXP-21-JOINT-HEAT-DUTY-ALLOCATION-2026-12-18.json`

The solver dependency is declared in `requirements-dev.txt` as SciPy; the LP backend is HiGHS.

## 9. Claim boundary and next model extension

EXP-21 does not model discrete topology selection, multiple exchangers in series on a branch, intermediate branch mixing between exchangers, exchanger area/UA, pressure drop, hydraulics, operability, fouling, economics or independent plant validation. A case reported infeasible must be revisited with a richer superstructure before drawing a plant-level conclusion. A case reported feasible is only a thermodynamic allocation proof under the stated assumptions.


## 10. First hosted case results (18 December 2026)

The first hosted execution completed the model run and uploaded all four EXP-21 outputs. Results:

| Case | Candidate edges | Active matches | Result | Process heat recovery (kW) | Hot utility above pinch (kW) | Cooling utility below pinch (kW) |
|---|---:|---:|---|---:|---:|---:|
| Zawia reformer 2026 | 10 | 4 | FEASIBLE_RESTRICTED_SUPERSTRUCTURE | 4,177.4669 | 4,450.0350 | 3,932.7767 |
| Zawiya CDU 2026 | 20 | — | INFEASIBLE in this superstructure | — | — | — |

For the Zawia reformer solution, maximum terminal-approach violation is 0 °C, split-fraction residual is 0, and maximum parent energy-balance residual is 4.55×10⁻¹³ kW. The calculated utility residuals agree with the corresponding EXP-18 pinch-side energy deficits; this is an internal consistency check, not independent industrial validation.

For the Zawiya CDU, the necessary full-span counterpart-capacity diagnostic identifies three above-pinch hot segments whose only full-span terminal-compatible sink in this superstructure is C-1:above, with 2,011.260 kW of available capacity:
- H-1:above requires 13,261.223 kW; local deficit 11,249.963 kW.
- H-2:above requires 4,703.684 kW; local deficit 2,692.424 kW.
- H-4:above requires 3,614.205 kW; local deficit 1,602.945 kW.

These are sufficient local bottleneck certificates for the declared one-exchanger-per-parallel-branch structure. They do not prove that the CDU has no feasible HEN. A richer series / staged-exchanger superstructure may overcome these limitations and is a distinct next experiment.

The first hosted model/test/artifact run passed compilation, all then-current unit tests, EXP-19, EXP-20A, EXP-21 execution, EXP-12, EXP-13 and PTA schema validation. Its automated branch-push step failed because concurrently regenerated outputs caused a Git rebase conflict; the artifact upload itself succeeded. The workflow was then changed to verify committed EXP-21 outputs deterministically and avoid concurrent automated pushes. Final completion requires the follow-up workflow run to pass that deterministic comparison.
