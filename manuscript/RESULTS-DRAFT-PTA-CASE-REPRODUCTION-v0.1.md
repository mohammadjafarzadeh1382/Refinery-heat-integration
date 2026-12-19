# Manuscript Results Draft — PTA Case Reproduction and Sensitivity

**Version:** 0.1 (working manuscript text)  
**Prepared:** 2026-12-18  
**Status:** Preliminary results draft; the seven-run interval-level JSON, summary CSV, figure-data CSVs and provenance manifest are committed and hash-checked on `feature/pta-engine-v0.1`. Historical push and pull-request GitHub Actions runs passed on the PTA implementation revision used at that time. Later manuscript-only changes have not been tested by a new hosted run. Independent second-person source-transcription review and publication-quality figure checks remain outstanding.

## 4. Results

### 4.1 Admissible cases and computational coverage

The current PTA runner defines seven executions across three published refinery case lineages: one Shiraz distillation case, five ΔTmin sensitivity runs for the Zawia naphtha reformer, and one Zawiya CDU case. These seven executions do not represent seven independent plants or seven independent datasets. The five Zawia runs reuse one seven-stream source table, while the Zawiya CDU result belongs to one publication lineage whose earlier versions are separately audited.

The archived summary contains all seven declared execution rows. The provenance manifest identifies the source table paths, source references, input SHA-256 values, Git blob identifiers and software artifact hashes. The committed summary reports energy-identity residuals between zero and approximately (3.64\times10^{-12}) kW. These residuals indicate numerical closure of the implemented PTA identity for the archived calculations; they do not establish the accuracy of the source measurements or the completeness of the process boundary.

### 4.2 Shiraz distillation case

The Shiraz case contains seven transcribed streams (five hot and two cold) and was evaluated at the source-reported ΔTmin of 22.3 °C. The PTA returned a total hot process duty of 25,813.089 kW and a total cold process duty of 25,812.816 kW. The corresponding minimum hot utility was 0.000 kW, minimum cold utility was approximately 0.273 kW, and maximum process heat recovery was 25,812.816 kW (Khorshidi et al., 2016).

The difference between the total hot and cold duties is approximately 0.273 kW, which is very small relative to the process duty scale. The near-zero utility result is therefore sensitive to the printed precision and source-duty basis. It should not be interpreted as evidence that the physical refinery section operates with no external heating requirement. Applying each published stream heat-capacity flow rate to the terminal temperatures printed for individual exchangers does not reproduce several exchanger schedule duties. The largest absolute diagnostic residual is 1,156.9 kW on the cold side of E104; H4 hot-side residuals are +224.468 kW on E104 and −224.312 kW on E105 and largely cancel across the two segments. These discrepancies remain unresolved because the paper does not provide sufficient information on flow splitting or exchanger-side stream basis. No source value was altered. Figure 4 visualizes these calculated-minus-reported diagnostics; they are not independent measured errors. The result is a reproduction of the transcribed stream-table calculation, not an independent validation of exchanger-level duties.

### 4.3 Zawia naphtha reformer: ΔTmin sensitivity

The seven-stream Zawia reformer table was evaluated at five declared ΔTmin values (10, 15, 20, 25 and 30 °C). These values form a sensitivity grid; except where independently stated by the source, they are not described as source-optimal design values (Eltnay et al., 2026).

**Table 1.** Zawia reformer PTA utility targets and maximum heat recovery across the declared ΔTmin sensitivity grid. All five runs use the same seven-stream published table; the grid points are not described as source-optimal values unless the source explicitly states so.

| ΔTmin (°C) | QHmin (kW) | QCmin (kW) | Heat recovery (kW) |
|---:|---:|---:|---:|
| 10 | 4,158.104 | 3,640.845 | 4,469.398 |
| 15 | 4,255.414 | 3,738.156 | 4,372.088 |
| 20 | 4,352.725 | 3,835.466 | 4,274.777 |
| 25 | 4,450.035 | 3,932.777 | 4,177.467 |
| 30 | 4,547.346 | 4,030.087 | 4,080.156 |

