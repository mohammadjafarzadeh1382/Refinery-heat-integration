# Discussion Draft — Evidence-Aware Refinery Heat Integration

**Version:** 0.1  
**Prepared:** 2026-12-19  
**Status:** Working draft; requires author approval, exact source-page verification and independent technical review.  
**Scope:** Interpretation of the archived PTA, source-audit, sensitivity and restricted HEN-screening results.

## 5. Discussion

### 5.1 Reproducible targeting is not equivalent to industrial validation

The results show that a constant-heat-capacity Problem Table Algorithm can be implemented as a reproducible computational workflow and applied consistently to selected published refinery stream tables. The canonical Shiraz, Zawia reformer and Zawiya CDU calculations were independently recomputed using a separate interval-overlap implementation, with utility targets and heat-recovery values agreeing at the displayed precision and energy-identity residuals on the order of 10⁻¹² kW (EXP-15). The independent pinch reconstruction and interval-cascade checks provide further evidence that the implementation is internally consistent for the archived inputs (EXP-16). These checks are important because they reduce the likelihood that the reported targets arise from a coding error specific to one implementation.

However, both computational paths use the same archived source transcriptions, case definitions and constant-CP assumptions. Their agreement therefore supports algorithmic reproducibility, not independent confirmation that the source tables represent measured plant operation. The distinction is especially important in refinery studies, where published stream tables can contain rounded values, derived duties, incomplete stream-side definitions or inherited values from earlier publications. The study's strongest defensible claim is consequently that the stated calculations can be reproduced from the stated published inputs under the declared assumptions. It cannot claim that the resulting targets have been validated against independent refinery historian measurements.

This boundary is consistent with the broader distinction between heat-integration targeting and network synthesis. Pinch targets identify thermodynamic utility requirements under a specified stream representation, whereas a feasible exchanger network requires additional decisions about matches, stream splitting, stage structure and equipment constraints. Structural optimization of heat-recovery networks has long treated network configuration as a separate synthesis problem (Papoulias and Grossmann, 1983). More recent work has extended pinch super-targeting to account for stream splitting and mixing before network design (Ulyev et al., 2023). The present workflow adopts that separation explicitly rather than interpreting a PTA result as a completed network.

### 5.2 Source lineage and internal arithmetic consistency affect case interpretation

The three refinery case lineages do not provide three equally clean or independent evidence records. The Shiraz case has a near-zero calculated hot-utility target in the archived transcription, but the exchanger-side audit retains a 1,156.9 kW discrepancy for the E104 cold side. This quantity is a calculated-minus-reported diagnostic under the available transcription; it is not an independently measured error. Without the missing flow-split or exchanger-side basis, the discrepancy cannot be reconciled by assuming an undocumented allocation. The case remains useful for PTA reproduction and source-quality analysis, but its exchanger schedule should not be used as if every side duty had been independently verified.

The Zawia reformer case exhibits close arithmetic consistency between the reported stream data and the constant-CP calculation. Its maximum reported duty-consistency residual is approximately 0.00753% under the audited basis. This supports internal consistency of the tabulated case, but it does not establish independent measurement accuracy or operational representativeness. The distinction between an internally consistent published case and an independently validated plant dataset must therefore remain explicit.

The Zawiya CDU literature requires a further lineage qualification. The 2022, 2024 and 2026 publications describe the same refinery unit and should not be counted as three independent refinery replications. The 2024 and 2026 stream tables agree at displayed precision, whereas the 2022 source contains two material cold-stream enthalpy conflicts in C-1 and C-2: the source-reported magnitudes differ from CP×|ΔT| by +2,011.296 and −2,385.592 kW, respectively (calculated minus source). Using the printed CP and temperature values as PTA inputs gives QHmin = 23,457.156 kW and QCmin = 10,882.814 kW. Relative to these reconstructed values, the 2022 paper's reported QHmin of 23,831.5 kW is 374.344 kW higher, while its reported QCmin of 10,882.8 kW is 0.014 kW lower. The 2026 stream table is therefore used as the canonical input for the principal calculation, with the earlier version retained as a comparison-only source record rather than silently averaged or substituted. This is a practical example of why source version and case lineage are part of the numerical evidence, not merely bibliographic metadata.

