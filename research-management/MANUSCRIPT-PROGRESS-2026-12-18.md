# Manuscript progress checkpoint — 2026-12-18

**Repository:** `Japharzadeh/Refinery-heat-integration`  
**Working branch:** `feature/pta-engine-v0.1`  
**Pull request:** [#3 — Implement reproducible PTA engine and initial refinery case runs](https://github.com/Japharzadeh/Refinery-heat-integration/pull/3)  
**Checkpoint status:** Two internal manuscript drafts added and verified on the PR branch. PR remains open, draft and unmerged.

## 1. Newly committed manuscript artifacts

1. `manuscript/METHODS-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md`
   - Describes study design, evidence taxonomy, lineage control, case eligibility, arithmetic QA, constant-CP PTA, computational reproducibility, sensitivity/uncertainty separation and the conditional fouling-evidence boundary.
   - Explicitly excludes claims of raw Historian access, experimental validation and temporal fouling-model validation.
   - Git blob SHA: `61ca6ed9aa2f50dc025dbd7ab802c5f0eb033d78`.

2. `manuscript/RESULTS-DRAFT-PTA-CASE-REPRODUCTION-v0.1.md`
   - Drafts the current seven-run PTA results: Shiraz (one run), Zawia reformer (five ΔTmin runs) and Zawiya CDU (one run).
   - Reports source-specific limitations, the Zawiya publication-lineage distinction, two educational numerical benchmarks and the current local/hosted CI distinction.
   - Records the missing full interval-level batch JSON as an unresolved reproducibility blocker.
   - Git blob SHA: `8b1d29ceb1cd9005a0c485674a924ce02afb382e`.

Both files were fetched again from the branch after commit; their content and blob identifiers were verified. The PR head after these additions is `97afc43e6ac716ac202cad25e129db202c38834c`.

## 2. Numerical findings currently safe to report

- **Shiraz distillation 2016:** seven streams; ΔTmin = 22.3 °C; QHmin = 0.000 kW; QCmin ≈ 0.273 kW; heat recovery = 25,812.816 kW. The near-zero utility result is precision/source-duty-basis sensitive and must not be interpreted as a robust physical zero-heating requirement.
- **Zawia naphtha reformer 2026:** seven streams; ΔTmin sensitivity at 10, 15, 20, 25 and 30 °C. From 10 to 30 °C, QHmin increases by approximately 389.242 kW (9.36%), QCmin increases by approximately 389.242 kW (10.69%), and heat recovery decreases by approximately 389.242 kW (8.71%).
- **Zawiya CDU 2026:** nine streams; source-reported ΔTmin = 20 °C; QHmin = 23,457.156 kW; QCmin = 10,882.814 kW; heat recovery = 47,800.391 kW. 2024 and 2026 source tables are one matching lineage; 2022 remains a comparison-only conflicting version.
- Across the seven PTA outputs, the maximum recorded absolute energy-identity residual is approximately (3.64\times10^{-12}) kW. This is numerical closure, not independent validation of source measurements.
- Two educational benchmarks (NPTEL and Cornell/Towler–Sinnott) reproduce their published utility and pinch targets. They are numerical implementation checks, not refinery validation.

## 3. Reproducibility and validation blockers

1. The manifest records a SHA-256 and Git blob identifier for `results/pta/CASE-RUNS-2026-12-18.json`, but the file is absent from the current branch tree. Restore the exact bytes or regenerate the batch from a clean checkout and update/verify the manifest.
2. Run the full PTA runner from a clean checkout; verify the seven cases, interval cascades, source hash guards, summary CSV and manifest.
3. GitHub Actions retries continue to fail without usable step lists/logs. Do not infer a code-level failure, but do not report hosted CI as passing.
4. Independent human review of source transcriptions, equations and case boundaries remains outstanding.
5. The REF-X public evidence does not provide the raw 1,240-day row-level historian series. It cannot support exact temporal replay or independent temporal validation. Rijeka's 61,170 observations are likewise not available as raw rows in the repository.

## 4. Next manuscript work packages

### P1 — Freeze computational evidence
- Restore/regenerate the full PTA batch JSON and verify all hashes.
- Generate a clean, reproducible figure/table dataset directly from verified outputs.
- Reconcile the Shiraz exchanger-side residuals as far as the publication permits; otherwise retain them as a limitation.

### P2 — Complete the source-conflict experiment
- Define a source-version scenario for the Zawiya CDU 2022 versus 2026 values.
- Keep the 2026 base case unchanged.
- Quantify only effects that can be recalculated from source-supported inputs; do not infer missing stream data.

### P3 — Lock the case set and novelty boundary
- Complete the row-level eligibility review and human review.
- Complete a multi-database systematic literature search and screening log before describing the review as systematic/PRISMA-complete.
- Decide whether the fouling component remains a bounded REF-X scenario or is reduced to an evidence-readiness discussion.

### P4 — Complete manuscript sections
- Finalize Introduction and research-gap statement after the systematic review.
- Freeze Methods after case eligibility and input definitions are locked.
- Freeze Results only after full batch JSON, figures and tables are reproducible.
- Write Discussion around the demonstrated effects of provenance, arithmetic dependency and source-version conflicts—not generic claims of novelty in pinch analysis, uncertainty analysis or fouling prediction.

## 5. Publication claim restrictions

The current evidence supports a reproducible computational assessment of selected published steady-state refinery stream tables, with explicit provenance and source-conflict controls. It does not currently support claims of:
- independent industrial or experimental validation;
- raw-Historian-based temporal fouling prediction;
- independent multi-refinery replication across the Zawiya 2022/2024/2026 lineage;
- universal fouling-model generalization; or
- guaranteed Q1 journal acceptance.

**Release rule:** keep PR #3 draft and unmerged until the full batch artifact is restored and verified, CI is diagnosable/passing or its limitation is explicitly resolved, and independent technical review is complete.


## 6. Source-version audit and figure-data checkpoint — 2026-12-18

### Zawiya CDU 2022 versus 2024/2026
- Reviewed the archived 2022 and 2026 stream tables, row-level duty-reconciliation CSVs, QA reports, PTA reproduction QA and the existing 2022–2026 crosswalk.
- Confirmed the 2024 and 2026 nine-stream tables match at displayed precision and represent one source-data lineage for the same CDU.
- Confirmed the 2022 C-1 and C-2 published duties conflict with the same table's CP × endpoint-temperature calculations. The 2022 reported QHmin therefore cannot be independently reproduced from its published CP/T table using the constant-CP PTA basis.
- Added `research-management/ZAWIYA-CDU-2022-VS-2026-PTA-ELIGIBILITY-AND-SENSITIVITY-2026-12-18.md`. It distinguishes reported target differences from a controlled sensitivity experiment and explicitly rejects a hybrid 2022 input.
- The 2026 base case remains unchanged. No alternate 2022 PTA run was fabricated.

### Figure-data files
- Added `results/pta/FIGURE-DATA-ZAWIA-REFORMER-DTMIN-SENSITIVITY-2026-12-18.csv` with the five verified ΔTmin sensitivity rows. Its source SHA-256 values were checked against the canonical PTA summary after correcting a transcription error in the first draft of this figure-data file.
- Added `results/pta/FIGURE-DATA-ZAWIYA-CDU-SOURCE-VERSION-COMPARISON-2026-12-18.csv` for the published 2022/2024/2026 target comparison. Each row explicitly marks its eligibility and lineage; the 2022 row is comparison-only.
- These are figure-ready data tables, not yet rendered publication figures. The full interval-level PTA batch JSON remains absent from the branch and is still a reproducibility blocker.

### Latest branch / PR state at this checkpoint
- Branch head after these additions: `90130f2df97f3ad606cfb8257a7cdba18549a1bf`.
- PR #3 remains open, draft and unmerged.
- No hosted GitHub Actions run is being reported as passing.


## 7. Full-batch regeneration attempt — 2026-12-18

### Workflow change
- Updated `.github/workflows/pta-ci.yml` to grant `contents: write` and, on a successful push-triggered run under Python 3.12 only, commit the regenerated batch JSON, summary CSV and provenance manifest back to the working branch.
- The commit step is guarded by `success()`, push-event filtering and the 3.12 matrix leg; the generated commit message uses `[skip ci]` to avoid a recursive run.
- Workflow update commit: `54bde805c63182d3bb774dbe8f0a90c632ff2ff2`; workflow file was fetched back and verified.

### Hosted execution outcome
- Push-triggered PTA workflow run: [50182109955](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50182109955).
- Both matrix jobs (Python 3.11 and 3.12) ended with `failure`.
- GitHub exposed empty step arrays, null log URLs and no retrievable job logs. A direct attempt to fetch logs returned a missing-blob response.
- Consequently, this run does not establish whether the runner started, whether the code executed, or whether the tests passed/failed. Do not classify it as a PTA implementation failure or a successful reproduction.
- The branch head remains `54bde805c63182d3bb774dbe8f0a90c632ff2ff2`; no regenerated output commit was produced.
- The exact batch JSON remains absent from the branch. Existing summary CSV and manifest are retained unchanged; their historic hashes are not represented as newly regenerated evidence.

### Operational conclusion
The automatic clean-runner regeneration and persistence path is now configured but remains unverified because the hosted jobs failed before exposing executable step/log evidence. The next valid route is to obtain a runner execution with visible steps/logs (or run the documented command in a controlled local checkout), then verify the generated JSON, schema, source hashes and manifest before committing. PR #3 remains draft and unmerged.


## 8. Runner diagnosis and Python-matrix simplification — 2026-12-18

### Findings
- The previous PTA run had two jobs (Python 3.11 and 3.12), both failed with `steps: null` and `logs_url: null`.
- To isolate Python and dependency installation from runner allocation, added `.github/workflows/runner-diagnostic.yml`. It has one `ubuntu-latest` job and one shell-only step; it does not install Python, check out code or use third-party actions.
- Diagnostic run: [50182840203](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50182840203). It also failed within seconds, with an empty step list and null logs URL. The step endpoint returned an empty array.
- This is strong evidence that the observed failure is before user-defined workflow steps and is not caused by Python 3.11/3.12 compatibility, PTA code, pip dependencies or JSON Schema validation.
- The exact account/repository-level cause is not exposed by the available repository read permissions. Possible causes include hosted-runner/billing availability or a GitHub Actions service/policy issue; neither is confirmed. Do not state that the monthly minutes are exhausted without checking the account's Actions billing/usage page.

### Changes committed
- Simplified `.github/workflows/pta-ci.yml` from a 3.11/3.12 matrix to `python-version: '3.x'`, so it uses the latest stable Python supported by setup-python and does not impose a fixed minor-version matrix. Removed the matrix-specific commit condition.
- PTA workflow update commit: `e5865e7d02d911868b1a3968ff9dee5b7e69793c`.
- Added minimal runner diagnostic workflow: `.github/workflows/runner-diagnostic.yml`.
- Diagnostic workflow commit: `f7fd25c7f000c9a11ac59a1005b47492d715045f`.
- The PTA run triggered by the latest push was queued at the time of this checkpoint; it must be inspected after runner availability is restored.

### Operational conclusion
The Python matrix has been removed, but this is not a demonstrated fix for the root cause. The root cause is currently localized to hosted-job startup/runner allocation or account/repository Actions policy, before the first step. Check GitHub account billing and Actions usage, repository Actions settings and any policy restrictions. Once a minimal diagnostic run exposes its shell step and logs, rerun PTA CI and only then validate the full batch artifact. PR #3 remains draft and unmerged.


---

## 9. Final PTA batch restoration, hosted CI verification and manuscript refresh — 18 December 2026

### Current verified state
- Current workflow revision: commit `34adf6aaf17aa36a3cc4fb5ed53bb8fb712ddd50`; removed `[skip ci]` from the generated-output commit message so the latest generated commit can receive its own workflow check.
- Push-triggered run [50187189655](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50187189655): **success**. Checkout, Python setup, dependency installation, compilation, unit tests, seven-case reproduction, JSON Schema validation, generated-output commit step and artifact upload all completed successfully.
- Pull-request run [50187197131](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50187197131): **success**. Tests, reproduction and schema validation passed; the output-commit step was skipped as intended for a pull-request event.
- The push-run artifact `pta-reference-case-outputs-50187189655` (artifact ID `17176713768`) was downloaded and inspected. Its ZIP SHA-256 `4db14a5eae74c20655d1134b6443b2b66d1f11c9e30e6c4e505792c84b2494ed` matches the artifact metadata.
- The artifact contains the seven-run JSON, summary CSV and manifest. JSON SHA-256 `9b946291ae3a8e4894acb1e647c786fb6fc8a1efc01e5e3f48c8db0a0e43f4a7` and summary CSV SHA-256 `5bd6e1b1ee3fdc04212d43fdd45b7f0125c873edab4b9aecca3417e27163cf7a` match the committed manifest. JSON parses and contains exactly seven runs: Shiraz ×1, Zawia reformer sensitivity ×5, Zawiya CDU ×1.
- The branch tree contains the JSON, summary CSV, both figure-data CSVs and provenance manifest. The manifest's Git blob identifiers match the corresponding committed files.
- PR #3 remains Draft and unmerged. No merge was performed.

### Manuscript corrections made
- Updated Methods §2.6 to report the successful hosted push and pull-request CI runs, and to distinguish software reproducibility from industrial validation.
- Updated Results §4.6 and the pre-freeze checklist: the batch JSON is no longer listed as missing; artifact and file hashes are recorded; remaining tasks are figure rendering, independent review and source-conflict interpretation.
- Earlier sections in this checkpoint record historical states at their original dates. This §9 is the superseding current status.

### Scientific claim boundary unchanged
The seven-run batch is reproducible from three published case lineages, not seven independent refineries. The educational NPTEL and Cornell/Towler–Sinnott examples are numerical software benchmarks only. The repository still lacks openly accessible raw timestamped refinery Historian data with tag crosswalk and verified maintenance events; no temporal fouling prediction or independent industrial validation is claimed.

### Remaining work
1. Render and commit manuscript figures from the verified output tables.
2. Complete an independent second-person review of the three primary source transcriptions, PTA equations, case boundaries and figure captions.
3. Retain the Shiraz exchanger-side segment discrepancy as unresolved unless the source publication provides sufficient data to reconcile it.
4. Complete the Zawiya CDU publication-version discussion without inventing a controlled 2022 sensitivity case from inconsistent source duties.
5. Keep PR #3 Draft and unmerged until review is complete.


## 10. First manuscript figure set committed — 18 December 2026

Three vector SVG figure drafts have been committed:
- `manuscript/figures/FIGURE-1-ZAWIA-UTILITY-TARGETS.svg`: QHmin and QCmin against ΔTmin for the five Zawia sensitivity runs.
- `manuscript/figures/FIGURE-2-ZAWIA-HEAT-RECOVERY.svg`: maximum process heat recovery against ΔTmin for the same source table.
- `manuscript/figures/FIGURE-3-EVIDENCE-LINEAGE.svg`: three refinery publication lineages versus seven computational executions, including the explicit no-Historian/no-temporal-validation boundary.

Captions and limitations were added to the Results draft. These are vector figure drafts, not final journal-formatted figures. Remaining review: typography and sizing against target journal requirements, grayscale legibility, figure-caption cross-references, and independent verification that plotted values match the final locked result table. The figures do not create new empirical evidence.


## 11. Source-discrepancy figure extensions — 18 December 2026

Two additional SVG figures were committed and described in Results §4.7:
- `FIGURE-4-SHIRAZ-EXCHANGER-RESIDUALS.svg` plots all 12 exchanger-side calculated-minus-reported duty diagnostics. The largest absolute residual is −1,156.900 kW on E104 cold side. H4 hot-side residuals (+224.468 and −224.312 kW) largely offset across E104/E105. The plotted values are diagnostic calculations using published FCP and terminal temperatures, not measured errors.
- `FIGURE-5-ZAWIYA-SOURCE-VERSION-TARGETS.svg` compares the published 2022 versus 2024/2026 utility targets. It labels the 2022 values as comparison-only because the 2022 cold-stream enthalpy column is inconsistent with its own published CP and temperature endpoints.

The Results draft now states these quantitative discrepancies explicitly and preserves the non-reproduction boundary. Figure review is still required for axis annotation, scale interpretation, grayscale reproduction and final journal sizing.


## 12. Quantified publication-version comparison — 18 December 2026

Results §4.4 was tightened to report the source-published Zawiya CDU utility-target differences explicitly:
- 2022 reported QHmin 23,831.5 kW versus 2024/2026 23,457.156 kW: −374.344 kW in the newer published result.
- 2022 reported QCmin 10,882.8 kW versus 2024/2026 10,882.814 kW: +0.014 kW.
- These remain descriptive reported-target differences, not a controlled sensitivity experiment or independent reproduction of the 2022 target. The 2022 C-1/C-2 enthalpy column conflicts with its own CP×ΔT basis, and the original HINT input is unavailable.
- The 2026 nine-stream table remains the sole canonical PTA input; 2024/2026 are one matching lineage.

Current figure set: five SVG drafts. Current PR remains Draft/unmerged. Final branch head at this checkpoint: `b111ff66053b3b8c91ed831c90ecd9f46ddf2f80`.


## 13. Independent manuscript and figure consistency pass — 18 December 2026

### Repository state rechecked
- Branch: `feature/pta-engine-v0.1`; head at review start: `17e29d5d4b4db05d2dd1d3c26f34f7fd3f08b75c`.
- PR #3 remains open, Draft and unmerged.
- The PR description was found to contain stale historical statements that contradicted the committed seven-run outputs and successful CI evidence. It is being replaced with a concise current-state description after this review.

### Figure/data audit
- Re-read all five SVG source files and compared the plotted Zawia sensitivity values with `CASE-SUMMARY-2026-12-18.csv` and `FIGURE-DATA-ZAWIA-REFORMER-DTMIN-SENSITIVITY-2026-12-18.csv`. The five QHmin, QCmin and heat-recovery values match the committed tables at displayed precision.
- Re-read the 12 Shiraz residual labels in Figure 4. The largest absolute diagnostic remains 1,156.900 kW (E104 cold side). The graphic and Results text correctly describe these as calculated-minus-reported diagnostics, not independent measured errors.
- Figure 5 uses independent panel scales. The numeric source values are QHmin 23,831.5 versus 23,457.156 kW (difference −374.344 kW; −1.57%) and QCmin 10,882.8 versus 10,882.814 kW (difference +0.014 kW; approximately +0.00013%). The figure subtitle/callouts and Results caption are being clarified so the small cold-utility difference is not visually exaggerated or mistaken for a shared-scale comparison.
- Figure 3 correctly distinguishes three source-data lineages from seven computational executions. The two educational benchmarks are software checks, not industrial cases.

### Manuscript consistency corrections
- The Methods editorial note is updated: the seven-run batch and figure drafts are no longer described as pending/absent. Bibliographic verification and independent review remain open.
- The Results reproducibility section now distinguishes the CI-tested implementation revision from later manuscript-only commits; it no longer reports the old implementation SHA as the current branch head.
- The Results pre-freeze list now marks the seven-run output, source-version comparison and first SVG figure rendering as completed draft work, while preserving the open independent-review, journal-formatting and novelty tasks.

### Scientific review findings retained
- The 2022 Zawiya CDU values remain comparison-only; no hybrid input or invented 2022 PTA reconstruction is introduced.
- Shiraz exchanger-side residuals remain unresolved because published flow-split/exchanger-side basis information is insufficient.
- No raw timestamped refinery Historian cohort with verified tags and maintenance events is present. No temporal fouling validation or independent industrial validation is claimed.
- PR #3 remains Draft and unmerged pending independent technical review and final manuscript-readiness work.


## 14. Preliminary literature-gap and novelty screen — 18 December 2026

- Added `research-management/LITERATURE-GAP-AND-NOVELTY-SCREEN-2026-12-18.md` with a targeted 2022–2025 screen of HEN uncertainty, fouling-aware network design, refinery cleaning optimization and preheat-train monitoring.
- Recent prior work already covers robust utility targeting under parametric uncertainty (2023), real-refinery cleaning scheduling across a 26-exchanger HEN (2023), neural-network preheat-train monitoring (2024), and coupled HEN/exchanger design under flow uncertainty and fouling (2025). Refinery-specific ML fouling detection is also represented in 2025 literature.
- Consequently, generic novelty claims around uncertainty-aware pinch targeting, fouling-aware HEN design, neural fouling detection or cleaning optimization are rejected.
- The narrow candidate contribution is an auditable source-admissibility/lineage and calculation-dependency workflow for published refinery heat-integration targets, retaining source-version and exchanger-side inconsistencies without silent correction.
- The current evidence does not yet demonstrate that source screening changes a retrofit choice or economic decision. The fouling component is not an implemented, validated model and should not remain a central empirical claim unless a complete source-supported model and uncertainty analysis are delivered.
- The literature screen is preliminary and not systematic; novelty is not established. A saved multi-database search and full-text screening log remain required before the Introduction and title are frozen.


## 15. Central reference library and focused literature audit — 18 December 2026

Created the canonical `references/` directory:
- `references/README.md`: citation workflow, evidence-status vocabulary and no-invention rules.
- `references/references.bib`: five DOI-linked BibTeX entries.
- `references/references.csv`: structured bibliographic and evidence-status register.
- `references/SCREENING-LOG-2026-12-18.md`: dated targeted literature screen and claim boundaries.

The central register currently contains Apio et al. (2023), Ujević Andrijić and Rimac (2025), Ren et al. (2025), Dologlu et al. (2023), and Patil et al. (2023). The Patil author list was verified from the publisher record and added to the BibTeX file. Metadata and abstract/full-text inspection levels are distinguished in the CSV.

The 2025 Sensors paper by Ujević Andrijić and Rimac was reviewed at full-text level. It reports 61,170 observations at five-minute intervals over slightly more than seven months, six process channels, and a single refinery exchanger. Its Data Availability Statement says the data are available on request from the corresponding authors. The paper acknowledges INA/MOL–Refinery Rijeka. This corroborates the existing Rijeka data lineage but does not make the raw data publicly downloadable and must not be counted as an independent dataset beyond that lineage.

The targeted screen reinforces that generic refinery fouling monitoring, LSTM/XGBoost virtual sensing, online fouling estimation, and network-level thermal/hydraulic monitoring are established prior art. The candidate contribution remains limited to source-lineage-aware and evidence-admissible reproduction of published refinery heat-integration targets, subject to further novelty review and an explicit source-perturbation experiment.

The root README and PR #3 description now point to the central reference library. PR #3 remains open, Draft and unmerged.


## 16. EXP-12 implementation and source bibliography expansion — 18 December 2026

Implemented `scripts/run_source_version_sensitivity.py` and pre-registered EXP-12 in `research-management/EXP-12-ZAWIYA-CDU-SOURCE-VERSION-AND-PRECISION-2026-12-18.md`. The experiment has two parts:

1. Exact source-version comparison of the 2022 and 2026 CP/T stream bases, followed by deterministic PTA calculations at ΔTmin = 20 °C. The script fails closed if stream ID, role, supply/target temperature or CP differs. The 2022 run is explicitly labelled CP/T arithmetic reconstruction, not reproduction of the 2022 reported target.
2. 10,000 seeded Monte Carlo perturbations of the canonical 2026 source values, with each field perturbed within half of its last displayed decimal unit. This is a display-rounding propagation model only—not measurement uncertainty, a confidence interval, instrument accuracy or process variability.

The PTA GitHub Actions workflow now runs EXP-12, commits generated result files on push and uploads them as part of the workflow artifact. The run is not marked complete until hosted CI succeeds and generated outputs are verified.

The central bibliography was expanded with the three primary Zawiya CDU publication versions: Rahouma et al. (2022), Rashed et al. (2024), and Ali et al. (2026). Their stable BibTeX keys and full source-lineage status are registered in `references/references.bib` and `references/references.csv`. The 2022 record has no DOI identified in the archived source record; the 2026 journal-displayed DOI is retained exactly as printed. The 2024/2026 stream tables match at displayed precision and are one lineage.

Current interpretation boundary: the 2022 reported QHmin remains unreproduced; identical printed CP/T inputs cannot explain its reported difference. EXP-12 can quantify only numerical sensitivity to printed precision and source-version inputs, not operational or economic significance.


## 17. EXP-12 execution results and hosted verification — 18 December 2026

EXP-12 completed with 10,000 seeded samples (seed 20261218). The 2022 and 2026 Zawiya CDU CP/T stream tables were exactly identical across stream ID, role, supply temperature, target temperature and CP. PTA at ΔTmin = 20 °C produced identical results for both:
- QHmin = 23,457.156 kW
- QCmin = 10,882.814 kW
- heat recovery = 47,800.391 kW
- energy-identity residual = 0 kW

This is a CP/T-only arithmetic reconstruction for the 2022 table, not a reproduction of the 2022 published QHmin = 23,831.5 kW. The 374.344 kW reported-target difference remains unresolved.

The 10,000-run displayed-precision propagation produced the following P2.5–P97.5 ranges:
- QHmin: 23,217.503–23,695.359 kW (2.04% of baseline width).
- QCmin: 10,674.217–11,093.997 kW (3.86%).
- Heat recovery: 47,657.578–47,943.652 kW (0.60%).
- Total hot duty: 58,474.329–58,890.889 kW (0.71%).
- Total cold duty: 71,005.721–71,504.062 kW (0.70%).

These are conditional outputs of a hypothetical independent uniform rounding model, not measurement uncertainty, confidence intervals or refinery process variability. Integer-displayed temperatures (±0.5 °C in the experiment) materially contribute to the spread. No economic materiality threshold or operational decision effect is claimed.

Generated JSON/CSV outputs are committed in `results/source-sensitivity/`. The initial push run 50190093540 uploaded its artifact but its generated-output push was rejected because the branch advanced concurrently. A synchronization step was added before output generation. The subsequent push workflow run 50190517262 passed all steps, including branch synchronization, unit tests, seven-case PTA reproduction, EXP-12, schema validation, generated-output commit step and artifact upload. Its artifact (ID 17179967134) has ZIP SHA-256 `058a40193a873d2092d024d9cef3b76c8838fb70bb97e3f3a9c9f97b635614f4`; all three EXP-12 files were extracted, parsed and hash-checked. The current-head pull-request run 50190703745 has passed tests, reproduction, EXP-12, schema validation and artifact upload; final job cleanup was still in progress at the last status check.

The central reference library now contains 15 records, including the primary Shiraz and Zawia case sources, the three primary Zawiya CDU publication versions, PTA educational benchmarks and recent fouling/network-monitoring prior art. A claim-to-reference mapping is maintained in `references/CITATION-MAP.md`. A claim-to-reference mapping is maintained in `references/CITATION-MAP.md`. Manuscript Methods and Results drafts were updated with the EXP-12 protocol, quantitative results, citation keys/source records and strict interpretation boundaries.


---

## 18. EXP-13 Zawiya CDU OAT sensitivity — 18 December 2026

### Implementation and reproducibility
- Added `scripts/run_zawiya_oat_sensitivity.py`, a pre-specified protocol at `research-management/EXP-13-ZAWIYA-CDU-OAT-2026-12-18.md`, and a CI step in `.github/workflows/pta-ci.yml`.
- Source: canonical 2026 Zawiya CDU nine-stream table, SHA-256 `18b20104863cbec94cbbaf3e7cf94c5e009d9762fb49d500b4a885ce04660337`; Git blob SHA-1 `43756ac2f8000cfc8e6afa002b7a5a6ef28bee08`.
- The experiment varied CP, supply temperature and target temperature independently for all nine streams: 27 parameters and 54 endpoint executions (± half the last displayed unit). No parameter was excluded.
- Push run [50192118339](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50192118339) succeeded. Unit tests, compilation, seven-case PTA reproduction, EXP-12, EXP-13, schema validation, generated-output commit and artifact upload all passed.
- Generated outputs are committed: `results/oat-sensitivity/EXP-13-ZAWIYA-CDU-OAT-2026-12-18.json` and `results/oat-sensitivity/ZAWIYA-CDU-OAT-DETAIL-2026-12-18.csv`.
- Maximum absolute energy-identity residual across all 54 endpoints: (1.46\times10^{-11}) kW. No perturbation changed the stream's hot/cold direction or violated positive CP.
- Generated-output commit: `72faff0a501762fa72101d169f857cc137e51ef4`.

### Main findings
- QHmin was most sensitive to C-2 supply/target temperature (±119.282 kW per endpoint), followed by C-1 target temperature (±100.563 kW).
- QCmin was most sensitive to H-6 target temperature (±114.798 kW), C-1 supply temperature (±100.563 kW), and H-6 supply temperature (±100.119 kW).
- Maximum heat recovery was most sensitive to C-1 supply temperature (±100.563 kW), then H-3 supply/target temperature (±47.565 kW).
- The largest CP-only effects were 0.345 kW for QHmin, 0.460 kW for QCmin, 0.345 kW for heat recovery, 0.695 kW for total hot duty, and 0.108 kW for total cold duty. Temperature effects are larger in this particular test because source temperatures are printed as integer °C while CP is printed to three decimals; this is not a normalized comparison of parameter importance.
- EXP-13 complements EXP-12 by isolating one input at a time; it does not estimate interactions among simultaneous rounding perturbations.

### Claim boundary
The OAT ranges are deterministic printed-resolution perturbations, not empirical measurement uncertainty, confidence intervals, instrument accuracy, process variability, raw-Historian validation or independent plant validation. The baseline remains a published steady-state table analysed under constant-CP PTA assumptions. PR #3 remains Draft and unmerged.


### EXP-13 precision-metadata correction — 18 December 2026
A final source-cell audit confirmed that CP display precision is not uniform across all nine rows: H-3 (95.13) and H-5 (41.29) are printed to two decimal places, while other CP entries are printed to three. The OAT script already calculated each perturbation half-unit from the raw cell string, so all 54 numerical executions and rankings were already using the correct per-cell resolution. The generic JSON metadata/prose was too broad. The script metadata and manuscript/protocol wording have been corrected to make the per-cell rule explicit; the regenerated JSON will include a per-stream CP half-display-unit map. Numerical OAT results are expected to remain unchanged.


## 19. EXP-13 CI closure and primary-source transcription cross-check — 18 December 2026

### EXP-13 correction and CI
- Corrected a malformed newline in `scripts/run_zawiya_oat_sensitivity.py` that prevented Python compilation after the per-cell CP precision metadata edit.
- The corrected commit was `b472e93858ae6ca2851791ef5391a4a7e46dc55b`; hosted push run [50193353774](https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration/actions/runs/50193353774) completed successfully.
- All workflow steps passed: compile, unit tests, seven-case PTA reproduction, EXP-12, EXP-13, JSON Schema validation, regenerated-output commit and artifact upload.
- Regenerated EXP-13 JSON now records `CP_half_display_unit_by_stream`: H-3 and H-5 use ±0.005 kW/K; all other CP cells use ±0.0005 kW/K. Numerical baseline, rankings and 54 endpoint calculations remain as archived.
- Workflow-generated branch HEAD at this checkpoint: `3ea7cd3516a72c01839456e49e4f8a00481bc361`.

### EXP-14 scope and findings
A primary-source desk cross-check was completed for the four published stream tables used by the three refinery PTA lineages:
1. **Shiraz 2016:** all seven stream rows in the archived CSV match Table I in the primary PDF. The source explicitly says temperatures/flow data came from real operating data and stream Q was calculated, so Q is not an independent duty measurement. Table III confirms six schedule rows; E129 is presented as a grouped A/B/C arrangement in the figure. The existing side-level diagnostic remains unresolved.
2. **Zawia catalytic reformer 2026:** all seven stream rows match Table 1 in the primary PDF, including signed hot loads and cold loads. Source CP×|ΔT| checks remain within the recorded rounding differences. The source describes operational/PFD inputs but supplies no raw historian export.
3. **Zawiya CDU 2022:** all nine stream rows match the Table 1 source image. The source itself defines ΔH = CP(Ts−Tt). The two cold-stream enthalpy values remain inconsistent with their own CP×ΔT calculations: C-1 17,296.8 versus 19,308.096 kW; C-2 53,915.2 versus 51,529.608 kW. No values were silently changed.
4. **Zawiya CDU 2026:** all nine stream rows match Table 1 in the primary PDF. The source explicitly reports 58,683.205 kW hot duty, 71,257.533 kW cold duty and a 0.014 kW difference between the utility-target balance and stream-duty balance, attributed to displayed CP rounding. The archived row-wise CP×ΔT checks reproduce the reported 0.006 and 0.008 kW cold-row differences.

### Bibliographic correction
- The Shiraz primary PDF's printed pagination runs from 1269 through 1276; Table I is on printed page 1270.
- The WASET bibliographic export lists pages 1277–1284. This conflicts with the PDF's own printed page numbers. The README/BibTeX/CSV now record the PDF pagination and retain the WASET metadata discrepancy for resolution before submission.
- This is a metadata correction, not a change to any numerical input or PTA result.

### Review boundary
EXP-14 is a single-reviewer source-document cross-check, not an independent second-person audit. No raw source spreadsheet, original HINT project file or raw timestamped historian was obtained. PR #3 remains Draft and unmerged. The remaining technical review item is a second-person transcription/equation review; the Shiraz exchanger-side residual and Zawiya 2022 cold-duty conflict remain explicitly unresolved.


---

## 14. EXP-15 — independent algorithmic cross-implementation verification — 18 December 2026

- Recomputed the three canonical refinery PTA cases and all five Zawia reformer ΔTmin sensitivity runs using a separate interval-overlap integration formulation. The independent calculation did not import or call `pta.py` or its test helpers.
- Reproduced all seven runs at displayed precision: Shiraz QHmin/QCmin/recovery = 0.000/0.273/25,812.816 kW; Zawia reformer ΔTmin=25°C = 4,450.035/3,932.777/4,177.467 kW; Zawiya CDU = 23,457.156/10,882.814/47,800.391 kW.
- Independent energy-identity residuals remained at approximately 10⁻¹² kW. The reformer sensitivity grid also reproduced all five targets and interval counts.
- Reviewed stream-direction validation, temperature shifting, interval construction, interval heat, cascade, QHmin, QCmin, pinch reporting, recovery identities and energy-balance residual. No numerical or equation discrepancy was identified within the declared constant-CP PTA scope.
- This is a separate calculation path, not a second-person review. Both implementations use the same transcribed source tables and assumptions. It is not raw-Historian validation or independent industrial validation.
- No code, input CSV, source value or existing result artifact was changed; therefore no new code CI run is claimed. Full report: `research-management/EXP-15-INDEPENDENT-PTA-CROSS-IMPLEMENTATION-VERIFICATION-2026-12-18.md`.
- PR #3 remains open, Draft and unmerged. A qualified second-person review, final journal figures and novelty assessment remain open.


---

## 15. EXP-16 — pinch, heat-cascade and composite-curve audit — 18 December 2026

- Independently reconstructed shifted stream endpoints and interval cascades for all seven PTA executions using the archived source CSVs.
- Reproduced the five Zawia reformer pinch pairs and the Zawiya CDU pinch pair. No internal pinch was found for Shiraz; its upper cascade zero is terminal and is not classified as an internal pinch.
- For every pinch pair, hot actual minus cold actual temperature equals the declared ΔTmin. Reformer pinch contact is at the C3 cold-stream supply endpoint; CDU pinch contact is at the H-6 hot-stream supply endpoint.
- Reproduced all 81 interval cascade rows and matched stored pinch-point records. The independent maximum energy-identity residual and interval-data differences are documented in the EXP-16 report.
- Generated a pinch summary CSV, detailed heat-cascade CSV and separate hot/cold composite-curve coordinate CSV. The composite curves have independent enthalpy origins and are deliberately not horizontally aligned; no combined overlay or utility-gap reading is claimed.
- Checked Figures 1 and 2 against the five-run summary. Plotted coordinates match; both figures use truncated y-axes and should disclose this in final captions or be redesigned with explicit value labels.
- No PTA code or canonical input was changed. EXP-16 is a computational cross-check, not a second-person review or plant validation. Full report: `research-management/EXP-16-PINCH-CASCADE-COMPOSITE-CURVE-AUDIT-2026-12-18.md`.

- Post-write verification fetched all EXP-16 artifacts back from GitHub: 81 cascade rows, 90 composite-curve coordinate points, and matching hot/cold curve enthalpy totals for all seven runs. Figures 1 and 2 were mapped back to the summary values; maximum SVG coordinate discrepancy was below 0.0003 px. Their truncated vertical axes remain a final-figure disclosure/design item.


## 8. EXP-17 — horizontally aligned composite curves — 2026-12-18

- Reconstructed hot and cold T–H curves from the archived Zawia reformer and Zawiya CDU stream tables using shifted temperatures and cumulative enthalpy from each curve's lower endpoint.
- Applied the explicit horizontal translation (H_{c,aligned}=H_c+Q_{C,min}), which makes both curves coincide at the internal pinch.
- Verified Zawia reformer (ΔTmin 25°C): pinch 212.5°C shifted; hot/cold pinch enthalpy 6,650.5861 / 2,717.8094 kW before translation; endpoint gaps 4,450.035 / 3,932.7767 kW.
- Verified Zawiya CDU (ΔTmin 20°C): pinch 116°C shifted; hot/cold pinch enthalpy 28,599.493 / 17,716.679 kW before translation; endpoint gaps 23,457.156 / 10,882.814 kW.
- Added aligned-coordinate and utility-gap CSVs and publication-vector SVG Figures 6–7. Added full derivation and limitations report.
- Shiraz was not forced into a pinch alignment: it has no internal pinch, and its upper-terminal cascade zero is not an internal pinch anchor. It remains a separate boundary case.
- EXP-17 is a computational reconstruction from published stream tables, not independent source validation, second-person review, HEN design or plant validation. Constant-CP assumptions remain.
- PR #3 remains Draft and unmerged.


## 9. EXP-18 — pinch-based HEN feasibility screen — 2026-12-18

- Split all seven Zawia reformer streams at shifted pinch 212.5°C (ΔTmin 25°C) and all nine Zawiya CDU streams at shifted pinch 116°C (ΔTmin 20°C).
- Reconstructed above-pinch utility balances: 4,450.035 kW (reformer) and 23,457.156 kW (CDU), matching QHmin.
- Reconstructed below-pinch utility balances: 3,932.7767 kW (reformer) and 10,882.814 kW (CDU), matching QCmin.
- Aggregate CP screens pass: above pinch cold CP exceeds hot CP by 21.2944 kW/K (reformer) and 172.790 kW/K (CDU); below pinch hot CP exceeds cold CP by 9.1488 and 178.141 kW/K, respectively.
- Added stream segmentation and summary CSVs plus EXP-18 report. This is only a preliminary necessary-condition screen; aggregate CP inequalities do not prove individual match feasibility or define a network.
- Detailed HEN synthesis remains gated on interval-by-interval match allocation, stream splitting, exchanger duty/terminal-temperature closure and no-cross-pinch verification. Area/economics require additional properties, U-values, fouling, pressure and utility-cost inputs.
- No raw Historian or plant validation claim. PR #3 remains Draft and unmerged.