Across the tested grid, increasing ΔTmin from 10 to 30 °C increased QHmin by approximately 389.242 kW (9.36%) and QCmin by approximately 389.242 kW (10.69%), while reducing maximum process heat recovery by approximately 389.242 kW (8.71%). The monotonic direction is consistent with the expected trade-off between a larger minimum approach temperature and reduced process-to-process heat recovery under the PTA assumptions.

The near-equal absolute changes in hot utility, cold utility and heat recovery follow from the fixed stream duties and the heat-cascade energy identity. They are not three independent effects. The sensitivity is specific to this published stream table and cannot be generalized to other refinery units without further cases and uncertainty analysis.

### 4.4 Zawiya CDU 2026 publication version

The Zawiya CDU case contains nine published streams (six hot and three cold) and was evaluated at the source-reported total annualized cost (TAC) optimum ΔTmin of 20 °C. The PTA returned total hot process duty of 58,683.205 kW, total cold process duty of 71,257.547 kW, QHmin of 23,457.156 kW, QCmin of 10,882.814 kW and maximum heat recovery of 47,800.391 kW (Ali et al., 2026).

The heat-recovery and utility values close the stream-duty identity at the precision recorded in the summary. The source audit separately identifies a small displayed-CP versus enthalpy-change rounding difference in the 2026 table. The 2022 publication reports QHmin = 23,831.5 kW and QCmin = 10,882.8 kW, compared with 23,457.156 and 10,882.814 kW in the matching 2024/2026 lineage. Thus the reported hot-utility target differs by −374.344 kW, while the reported cold-utility target differs by only +0.014 kW. This is a descriptive comparison of published targets, not a controlled sensitivity experiment: the 2022 C-1/C-2 enthalpy changes conflict with that same paper's CP×ΔT values, and the original HINT input is unavailable. The 2022 version is therefore retained as a comparison-only source record; the 2026 table is the canonical input for this PTA run. The 2024 and 2026 tables match at displayed precision and are treated as one data lineage, not independent replications (Rahouma et al., 2022; Rashed et al., 2024; Ali et al., 2026). Figure 5 compares the published utility targets but explicitly does not treat the 2022 target as independently reproduced.

### 4.5 Independent numerical implementation benchmarks

Two educational examples with explicit stream temperatures, heat-capacity flow rates and published utility/pinch targets were added as regression benchmarks. The independent interval-cascade calculations reproduce the NPTEL Tutorial-02 Problem 1 targets (QHmin = 3,025 kW; QCmin = 3,575 kW; shifted pinch = 35 °C) and the Cornell/Towler–Sinnott example targets (QHmin = 2,900 kW; QCmin = 600 kW; shifted pinch = 90 °C). Their corresponding actual hot/cold pinch temperatures also match the published examples (NPTEL, n.d.; Cornell University Process Design, n.d.).

Two further numerical benchmarks were transcribed from Xu et al. (2022). For the modified Tjoe–Linnhoff Case Study 1 (three hot and two cold streams; ΔTmin = 19 °C), the reproduced minimum hot and cold utilities were 12,410.1 and 10,323.3 kW, compared with published targets of 12,410 and 10,323 kW; absolute differences were 0.1 and 0.3 kW, within the ±1 kW tolerance. For Case Study 2 (five hot and one cold stream; ΔTmin = 10 °C), the reproduced values were QHmin = 10,956.8 kW and QCmin = 0 kW, compared with published targets of 10,958 and 0 kW; differences were 1.2 and 0 kW, within the ±2 kW tolerance. Both are cases from the same publication, not independent publications or refinery sites (Xu et al., 2022). The source inputs are rounded published values; these checks validate numerical implementation only, not industrial measurements or plant performance.

These checks support the numerical implementation against known teaching examples. They do not validate the refinery source transcriptions, the refinery process boundaries, the physical accuracy of published data, or model performance under real plant operation.

### 4.6 Reproducibility and software verification status

The verification checkpoint reports 14 passing tests, successful Python compilation, successful validation of all seven result objects against the repository JSON Schema, and a maximum absolute energy-identity residual of approximately (3.64\\times10^{-12}) kW. The seven-run interval-level JSON, seven-row summary CSV, two figure-data CSVs and provenance manifest are committed. The JSON SHA-256 is `9b946291ae3a8e4894acb1e647c786fb6fc8a1efc01e5e3f48c8db0a0e43f4a7`; the summary CSV SHA-256 is `5bd6e1b1ee3fdc04212d43fdd45b7f0125c873edab4b9aecca3417e27163cf7a`.