Taken together, these cases indicate that automated arithmetic checks and provenance records can reveal where a result is reproducible but its source basis remains qualified. A low residual is useful evidence of calculation closure; it is not a general certificate of data quality. Conversely, a source discrepancy should not be hidden by choosing whichever value produces the most convenient target. The appropriate response is to preserve the conflicting values, identify the affected calculation, and narrow the claim.

### 5.3 Displayed-precision sensitivity should not be interpreted as process uncertainty

The displayed-precision perturbation experiment (EXP-12) sampled 10,000 seeded perturbations consistent with the reported decimal resolution of the canonical CDU stream table. The resulting P2.5–P97.5 ranges were 2.04% for minimum hot utility, 3.86% for minimum cold utility and 0.60% for heat recovery. These ranges quantify sensitivity to the chosen representation of printed values. They are not confidence intervals, sensor-accuracy intervals, estimates of process variability or empirical uncertainty distributions.

The one-at-a-time parameter experiment (EXP-13) further identified which reported stream quantities most strongly influence each target within the tested perturbation design. The largest QHmin response was associated with the C-2 supply/target temperature perturbations (119.282 kW); the largest QCmin response was associated with the H-6 target-temperature perturbation (114.798 kW); and the largest heat-recovery response was associated with the C-1 supply-temperature perturbation (100.563 kW). The maximum energy-identity residual across the perturbations was 1.46 × 10⁻¹¹ kW, indicating numerical closure of the implemented calculations over the tested input changes.

These findings are useful for prioritizing source-data review: parameters with larger target sensitivity deserve particular attention when checking transcription, unit conventions and source precision. They do not identify which input is actually uncertain in the operating plant, because the perturbation magnitudes are based on displayed precision rather than instrument calibration or operating records. A future empirical uncertainty analysis would require sensor accuracy specifications, calibration histories, timestamped process data, covariance or dependence information where relevant, and a declared uncertainty-propagation model. It should not be conflated with EXP-12 or EXP-13.

### 5.4 The HEN experiments expose the boundary between targeting and restricted network feasibility

The HEN experiments provide a more qualified result than the PTA calculations. Preliminary pinch-region screens and candidate-match diagnostics establish useful necessary conditions and identify potential matches, but they do not prove that a complete exchanger topology exists. Candidate exchanger duties also cannot be summed indiscriminately where multiple candidates share a parent stream, because this can double-count the same thermal capacity. The subsequent stage-indexed models were therefore treated as explicit restricted formulations with declared branch, stage and terminal-approach constraints.

Within these restrictions, the Zawia reformer formulations reported feasible allocations, and the CDU lower-pinch model produced a feasible local allocation with ten exchanger-stage assignments and 17,716.679 kW of local heat recovery. The reported shifted terminal-gap violation was zero, and the maximum branch and parent conservation residuals were 9.09 × 10⁻¹³ and 1.82 × 10⁻¹² kW, respectively. This is meaningful evidence that the particular lower-pinch formulation can produce an allocation satisfying its declared thermal and conservation checks. It is not evidence that the complete CDU network has been synthesized, because the above-pinch region remains a separate unresolved problem and the current formulation does not represent every equipment, hydraulic, control or retrofit constraint.

The CDU above-pinch model remained unresolved through a sequence of computational diagnostics. Extending the HiGHS time limit, changing the active-stage objective, adding branch-permutation symmetry-breaking constraints, auditing the matrix, strengthening the root relaxation with mandatory branch-cover cuts, and switching to the SCIP backend did not produce a primal incumbent within the declared time limits. The matrix audit found 1,830 variables, including 810 binary and 1,020 continuous variables. EXP-21N reconciled 2,858 baseline rows and 12,132 nonzeros against 2,873 rows and 12,942 nonzeros after adding 15 cover cuts. The root LP relaxation supplied a lower bound, and the cover cuts raised its objective from 15.664909 to 24 active matches. The strengthened LP optimum still contains 84 fractional activation variables. These are useful formulation diagnostics: they show that the relaxation can be strengthened and characterize the size and structure of the mathematical problem. They do not supply an integer-feasible network.

