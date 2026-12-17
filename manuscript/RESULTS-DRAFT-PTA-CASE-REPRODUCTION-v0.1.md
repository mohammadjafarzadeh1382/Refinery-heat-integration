# Manuscript Results Draft — PTA Case Reproduction and Sensitivity

**Version:** 0.1 (working manuscript text)  
**Prepared:** 2026-12-18  
**Status:** Preliminary results draft; based on the committed seven-row PTA summary CSV and provenance manifest. The full interval-level JSON batch is not currently present in the branch tree and must be restored/verified before the results are considered fully reproducible from the repository alone.

## 4. Results

### 4.1 Admissible cases and computational coverage

The current PTA runner defines seven executions across three published refinery case lineages: one Shiraz distillation case, five ΔTmin sensitivity runs for the Zawia naphtha reformer, and one Zawiya CDU case. These seven executions do not represent seven independent plants or seven independent datasets. The five Zawia runs reuse one seven-stream source table, while the Zawiya CDU result belongs to one publication lineage whose earlier versions are separately audited.

The archived summary contains all seven declared execution rows. The provenance manifest identifies the source table paths, source references, input SHA-256 values, Git blob identifiers and software artifact hashes. The committed summary reports energy-identity residuals between zero and approximately (3.64\times10^{-12}) kW. These residuals indicate numerical closure of the implemented PTA identity for the archived calculations; they do not establish the accuracy of the source measurements or the completeness of the process boundary.

### 4.2 Shiraz distillation case

The Shiraz case contains seven transcribed streams (five hot and two cold) and was evaluated at the source-reported ΔTmin of 22.3 °C. The PTA returned a total hot process duty of 25,813.089 kW and a total cold process duty of 25,812.816 kW. The corresponding minimum hot utility was 0.000 kW, minimum cold utility was approximately 0.273 kW, and maximum process heat recovery was 25,812.816 kW.

The difference between the total hot and cold duties is approximately 0.273 kW, which is very small relative to the process duty scale. The near-zero utility result is therefore sensitive to the printed precision and source-duty basis. It should not be interpreted as evidence that the physical refinery section operates with no external heating requirement. In addition, the source-level audit records exchanger-side segment residuals that are not resolved by the stream-level PTA calculation. The result is a reproduction of the transcribed stream-table calculation, not an independent validation of exchanger-level duties.

### 4.3 Zawia naphtha reformer: ΔTmin sensitivity

The seven-stream Zawia reformer table was evaluated at five declared ΔTmin values (10, 15, 20, 25 and 30 °C). These values form a sensitivity grid; except where independently stated by the source, they are not described as source-optimal design values.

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

The Zawiya CDU case contains nine published streams (six hot and three cold) and was evaluated at the source-reported TAC optimum ΔTmin of 20 °C. The PTA returned total hot process duty of 58,683.205 kW, total cold process duty of 71,257.547 kW, QHmin of 23,457.156 kW, QCmin of 10,882.814 kW and maximum heat recovery of 47,800.391 kW.

The heat-recovery and utility values close the stream-duty identity at the precision recorded in the summary. The source audit separately identifies a small displayed-CP versus enthalpy-change rounding difference in the 2026 table. The 2022 publication version contains materially inconsistent cold-stream enthalpy changes for C-1 and C-2 and a separate C-2 value discrepancy between a figure and table. The 2022 version is therefore retained as a comparison-only source record; the 2026 table is the canonical input for this PTA run. The 2024 and 2026 tables match at displayed precision and are treated as one data lineage, not independent replications.

### 4.5 Independent numerical implementation benchmarks

Two educational examples with explicit stream temperatures, heat-capacity flow rates and published utility/pinch targets were added as regression benchmarks. The independent interval-cascade calculations reproduce the NPTEL Tutorial-02 Problem 1 targets (QHmin = 3,025 kW; QCmin = 3,575 kW; shifted pinch = 35 °C) and the Cornell/Towler–Sinnott example targets (QHmin = 2,900 kW; QCmin = 600 kW; shifted pinch = 90 °C). Their corresponding actual hot/cold pinch temperatures also match the published examples.

These checks support the numerical implementation against known teaching examples. They do not validate the refinery source transcriptions, the refinery process boundaries, the physical accuracy of published data, or model performance under real plant operation.

### 4.6 Reproducibility and software verification status

The recorded local verification checkpoint reports 14 passing tests, successful Python compilation, successful validation of all seven result objects against the repository JSON Schema, and a maximum absolute energy-identity residual of approximately (3.64\times10^{-12}) kW. The seven-row summary CSV and provenance manifest are committed and their Git blob identifiers are recorded in the repository.

The provenance manifest records the SHA-256 of the full interval-level batch JSON, but the corresponding file `results/pta/CASE-RUNS-2026-12-18.json` is not present in the current branch tree. This discrepancy must be resolved by restoring the exact batch bytes and verifying the recorded SHA-256, or by regenerating the batch from the exact committed inputs and then updating the manifest. Until that is done, the repository does not yet provide the complete interval-level output needed for end-to-end reproduction.

GitHub-hosted Actions retries have continued to return failed jobs with empty step arrays and unavailable logs. This does not identify a code-level assertion failure, but it also does not constitute a passing hosted CI result. The manuscript should report local verification and hosted-CI status separately.

## 5. Interpretation and limits

The results demonstrate that a version-controlled constant-(CP) PTA can reproduce declared utility targets from selected published refinery stream tables and quantify how the targets move over a defined ΔTmin grid. They also show why numerical closure must be interpreted alongside evidence lineage: a near-zero residual can coexist with source precision limitations, derived duties, unresolved exchanger-side discrepancies or publication-version conflicts.

The present results do not yet demonstrate that provenance screening changes a final retrofit decision, that a fouling model predicts future refinery performance, or that conclusions generalize across a statistically representative refinery population. Those claims require additional predeclared scenario comparisons, a finalized case-eligibility review, and—if temporal fouling validation is retained—an independently accessible timestamped industrial dataset with tag mapping and maintenance-event records.

## 6. Required analyses before results freeze

1. Restore or regenerate and commit `results/pta/CASE-RUNS-2026-12-18.json`; verify its SHA-256 against the manifest and verify the manifest itself.
2. Re-run the runner from a clean checkout and confirm all seven rows, interval cascades and source-hash guards.
3. Produce publication-quality figures from the verified JSON: (a) QHmin/QCmin versus ΔTmin for Zawia; (b) heat recovery versus ΔTmin; and (c) a source-lineage/evidence-class diagram for the three refinery cases.
4. Complete a predeclared source-conflict scenario comparison for the Zawiya CDU versions without substituting 2022 values into the 2026 base case.
5. Decide whether the Shiraz exchanger-side residuals can be quantitatively reconciled from the published schedule; if not, retain them as an explicit limitation.
6. Obtain independent human review of source transcriptions, the PTA equations and the reported results.
7. Do not freeze or submit the manuscript while hosted CI remains undiagnosable and the full interval-level batch artifact is absent.

**Claim boundary:** These are preliminary computational reproductions of published steady-state case tables plus academic numerical regression benchmarks. They are not independent refinery measurements, experimental validation, or temporal fouling-model validation.