The interval-level batch JSON `results/pta/CASE-RUNS-2026-12-18.json` is present in the current branch. Its SHA-256 and Git blob SHA-1 match the values recorded in the provenance manifest. A fresh download of the latest successful push-run artifact independently reproduced the same JSON SHA-256 and the same summary CSV SHA-256; the ZIP digest also matched the artifact metadata.

Historical GitHub-hosted Actions runs [50187189655](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50187189655) and [50187197131](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50187197131) passed on the PTA implementation revision used at that time. The push run completed regeneration, schema validation, output commit and artifact upload; the pull-request run passed tests, case reproduction and schema validation, with output commit correctly skipped for the pull-request event. Later manuscript and SVG changes did not trigger a new hosted workflow because of path filters. These historical runs must not be interpreted as CI validation of the current manuscript revision.

### 4.7 Reproducible figure set

Seven editable vector figures are maintained under `manuscript/figures/` and are derived from the committed PTA results, the source-lineage audit and the aligned-curve coordinate checks:

- **Figure 1 — Utility targets:** [`FIGURE-1-ZAWIA-UTILITY-TARGETS.svg`](figures/FIGURE-1-ZAWIA-UTILITY-TARGETS.svg). QHmin and QCmin are plotted against the five ΔTmin sensitivity values for the same Zawia seven-stream input.
- **Figure 2 — Heat recovery:** [`FIGURE-2-ZAWIA-HEAT-RECOVERY.svg`](figures/FIGURE-2-ZAWIA-HEAT-RECOVERY.svg). Maximum process heat recovery is plotted against ΔTmin for the same sensitivity runs.
- **Figure 3 — Evidence lineage:** [`FIGURE-3-EVIDENCE-LINEAGE.svg`](figures/FIGURE-3-EVIDENCE-LINEAGE.svg). The diagram distinguishes the three published refinery case lineages from the seven computational executions and states the raw-Historian/temporal-validation boundary.
- **Figure 4 — Shiraz exchanger-side diagnostic:** [`FIGURE-4-SHIRAZ-EXCHANGER-RESIDUALS.svg`](figures/FIGURE-4-SHIRAZ-EXCHANGER-RESIDUALS.svg). Calculated-minus-reported duties for each exchanger side; the E103 cold-side (+1,028.760 kW) and E104 cold-side (−1,156.900 kW) discrepancies remain unresolved.
- **Figure 5 — Zawiya publication-version targets:** [`FIGURE-5-ZAWIYA-SOURCE-VERSION-TARGETS.svg`](figures/FIGURE-5-ZAWIYA-SOURCE-VERSION-TARGETS.svg). Published 2022 versus 2024/2026 targets; the 2022 values are comparison-only and not reconstructed from a self-consistent source input. The hot- and cold-utility panels use independent vertical scales; interpret the printed values and percentage annotations rather than comparing bar heights across panels.

**Figure 6 — Zawia reformer aligned composite curves:** [`FIGURE-6-ZAWIA-REFORMER-ALIGNED-COMPOSITE-CURVE-2026-12-18.svg`](figures/FIGURE-6-ZAWIA-REFORMER-ALIGNED-COMPOSITE-CURVE-2026-12-18.svg). Shifted-temperature hot/cold composite-curve coordinates at ΔTmin = 25 °C; this is a targeting graphic, not an exchanger-network design.

**Figure 7 — Zawiya CDU aligned composite curves:** [`FIGURE-7-ZAWIYA-CDU-ALIGNED-COMPOSITE-CURVE-2026-12-18.svg`](figures/FIGURE-7-ZAWIYA-CDU-ALIGNED-COMPOSITE-CURVE-2026-12-18.svg). Shifted-temperature hot/cold composite-curve coordinates at ΔTmin = 20 °C; the source is the published 2026 stream table.

The figures are vector SVG drafts. Before submission, review typography, journal column sizing, grayscale legibility, exact caption terminology and consistency with the final manuscript template. They do not add new empirical observations or independent validation.


### 4.8 EXP-12 — source-version and displayed-precision sensitivity