Most importantly, the SCIP run terminated at its 300 s time limit without a primal incumbent. The correct status is **NOT_SOLVED**. A time-limit termination without an incumbent is not an infeasibility proof, and the root LP relaxation is not a physical network. The inability of the tested solvers to find an incumbent may reflect formulation size, symmetry, branching difficulty, weak bounds or other computational characteristics; the present results do not isolate one definitive cause. It would therefore be incorrect to infer that no physically feasible CDU above-pinch network exists.

The contrast between the feasible lower-pinch subproblem and unresolved above-pinch subproblem also cautions against reporting one aggregate CDU HEN status. A complete design claim would require compatible solutions across the relevant pinch regions, consistent integration at the pinch boundary, parent-stream duty conservation, and equipment-level checks. The present partial allocation cannot support total CDU heat recovery, total exchanger count, capital cost, retrofit savings or a plant-ready topology.

### 5.5 Relationship to fouling monitoring and data-driven refinery studies

The literature already includes dynamic refinery preheat-train modelling and optimization under fouling (Lozano-Santamaria and Macchietto, 2022), closed-loop cleaning scheduling (Lozano Santamaria and Macchietto, 2020), constrained state estimation for an actual crude-distillation HEN (Apio et al., 2023), data-driven crude-oil exchanger fouling modelling (Dologlu et al., 2023; Mei et al., 2023), and neural-network or gradient-boosting fouling detection (Ujević Andrijić and Rimac, 2025). Network-level thermal and hydraulic monitoring (Patil et al., 2022, 2023), measurement-aided cleaning scheduling for a real-life 26-exchanger refinery CDU network (Trafczynski et al., 2023), real-time refinery HEN leak detection (Mohammed and Bin Shams, 2025), and deposition/removal-informed temporal estimation (Ren et al., 2025, 2026) have also been reported. Japanese refinery data studies also require lineage controls: Kansha et al. (2022) describe four provider refineries and 31 data sets, while Mei et al. (2023) shares core authors with that study; Fukumoto et al. (2025) reuse the Tehran case of Bayat et al. (2012) and report a separate anonymized Japanese case. These publications cannot be counted as independent sites without resolving the overlaps. Stream-splitting-aware pinch super-targeting is likewise established prior art (Ulyev et al., 2023). The present study therefore does not claim novelty for fouling monitoring, cleaning scheduling, real-time HEN monitoring, stream splitting or super-targeting.

These studies also show why data access and lineage must be assessed separately from publication counts. The Rijeka literature describes a 61,170-observation five-minute exchanger series whose raw data are available on request, while the 2025 refinery leak-monitoring study also restricts its data to reasonable requests rather than public download (Ujević Andrijić and Rimac, 2025; Mohammed and Bin Shams, 2025). The Lozano refinery case provides 1,240 days of daily-average inlet measurements, but the 2020 and 2022 papers describe one shared industrial lineage and use model-generated trajectories for parts of their analysis. These records are valuable prior art, but they do not constitute raw Historian datasets available for this project's independent temporal validation.

The contribution is narrower: reproducible targeting from published refinery stream tables, explicit source-version and case-lineage controls, bounded source-precision sensitivity, restricted HEN formulation diagnostics, and transparent qualification of what the evidence can support. Extended source-by-source prior-art and dataset-lineage findings are retained in the [Supplementary Material](SUPPLEMENTARY-MATERIAL-EXTENDED-PRIOR-ART-AND-DATASET-LINEAGE-v0.1.md).

### 5.6 Implications for reproducible process-integration research

A reproducible process-integration result requires more than a numerical target and a low residual. It requires the exact source version, stream definitions, units, data transformations, computational assumptions and output artifacts to be traceable. Where a published case contains derived duties or incomplete exchanger-side information, the calculation should preserve that provenance rather than silently promoting derived values to measurements. The present workflow makes these distinctions explicit and provides a repeatable baseline for later studies that obtain richer process records.

### 5.7 Limitations and next research steps

The principal limitation is the absence of a permitted raw refinery Historian export with verified tag definitions, units, timestamps and maintenance-event chronology. The current case set is based primarily on published steady-state tables and cannot support temporal fouling prediction, chronological holdout evaluation or independent industrial validation. The HEN optimization is also incomplete: the CDU above-pinch MILP remains NOT_SOLVED, and the feasible lower-pinch allocation is local to a restricted fixed-split formulation. Further work requires independent review of source transcriptions, a justified above-pinch formulation reduction, and lawful acquisition and QA of time-aligned plant data.

