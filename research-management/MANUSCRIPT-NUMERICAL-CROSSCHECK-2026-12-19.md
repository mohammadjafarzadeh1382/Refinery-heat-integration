# Manuscript numerical cross-check — 2026-12-19

**Scope:** Compare numerical statements in the assembled master manuscript v0.2 against the committed machine-readable outputs on `feature/pta-engine-v0.1`.  
**Result:** The checks below found no discrepancy in the selected values. This is a source/output-to-text consistency audit, not an independent reimplementation of every experiment or a second-person scientific review.

## 1. PTA case summary

Source: `results/pta/CASE-SUMMARY-2026-12-18.csv` and `results/pta/CASE-RUNS-2026-12-18.json`.

| Case | ΔTmin | Streams | QHmin (kW) | QCmin (kW) | Heat recovery (kW) | Text check |
|---|---:|---:|---:|---:|---:|---|
| Shiraz distillation 2016 | 22.3°C | 7 | 0.000 | 0.273 | 25,812.816 | Match |
| Zawia reformer 2026 | 10°C | 7 | 4,158.104 | 3,640.845 | 4,469.398 | Match |
| Zawia reformer 2026 | 15°C | 7 | 4,255.414 | 3,738.156 | 4,372.088 | Match |
| Zawia reformer 2026 | 20°C | 7 | 4,352.725 | 3,835.466 | 4,274.777 | Match |
| Zawia reformer 2026 | 25°C | 7 | 4,450.035 | 3,932.777 | 4,177.467 | Match |
| Zawia reformer 2026 | 30°C | 7 | 4,547.346 | 4,030.087 | 4,080.156 | Match |
| Zawiya CDU 2026 | 20°C | 9 | 23,457.156 | 10,882.814 | 47,800.391 | Match |

The largest energy-identity residual in the summary is approximately (3.64\times10^{-12}) kW. This is arithmetic closure within the implementation/input representation, not independent sensor or plant validation.

## 2. EXP-12 — displayed-precision Monte Carlo

Source: `results/source-sensitivity/EXP-12-ZAWIYA-CDU-DISPLAY-PRECISION-2026-12-18.json`.

- 10,000 independent uniform perturbation samples; seed 20261218.
- The 2022 and 2026 CP/T tables are identical at displayed precision and give identical arithmetic PTA outputs: QHmin 23,457.156 kW, QCmin 10,882.814 kW and heat recovery 47,800.391 kW.
- The 2022 paper's reported QHmin remains 23,831.5 kW; its difference from the CP/T-only reconstruction is +374.344 kW. The reconstruction is not a reproduction of the published 2022 target.
- Manuscript percentile values match the JSON after rounding:

| Metric | Baseline | 2.5th percentile | 97.5th percentile | Relative percentile width |
|---|---:|---:|---:|---:|
| QHmin (kW) | 23,457.156 | 23,217.503 | 23,695.359 | 2.04% |
| QCmin (kW) | 10,882.814 | 10,674.217 | 11,093.997 | 3.86% |
| Heat recovery (kW) | 47,800.391 | 47,657.578 | 47,943.652 | 0.60% |
| Total hot duty (kW) | 58,683.205 | 58,474.329 | 58,890.889 | 0.71% |
| Total cold duty (kW) | 71,257.547 | 71,005.721 | 71,504.062 | 0.70% |

These are outputs of an assumed displayed-digit rounding model, not measurement uncertainty, confidence intervals, sensor accuracy or operating variability.

## 3. EXP-13 — one-at-a-time printed-resolution sensitivity

Source: `results/oat-sensitivity/EXP-13-ZAWIYA-CDU-OAT-2026-12-18.json` and `ZAWIYA-CDU-OAT-DETAIL-2026-12-18.csv`.

- 27 input parameters (CP, supply temperature and target temperature for nine streams), two endpoints each: 54 perturbation executions.
- Maximum absolute endpoint effects match the manuscript:

| Output metric | Most influential field(s) | Maximum absolute change (kW) |
|---|---|---:|
| QHmin | C-2 supply or target temperature | 119.282 |
| QCmin | H-6 target temperature | 114.798 |
| Heat recovery | C-1 supply temperature | 100.563 |
| Total hot duty | H-6 supply or target temperature | 114.798 |
| Total cold duty | C-2 supply or target temperature | 119.282 |

- Largest CP-only effects also match: 0.345 kW (QHmin, H-3), 0.460 kW (QCmin, H-5), 0.345 kW (heat recovery, H-3), 0.695 kW (total hot duty, H-5), and 0.108 kW (total cold duty, C-2).
- Maximum absolute energy-identity residual across the 54 endpoints: approximately (1.46\times10^{-11}) kW.