The archived 2022 and 2026 Zawiya CDU stream tables contain identical CP/T inputs for all nine streams at displayed precision. Running the constant-CP PTA at ΔTmin = 20 °C on both tables produced identical targets: QHmin = 23,457.156 kW, QCmin = 10,882.814 kW and heat recovery = 47,800.391 kW. Both energy-identity residuals were zero at reported floating-point precision. This is a CP/T-only arithmetic reconstruction of the 2022 input and not a reproduction of its published QHmin = 23,831.5 kW. The 2022 reported QHmin remains 374.344 kW above the PTA result from the CP/T values printed in its own table. The calculation does not identify the reason for the discrepancy.

The canonical 2026 table was then subjected to 10,000 independent uniform perturbation draws bounded by half the last displayed decimal unit of each temperature and CP field (seed 20261218). The baseline and 2.5th–97.5th percentile ranges were:

**Table 2.** Propagated displayed-precision ranges for the Zawiya CDU at ΔTmin = 20 °C (10,000 independent uniform draws; seed 20261218). The percentiles describe the assumed rounding model only, not confidence intervals or measurement uncertainty.

| Metric | Baseline (kW) | 2.5th percentile (kW) | 97.5th percentile (kW) | Relative percentile width |
|---|---:|---:|---:|---:|
| QHmin | 23,457.156 | 23,217.503 | 23,695.359 | 2.04% |
| QCmin | 10,882.814 | 10,674.217 | 11,093.997 | 3.86% |
| Heat recovery | 47,800.391 | 47,657.578 | 47,943.652 | 0.60% |
| Total hot duty | 58,683.205 | 58,474.329 | 58,890.889 | 0.71% |
| Total cold duty | 71,257.547 | 71,005.721 | 71,504.062 | 0.70% |

The percentile width is calculated relative to each baseline. Under this assumed display-rounding model, the utility targets vary more than the maximum heat-recovery estimate. Integer-displayed temperatures (±0.5 °C under the model) are a major contributor to the propagated spread. These percentiles are not empirical measurement uncertainty, confidence intervals, instrument accuracy or operating variability. They must not be used as probability statements about the refinery's actual performance.

The run used the canonical and historical input SHA-256 values recorded in the JSON output, and all 10,000 samples completed. Full numerical results and exact settings are archived under `results/source-sensitivity/`. This experiment quantifies display-precision sensitivity only; it does not demonstrate economic materiality or explain the historical source discrepancy.



### 4.9 EXP-13 — one-at-a-time printed-resolution sensitivity

The canonical nine-stream Zawiya CDU 2026 input was evaluated at ΔTmin = 20 °C using 27 one-at-a-time input perturbations (CP, supply temperature and target temperature for each of nine streams), with both low and high endpoints evaluated for each field. Thus, 54 perturbed PTA executions were completed in addition to the baseline. Integer-displayed temperatures were perturbed by ±0.5 °C. CP perturbations used half of the last displayed decimal unit separately for each source cell (e.g., H-3 CP 95.13: ±0.005 kW/K; H-1 CP 68.711: ±0.0005 kW/K). No parameter was excluded, and all perturbed streams retained their original hot/cold direction and positive CP. The maximum absolute energy-identity residual across the 54 endpoint calculations was (1.46\times10^{-11}) kW.

The baseline targets were QHmin = 23,457.156 kW, QCmin = 10,882.814 kW and maximum heat recovery = 47,800.391 kW. Total hot and cold process duties were 58,683.205 and 71,257.547 kW, respectively. The largest individual effects for each metric are summarized below; each value is the maximum absolute difference from the unperturbed baseline across the two endpoints.

**Table 3.** Largest one-at-a-time printed-resolution effects on Zawiya CDU PTA outputs. Each value is the maximum absolute endpoint deviation from baseline across 54 perturbation runs; these are not empirical uncertainty estimates.

| Output metric | Most influential input field(s) | Maximum absolute change (kW) |
|---|---|---:|
| QHmin | C-2 supply or target temperature | 119.282 |
| QCmin | H-6 target temperature | 114.798 |
| Heat recovery | C-1 supply temperature | 100.563 |
| Total hot duty | H-6 supply or target temperature | 114.798 |
| Total cold duty | C-2 supply or target temperature | 119.282 |