### 5.8 Rijeka refinery lineage and data-access boundary

The 2022 Rijeka study, the 2025-issue neural-monitoring article (published online in 2024), and the 2025 Sensors study are treated as one site lineage, not independent refinery datasets. The Sensors study reports 61,170 five-minute observations for one exchanger, but the underlying data are available on request rather than as an open download; the project has not acquired those records (Ujević Andrijić et al., 2022; Rimac and Ujević Andrijić, 2025; Ujević Andrijić and Rimac, 2025). The detailed lineage and channel limitations are documented in the Supplementary Material.

### 5.9 Lozano refinery case: measured inputs and model-generated trajectories

The 2020 and 2022 Lozano-Santamaria/Macchietto papers describe one refinery hot-end case with 1,240 days of daily-average inlet-stream flow and temperature measurements. Model-generated outlet trajectories and the 37-exchanger/eight-network comparison are not raw historian observations; the papers are not counted as independent refinery replications (Lozano-Santamaria and Macchietto, 2020, 2022).

### 5.10 Preem and Swedish refinery inventories

The Preem 2013/2014 reports provide source-qualified inventory methods and selected ICR 810/MHC 240 stream tables, but the complete workbook is not publicly available in the reviewed sources (Andersson et al., 2013; Åsblad et al., 2014). The separate Swedish 2020 paper reports 212 streams and aggregate duties without a complete public row-level table; the reviewed evidence does not establish that it is Preem Lysekil (Svensson et al., 2020).

### 5.11 Preem HCU reconciliation case

The 2015 Chalmers thesis publishes an HCU appendix with 19 stream records and a separate set of 32 temperature variables/bounds. It supports a bounded steady-state reconciliation example, not a timestamped historian dataset or independent field validation (Murcia Mayo, 2015).

### 5.12 SOPC Suez ADU and confidential stream data

The SOPC Suez ADU paper identifies actual industrial source data and refers to supplementary stream tables, but its data-availability statement classifies the underlying data as confidential. The manuscript therefore uses published aggregate targets only and does not claim possession of the stream-level dataset (Abo-mousa et al., 2023). The separate 2021 “Middle East Petroleum Refinery” CDU case is not proven to be SOPC and is retained as a distinct unresolved lineage (Hussein et al., 2021).

### 5.13 Egyptian CDU and delayed-coker literature cases

The unnamed Egyptian delayed-coker case (29 exchanger units and approximately 36 process streams) and the separate Egyptian 100,000 bbl/day CDU simulation remain distinct literature lineages. Their published retrofit and energy-reduction outcomes are model results, not raw historian records or independent validation data for this project (Alazmi et al., 2024; Gadalla et al., 2015).

### 5.14 Composite delayed-coker benchmark

The 2012 NRCan/CanmetENERGY delayed-coker example is explicitly an amalgamation of four existing units and identical to none. Its exchanger/service tables are suitable for deterministic source-transcription and Pinch regression checks, not as a single-refinery dataset or raw Historian cohort (Natural Resources Canada and CanmetENERGY, 2012).

## Discussion claim-control checklist

- [ ] Verify each numerical value against its committed JSON/CSV result and source report.
- [ ] Verify every literature statement against the exact cited source passage, not only its abstract or metadata.
- [x] Confirm the Shiraz E103/E104 cold-side residual signs and values against the archived diagnostic figure/source audit.
- [x] Confirm the Zawiya 2022 C-1/C-2 enthalpy conflict and version-lineage wording against the source comparison.
- [x] Confirm EXP-12 percentiles and EXP-13 sensitivity values against their machine-readable outputs.
- [x] Confirm EXP-21E lower-pinch allocation and residuals against the raw JSON artifact.
- [x] Keep EXP-21L above-pinch status as NOT_SOLVED; do not describe it as infeasible.
- [x] Do not state that the Rijeka request was sent or that raw data were acquired.
- [ ] Obtain independent technical review of the model equations, stream segmentation and HEN formulation.
- [x] Revise this discussion after the above-pinch formulation decision; the current result remains NOT_SOLVED.