These are deterministic printed-resolution effects, not empirical uncertainty or parameter interactions.

## 4. EXP-17 — aligned composite curves

Source: `results/composite-curves/EXP-17-ALIGNED-COMPOSITE-CURVE-SUMMARY-2026-12-18.csv`.

| Case | ΔTmin | Shifted pinch (°C) | QHmin (kW) | QCmin (kW) | Upper gap (kW) | Lower gap (kW) |
|---|---:|---:|---:|---:|---:|---:|
| Zawia reformer | 25°C | 212.5 | 4,450.035 | 3,932.777 | 4,450.035 | 3,932.777 |
| Zawiya CDU | 20°C | 116.0 | 23,457.156 | 10,882.814 | 23,457.156 | 10,882.814 |

Both endpoint-gap residuals are zero in the archived summary. The curves are reconstructed from the same published stream tables and confirm the targeting geometry; they do not independently validate the source data.

## 5. HEN optimization status

Source files:
- `results/hen-screening/EXP-21E-CDU-PINCH-ZONE-2026-12-18.json`
- `results/hen-screening/EXP-21L-CDU-ABOVE-PINCH-SCIP-2026-12-18.json`
- `results/hen-screening/EXP-21N-CDU-ABOVE-PINCH-STRUCTURAL-LP-AUDIT-2026-12-19.json`

| Experiment | Verified result | Permitted claim |
|---|---|---|
| EXP-21E below pinch | FEASIBLE; 10 active matches; 17,716.679 kW local recovery; terminal violation 0°C; branch residual 9.09e-13 kW; parent residual 1.82e-12 kW | Feasible only for the declared fixed-equal-split, nine-stage below-pinch subproblem |
| EXP-21E above pinch | NOT_SOLVED at 120 s; no primal incumbent | No feasibility or infeasibility claim |
| EXP-21L above pinch | SCIP 10.0.2 / PySCIPOpt 6.3.0; 300 s; no primal solution; objective null; NOT_SOLVED | Backend/time-limit diagnostic only |
| EXP-21N root LP | OPTIMAL continuous relaxation; lower bound 24.000000; 84 fractional activation variables; 1,830 variables, 2,873 strengthened rows, 12,942 nonzeros | LP relaxation/structural diagnostic only; not an integer-feasible network |

The separate above-pinch MILP remains NOT_SOLVED. EXP-21N does not prove integer feasibility or infeasibility. No full CDU HEN, total CDU network recovery or plant-ready topology is established.

The 180 candidate edges reported for exploratory EXP-21D refer to the full two-pinch-region nine-stage model (90 above-pinch plus 90 below-pinch). The later EXP-21L SCIP experiment isolates the above-pinch region and therefore contains 90 candidate edges. The counts describe different model scopes, not a reduction within an otherwise identical candidate set.

## 6. Source-table and independent-review boundaries

EXP-14 checked four primary-source tables (7 Shiraz + 7 reformer + 9 Zawiya 2022 + 9 Zawiya 2026 rows): no numeric transcription mismatch was found in the checked fields. This was a single-reviewer desk audit. It confirmed, rather than removed, the unresolved Shiraz exchanger-side residuals, the Zawiya 2022 C-1/C-2 source enthalpy conflicts and the small 2026 displayed-CP rounding differences.


## 7. Xu et al. (2022) literature HEN benchmarks

Primary source: Xu, K., Qin, K., Wu, H. and Smith, R. (2022), *A Novel Step-by-Step Automated Heat Exchanger Network Retrofit Methodology Considering Different Heat Transfer Equipment*, *Processes*, 10(8), 1459, DOI: 10.3390/pr10081459. Publisher full text and stream tables 2 and 4 were checked. Table 2 identifies Case Study 1 as a Tjoe–Linnhoff case later modified by Li and Chang; Table 4 identifies Case Study 2 as the simplified crude-oil preheat train attributed to Akpomiemie and Smith.

| Case | Streams | ΔTmin | Published QHmin / QCmin (kW) | Reproduced QHmin / QCmin (kW) | Absolute differences (kW) | CI |
|---|---:|---:|---:|---:|---:|---|
| Modified Tjoe–Linnhoff, Case Study 1 | 3 hot + 2 cold | 19°C | 12,410 / 10,323 | 12,410.1 / 10,323.3 | 0.1 / 0.3 | Run 50527925587, PASS |
| Simplified crude-oil preheat train, Case Study 2 | 5 hot + 1 cold | 10°C | 10,958 / 0 | 10,956.8 / 0 | 1.2 / 0 | Run 50528173941, PASS |