For comparison, the largest CP-only changes were 0.345 kW for QHmin (H-3), 0.460 kW for QCmin (H-5), 0.345 kW for heat recovery (H-3), 0.695 kW for total hot duty (H-5), and 0.108 kW for total cold duty (C-2). The larger temperature effects are conditional on the source table's integer-degree temperature display and the cell-specific CP display precision (two or three decimal places); they do not establish greater operational uncertainty or normalized physical importance. The detailed signed endpoint effects and per-metric rankings are archived in `results/oat-sensitivity/ZAWIYA-CDU-OAT-DETAIL-2026-12-18.csv`, with the experiment metadata and source hashes in `results/oat-sensitivity/EXP-13-ZAWIYA-CDU-OAT-2026-12-18.json`.

EXP-13 complements EXP-12 by isolating one source field at a time; it does not estimate interactions among simultaneous perturbations. These are deterministic printed-resolution sensitivity results, not empirical measurement uncertainty, confidence intervals, sensor-accuracy estimates, process variability or raw-Historian/independent industrial validation. The case remains a published steady-state stream-table reproduction under constant-CP PTA assumptions.


### 4.10 EXP-14 — primary-source transcription cross-check

A single-reviewer desk audit compared the four archived stream tables used by the three refinery PTA case lineages directly with their primary source PDFs: seven Shiraz rows, seven Zawia catalytic-reformer rows, nine Zawiya CDU 2022 rows and nine Zawiya CDU 2026 rows. No numeric transcription mismatch was identified in the checked stream IDs, classifications, endpoint temperatures, heat-capacity flow rates or source duty/enthalpy fields. The row-level CP×|ΔT| calculations and source-specific discrepancies are recorded in `research-management/EXP-14-PRIMARY-SOURCE-TRANSCRIPTION-CROSSCHECK-2026-12-18.md`.

The source cross-check confirms rather than removes the existing limitations. In the Shiraz case, the paper states that stream heat duties were calculated from operating temperature/flow inputs; they are not independent duty-meter observations. Applying the global stream heat-capacity flow rate to individual exchanger-side terminal intervals still leaves unresolved discrepancies, including the E104 cold-side residual. In the Zawia reformer case, all seven table rows match the source and the row-wise CP×|ΔT| checks remain within printed rounding, but raw operating records are not supplied. In the 2022 Zawiya CDU table, the C-1 and C-2 enthalpy values conflict with the source's own CP×ΔT definition; those values remain preserved and the 2022 target is not claimed as independently reproduced. In the 2026 Zawiya CDU table, the source explicitly identifies the 0.006 and 0.008 kW cold-stream row differences and the 0.014 kW utility-balance residual as consequences of displayed CP rounding; the PTA calculation based on printed CP and temperatures therefore uses a slightly different total cold duty from the source enthalpy-column sum.

The audit also identified a Shiraz bibliographic pagination conflict: the primary PDF's printed pages run 1269–1276, while a WASET bibliographic export lists 1277–1284. The project records the PDF pagination and retains the conflict for final metadata resolution. EXP-14 is a desk audit by one reviewer, not an independent second-person review, independent industrial validation or raw-Historian validation.


### 4.11 EXP-15 — independent algorithmic cross-implementation verification

A separate interval-overlap implementation recomputed the constant-CP PTA without importing the repository engine or reusing its active-stream and cascade routines. It reproduced the three canonical refinery cases and all five Zawia reformer ΔTmin sensitivity executions at displayed precision. For the canonical Shiraz, Zawia reformer at ΔTmin = 25 °C, and Zawiya CDU cases, independently calculated QHmin/QCmin/maximum heat recovery were respectively 0.000/0.273/25,812.816 kW; 4,450.035/3,932.777/4,177.467 kW; and 23,457.156/10,882.814/47,800.391 kW. The complete seven-run comparison, interval counts and residuals are archived in the EXP-15 report.

The independent calculation integrated each stream's overlap with every shifted-temperature interval, accumulated the resulting net enthalpy cascade, and derived the utility targets and heat recovery from the cascade identities. The energy-identity residuals remained at approximately 10⁻¹² kW. The review found no numerical discrepancy in the reviewed engine equations or results within the constant-CP sensible-heat scope.

EXP-15 is an independent computational formulation, not an independent second-person review: both calculation paths use the same archived source transcriptions and modelling assumptions. It does not resolve the Shiraz exchanger-side discrepancy, the Zawiya 2022 source-duty conflict, or the absence of raw timestamped Historian and maintenance-event data. It does not constitute plant validation, exchanger-network design validation or fouling-model validation.

### 4.12 EXP-16 — pinch and heat-cascade verification

Independent reconstruction of the shifted-temperature intervals identified no internal pinch for Shiraz, one pinch for each of the five Zawia reformer sensitivity runs, and one pinch for the Zawiya CDU case. The Zawia reformer pinch pairs were (hot/cold actual temperatures) 210/200, 215/200, 220/200, 225/200 and 230/200 °C for ΔTmin values of 10, 15, 20, 25 and 30 °C, respectively. The Zawiya CDU pair was 126/106 °C at ΔTmin = 20 °C. Each pair satisfies the declared approach-temperature difference. The reformer pinch coincides with the C3 cold-stream supply endpoint after shifting; the CDU pinch coincides with the H-6 hot-stream supply endpoint after shifting.

All 81 interval heat-cascade rows were independently reconstructed from the source CSVs and matched the archived interval records within floating-point precision. Separate hot and cold composite-curve coordinate datasets were generated with independent enthalpy origins. They are not horizontally aligned, so no composite-curve utility-gap reading is claimed. Figure 1 and Figure 2 plotted coordinates match the five-run summary. Their revised versions use zero-based vertical axes to avoid exaggerating the modest changes across the ΔTmin grid.

No internal pinch was identified in the Shiraz transcription; its upper zero-cascade boundary is terminal and is not classified as an internal pinch. This is a mathematical result for the archived stream table, not proof that the physical refinery section lacks a pinch. EXP-16 does not establish measured operating temperatures, exchanger matches, network design, fouling behaviour or field performance.

### 4.13 Horizontally aligned composite curves and utility-gap verification (EXP-17)

The hot and cold composite curves were reconstructed for the Zawia reformer at ΔTmin = 25°C and the Zawiya CDU at ΔTmin = 20°C. Each curve was represented by cumulative enthalpy from its own lower shifted-temperature endpoint. The cold curve was then translated horizontally by QCmin so that the two curves coincide at the internal pinch. This construction reproduces the expected endpoint overhangs: QHmin at the upper end and QCmin at the lower end.

For the Zawia reformer, the shifted pinch is 212.5°C. The hot and cold cumulative enthalpies at the pinch before translation are 6,650.5861 and 2,717.8094 kW, respectively; their difference is QCmin = 3,932.7767 kW. The upper and lower endpoint gaps are 4,450.035 and 3,932.7767 kW, matching the PTA targets.

For the Zawiya CDU, the shifted pinch is 116°C. The corresponding hot and cold enthalpies before translation are 28,599.493 and 17,716.679 kW; their difference is QCmin = 10,882.814 kW. The upper and lower endpoint gaps are 23,457.156 and 10,882.814 kW, matching the PTA targets.

Figures 6 and 7 show the aligned curves; the coordinate and target checks are archived in the EXP-17 CSV outputs. This is an independent coordinate reconstruction from the same published stream tables, not independent validation of those source data. The constant-CP assumption remains, and the figures are energy-targeting graphics rather than a heat-exchanger-network design. Shiraz is not shown as a pinch-aligned curve because it has no internal pinch; its terminal cascade zero is not a valid internal pinch anchor. EXP-17 therefore closes the aligned-curve check only for the two selected internal-pinch cases.


### 4.14 Preliminary pinch-based HEN feasibility screen (EXP-18)

A preliminary above-/below-pinch segmentation was completed for the Zawia reformer (ΔTmin = 25°C; shifted pinch 212.5°C) and Zawiya CDU (ΔTmin = 20°C; shifted pinch 116°C). For both cases, the difference between cold demand and hot supply above the pinch reproduces QHmin; the difference between hot supply and cold demand below the pinch reproduces QCmin.