Case 1 tolerance was ±1.0 kW and Case 2 tolerance ±2.0 kW. Case 2 energy-identity residual was approximately −3.64 × 10⁻¹² kW. The two test cases are from the same publication and are not independent publications or refinery sites. Inputs and targets are rounded published values. These checks are external numerical implementation benchmarks only; they are not raw Historian validation, sensor validation, or plant performance validation. Reports and artifacts: `research-management/EXTERNAL-HEN-BENCHMARK-VALIDATION-v1.md`, `research-management/EXTERNAL-HEN-BENCHMARK-CASE2-VALIDATION-v1.md`; artifact IDs `17325667435` and `17326075870`.

## 8. Disposition

- Selected numerical statements in the master were checked against their committed output files and match at the manuscript's displayed precision.
- The report does not certify every numerical statement in the 13,209-word main manuscript; the remaining source-page and sentence-level audit is still required.
- The manuscript must retain the distinction between source-reported, transcribed, source-calculated and project-calculated values.
- No raw timestamped refinery Historian cohort, independent industrial validation, temporal fouling validation or complete CDU HEN is claimed.

## 8. Seven-figure textual and numeric cross-check — 2026-12-20

All seven committed SVG files were fetched from the active branch and their embedded text labels were compared with the relevant archived CSV summaries and manuscript claims. This is a source/text-label check; it is **not** a rendered visual, grayscale, typography or print-size inspection.

| Figure | Checks performed | Result | Remaining limitation |
|---|---|---|---|
| Figure 1 — Zawia utility targets | Five ΔTmin points (10, 15, 20, 25, 30°C); QHmin labels 4,158.1; 4,255.4; 4,352.7; 4,450.0; 4,547.3 kW. Compared with `FIGURE-DATA-ZAWIA-REFORMER-DTMIN-SENSITIVITY-2026-12-18.csv`. | Text labels match the archived sensitivity output to displayed precision; zero-based vertical axis is explicit. | Rendered readability and final journal column sizing remain unchecked. |
| Figure 2 — Zawia heat recovery | Five recovery labels 4,469.4; 4,372.1; 4,274.8; 4,177.5; 4,080.2 kW. Same source CSV. | Match to displayed precision; zero-based vertical axis is explicit. | Rendered readability and final journal column sizing remain unchecked. |
| Figure 3 — evidence lineage | Three source lineages; 7 total PTA executions; Shiraz 1, Zawia 5, Zawiya 1; historical PTA baseline 14 tests; additional checks 2 teaching + 2 HEN benchmarks; explicit no-Historian/no-independent-sensor-validation boundary. | Labels are internally consistent with the manuscript and current status; historical 14-test count is distinguished from later additional checks. | The two HEN benchmarks are from one Xu et al. (2022) publication; the figure says benchmark cases, not independent sources. |
| Figure 4 — Shiraz exchanger residuals | All six exchanger labels and hot/cold residuals were read from SVG text. E103 cold +1,028.760 kW; E104 cold −1,156.900 kW; diagnostic subtitle states calculated residual, not measured error. | Values and claim boundary match the numerical cross-check report. | Residuals remain unresolved source-basis diagnostics, not measured exchanger errors. |
| Figure 5 — Zawiya source versions | 2022 QHmin 23,831.5 vs 2024/2026 23,457.156 kW; QCmin 10,882.8 vs 10,882.814 kW; comparison-only wording and separate panel scales. | Values match `FIGURE-DATA-ZAWIYA-CDU-SOURCE-VERSION-COMPARISON-2026-12-18.csv`; caveat is explicit. | Different vertical scales mean bar heights must not be compared across panels; labels govern. |
| Figure 6 — Zawia aligned composite curve | ΔTmin 25°C; pinch 212.5°C; QHmin 4,450.035 kW; QCmin 3,932.7767 kW. | Matches `EXP-17-ALIGNED-COMPOSITE-CURVE-SUMMARY-2026-12-18.csv`; top and bottom gap residuals are zero. | Rendered curve geometry and print legibility still require visual inspection. |
| Figure 7 — Zawiya CDU aligned composite curve | ΔTmin 20°C; pinch 116°C; QHmin 23,457.156 kW; QCmin 10,882.814 kW. | Matches EXP-17 summary; top and bottom gap residuals are zero. | Rendered curve geometry and print legibility still require visual inspection. |

### Cross-figure terminology scan

- No stale `FCP` shorthand was found in the seven SVG text payloads.
- Figure 4 no longer implies measured error; Figure 5 explicitly warns about separate scales; Figure 3 distinguishes historical baseline tests from later benchmark checks.
- The numeric/text audit is complete for the current SVG payloads. A browser/PDF render check, grayscale review, font-size review and journal-specific dimension check remain open.