The aggregate heat-capacity-flow screens also have the expected sign. Above the pinch, total cold CP exceeds hot CP by 21.2944 kW/K for the reformer and 172.790 kW/K for the CDU. Below the pinch, total hot CP exceeds cold CP by 9.1488 and 178.141 kW/K, respectively. These are preliminary necessary-condition checks, not proof of an individually feasible exchanger-match topology.

EXP-18 does not specify exchanger matches, stream splits, exchanger count, area, pressure drop, metallurgy, fouling allowance, control strategy or economics. Detailed network synthesis must still allocate matches interval by interval, close exchanger duties and terminal temperatures, and verify the no-cross-pinch constraint. The archived results are a feasibility screen only, based on the same published steady-state stream tables and constant-CP assumption.

### 4.15 EXP-21 — restricted HEN allocation formulations and solver outcomes

The HEN stage was advanced from candidate-match screening to a sequence of restricted stage-indexed allocation formulations. These experiments were designed to test whether selected pinch-region and branch structures could produce allocations satisfying the declared thermal and conservation constraints. They do not constitute an unrestricted HEN synthesis model.

The exploratory EXP-21D nine-stage model included both pinch regions and contained 180 candidate branch edges in total (90 above-pinch and 90 below-pinch). Its HiGHS run reached the 120 s limit without a primal solution. Later experiments isolated the above-pinch region; the EXP-21L formulation therefore contained 90 candidate branch edges for that region alone. These counts refer to different model scopes and should not be compared as if they described the same candidate set. Subsequent runs increased the time limit to 300 s (EXP-21F), added an active exchanger-stage objective (EXP-21G), and introduced branch-permutation symmetry-breaking constraints (EXP-21H); none returned a primal incumbent. The symmetry-breaking set comprised 14 constraints and passed its toy-network and deterministic-regeneration checks, but did not resolve the CDU model.

A subsequent matrix audit (EXP-21I) characterized the CDU above-pinch MILP as 1,830 variables, including 1,020 continuous and 810 binary variables, with 2,858 constraints and 12,132 nonzero matrix entries (density 0.0023196). Its root LP relaxation was optimal with objective lower bound 15.664909 active matches, while 30 of the 810 relaxed binary variables were fractional. This is an LP-relaxation result only; it is not an integer-feasible network or a physical design.

Mandatory branch-cover cuts were then added in EXP-21J. Fifteen mandatory hot branches were represented by 15 cover cuts, each with six eligible edges. The sum of the branch-wise integer lower bounds was 24, and the root LP objective increased from 15.664909 to 24.000000 active matches. This strengthens the relaxation but does not establish integer feasibility or infeasibility. The combined cover-cut and symmetry-breaking HiGHS experiment (EXP-21K) again reached its 300 s limit without a primal incumbent.

Finally, EXP-21L repeated the CDU above-pinch MILP using an independent SCIP backend (PySCIPOpt 6.3.0 / SCIP 10.0.2), retaining the three-branch parent structure, nine stages, 90 branch-edge candidates, 15 cover cuts and 14 symmetry constraints. SCIP terminated at the 300 s time limit with no primal incumbent. The archived status is **NOT_SOLVED**; objective value, process heat recovery and minimum hot utility for this restricted above-pinch allocation are consequently null. This result is not evidence that the region is physically infeasible.

The lower-pinch CDU formulation in EXP-21E did return a feasible restricted allocation: ten exchanger-stage assignments and 17,716.679 kW of local heat recovery. The reported shifted terminal-gap violation was 0 °C relative to the declared shifted-temperature constraint; maximum branch and parent conservation residuals were 9.09 × 10⁻¹³ and 1.82 × 10⁻¹² kW, respectively. This is a feasible solution to the lower-pinch restricted formulation only. It does not resolve the separate above-pinch model or demonstrate feasibility of a complete CDU network.

The Zawia reformer formulation in EXP-21B/21C was reported feasible under its declared structures. CDU outcomes vary by region and formulation: the lower-pinch case above is feasible, whereas the above-pinch model remains unresolved under the tested formulations and solver limits. These findings must not be collapsed into a single claim that the full CDU HEN is either feasible or infeasible.

**Interpretation.** The experiments establish that restricted formulations can produce a physically checked allocation in some declared regions, while the CDU above-pinch model remains computationally unresolved. The LP lower bound, cut strengthening and alternative solver run provide formulation diagnostics, not a complete network solution. No total CDU heat recovery, total exchanger count, capital cost, retrofit recommendation or plant-ready topology is inferred from the partial lower-pinch solution.

**Reproducibility record.** The latest EXP-21L CI run is [50375143244](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50375143244), which completed successfully for the tests and SCIP diagnostic workflow. The archived EXP-21L report is `research-management/EXP-21L-CDU-ABOVE-PINCH-SCIP-ALTERNATIVE-SOLVER-2026-12-18.md`; the machine-readable result is `results/hen-screening/EXP-21L-CDU-ABOVE-PINCH-SCIP-2026-12-18.json`. A successful CI run verifies the declared software checks and artifact workflow; it does not convert the time-limited optimization into a solved model.

### 4.16 EXP-21N — structural matrix and continuous root-LP audit

EXP-21N intercepted the assembled CDU above-pinch MILP before integer optimization and captured the exact matrix with and without the 15 mandatory branch-cover cuts. The baseline model contains 1,830 variables (810 binary and 1,020 continuous), 2,858 constraint rows and 12,132 nonzero coefficients. Enabling the 15 cover cuts leaves the variable set unchanged and increases the model to 2,873 rows and 12,942 nonzeros. Thus, the cuts add exactly 15 rows and 810 nonzero coefficients; the matrix densities are 0.00231963 and 0.00246158, respectively.

The 60-second continuous relaxation of the strengthened model returned OPTIMAL (HiGHS status 7), with an objective/lower bound of 24.000000 active-match units. The sum of the relaxed activation variables is the same value, but 84 of the 810 activation variables are fractional. This confirms that the optimal LP point is not an integer activation pattern. The output is archived in `results/hen-screening/EXP-21N-CDU-ABOVE-PINCH-STRUCTURAL-LP-AUDIT-2026-12-19.json` and workflow artifact `pta-and-sensitivity-outputs-50508740185`.

EXP-21N does not run the full CDU MILP. It establishes a structural count reconciliation and a continuous-relaxation lower bound only; it does not prove integer feasibility, infeasibility or a physical exchanger network. The separate full above-pinch SCIP run remains **NOT_SOLVED** after 300 seconds without a primal incumbent. N1 (matrix capture/count reconciliation) and N2 (root-LP diagnostic) are complete; controlled symmetry/stage sensitivity and any further full MILP attempt remain open.

## 5. Interpretation and limits

The results demonstrate that a version-controlled constant-(CP) PTA can reproduce declared utility targets from selected published refinery stream tables and quantify how the targets move over a defined ΔTmin grid. They also show why numerical closure must be interpreted alongside evidence lineage: a near-zero residual can coexist with source precision limitations, derived duties, unresolved exchanger-side discrepancies or publication-version conflicts.

The present results do not yet demonstrate that provenance screening changes a final retrofit decision, that a fouling model predicts future refinery performance, or that conclusions generalize across a statistically representative refinery population. Those claims require additional predeclared scenario comparisons, a finalized case-eligibility review, and—if temporal fouling validation is retained—an independently accessible timestamped industrial dataset with tag mapping and maintenance-event records.

## 6. Required analyses before results freeze

1. **Completed:** the seven-run batch JSON, summary CSV, figure-data CSVs and provenance manifest are committed and hash-verified; push and pull-request CI runs passed for the implementation/workflow revision recorded above.
2. **Completed as draft assets:** five SVG figures have been rendered and committed from the archived result/diagnostic data. Final journal sizing, grayscale and typography checks remain.
3. **Completed:** the Zawiya CDU source-version comparison is quantified; 2022 remains comparison-only because its published cold-stream duties conflict with its own CP×ΔT basis.
4. **Partially completed:** EXP-14 cross-checked all four primary-source stream tables and found no numeric transcription mismatch; an independent second-person review of transcriptions, equations, case boundaries and figure labels remains open.
5. **Open but bounded:** retain the Shiraz exchanger-side segment residuals as unresolved unless the source provides flow-split or exchanger-side basis data sufficient to reconcile them.
6. **Open:** verify complete bibliographic metadata, finish the literature-based novelty assessment, and prepare the final journal-specific figures and manuscript template before any submission.
