# PTA implementation and initial refinery case runs — 18 December 2026

**Repository:** \`Japharzadeh/Refinery-heat-integration\`  
**Implementation version:** \`0.1.0\`  
**Status:** implementation and reference-case files published on `feature/pta-engine-v0.1`; draft PR #3 is open; local verification completed; GitHub Actions runs 5 and 6 failed before exposing steps/logs, so CI root cause is unresolved.

## 1. What was implemented

- \`pta.py\`: typed constant-CP sensible-stream Problem Table Algorithm, interval heat balance, unadjusted/adjusted cascades, QHmin/QCmin, recovered heat and conservative pinch reporting.
- \`tests/test_pta.py\`: 12 tests covering a hand-calculated two-stream benchmark, hot-only/cold-only utility limits, empty and zero-duty inputs, stream-order invariance, stream splitting, capacity-flow scaling, terminal-zero pinch handling, invalid inputs and CSV provenance/missing-value handling.
- \`schema/pta_output_schema.json\`: JSON Schema Draft 2020-12 for calculation outputs.
- \`scripts/run_pta_reference_cases.py\`: source-hash-guarded reproduction of the archived refinery cases.
- \`.github/workflows/pta-ci.yml\`: Python 3.11/3.12 test, compile, case-run and JSON-schema workflow.
- \`requirements-dev.txt\` and \`PTA-ENGINE-README.md\`.

The calculation uses no external runtime package; pytest and jsonschema are development/verification dependencies. Stream input rows are sorted internally by identifier for deterministic output. Heat, temperature and heat-capacity tolerances are dimensionally separate.

## 2. Local execution and verification

Commands actually executed in the local workspace:

\`\`\`bash
python -m pytest -q
python -m compileall -q pta.py tests scripts
python scripts/run_pta_reference_cases.py
\`\`\`

Observed local test output: **12 passed**. \`compileall\` completed without error. JSON Schema Draft 2020-12 validation passed for all six calculation runs. These are local execution results; GitHub Actions has not yet been run at the point of this report.

Two input copies were checked against their source repository Git object hashes before calculation:

| Input | Git blob SHA-1 | Local SHA-256 |
|---|---|---|
| \`datasets/Shiraz-refinery-distillation-2016/processed/published-stream-table.csv\` | \`517449f5b97118bf472761694cd8baef8b596498\` | \`927506a5e973efa522fbd7628c68cb8c33213957c7d96dc14854ec64cec75e5d\` |
| \`datasets/Zawia-refinery-2026/processed/streams.csv\` | \`ab75cf4ec235c31723a4887d4d2b08a4b92519b0\` | \`afb2690547392bd15fb4012b8a729bd777b2145ed68f5f4f632a54facdff460b\` |

Both local Git blob hashes matched the files fetched from the connected repository. Generated JSON includes the input SHA-256, Git blob SHA-1, source reference, source class and column mapping.

## 3. Initial refinery calculations

### 3.1 Shiraz distillation preheat section (2016)

Input: seven published streams (five hot, two cold); source-reported optimum \`ΔTmin = 22.3 °C\`. The PTA input uses the source table's FCP and endpoints; the source Q column is not used as a model input.

| Metric | Result |
|---|---:|
| Total hot process duty from CP × ΔT | 25,813.089 kW |
| Total cold process duty from CP × ΔT | 25,812.816 kW |
| QHmin | 0.000 kW |
| QCmin | 0.273 kW |
| Maximum process heat recovery | 25,812.816 kW |
| Internal pinch candidates / zones | 0 / 0 |
| Heat identity residual | approximately 0 kW |

**Critical precision caveat:** the repository's Shiraz QA record reports sums of the printed source-Q fields as 25,813.2 kW hot and 25,813.4 kW cold, i.e. a +0.2 kW cold-minus-hot balance. Reconstructing duties from the printed FCP and endpoints gives a +0.273 kW hot-minus-cold balance. The sign of this very small net utility imbalance therefore changes with the printed field basis/rounding. It is not scientifically defensible to interpret 0.273 kW as a robust physical utility requirement. The case must retain a precision/source-basis flag; exact unrounded process data would be needed to settle the sign. The source Q values were calculated by the authors and are not independent duty-meter observations.

No internal zero-cascade pinch was identified at 22.3 °C. A terminal zero is not reported as a pinch. This is a result of the supplied table and implementation's stated boundary convention, not a claim that the published network has no thermal constraint.

### 3.2 Zawia catalytic naphtha reformer (2026)

Input: seven published Table 1 streams (three hot, four cold), with CP and endpoints in the archived transcription. Five sensitivity values are run at \`ΔTmin = 10, 15, 20, 25, 30 °C\`. The repository protocol's grid is used; these values are **not** represented as a source-reported optimum.

| ΔTmin (°C) | QHmin (kW) | QCmin (kW) | Heat recovery (kW) | Pinch point (hot actual / cold actual, °C) |
|---:|---:|---:|---:|---:|
| 10 | 4,158.104 | 3,640.845 | 4,469.398 | 210 / 200 |
| 15 | 4,255.414 | 3,738.156 | 4,372.088 | 215 / 200 |
| 20 | 4,352.725 | 3,835.466 | 4,274.777 | 220 / 200 |
| 25 | 4,450.035 | 3,932.777 | 4,177.467 | 225 / 200 |
| 30 | 4,547.346 | 4,030.087 | 4,080.156 | 230 / 200 |

For this source table, increasing \`ΔTmin\` by 5 °C increases QHmin and QCmin by approximately 97.311 kW and reduces maximum process heat recovery by the same amount. This is a deterministic sensitivity of the published stream-table calculation, not an observed operating response. The reported stream-duty consistency checks in the source QA file do not constitute independent sensor validation.

## 4. Important correction to the earlier Deep Research summary

The earlier summary claimed an NPTEL numerical benchmark had been reproduced and all implementation files committed, but it did not provide a verified numeric input/output pair or commit hashes. Direct inspection of the connected GitHub repository found no \`pta.py\`, PTA test module, output schema or PTA CI workflow at the inspected \`main\` head. Therefore those claims are not accepted as established evidence.

This implementation has not yet been cross-checked against an independently published numeric PTA benchmark. The 12 local tests include an explicitly hand-calculated analytical case, not an external literature benchmark. The archived 10SP1 directory's source \`mCp\` cells are blank; this implementation does not infer CP from Q/ΔT to manufacture a benchmark input. A separate eligible academic case with explicit source-supported CP/enthalpy inputs is still needed for external benchmark comparison.

## 5. Scientific limits and pending items

- The current code is constant-CP sensible-heat PTA only. It does not calculate exchanger matches, area, capital cost, fouling dynamics, or uncertainty probabilities.
- Shiraz and Zawia are published refinery case tables, not raw time-series Historian cohorts.
- Neither case supplies independent sensor-level Q validation for this run.
- Shiraz's tiny net utility sign is unresolved under printed precision.
- The three-case comparison planned in the protocol is not complete: only Shiraz and Zawia were run here; the Zawiya CDU case remains pending exact path/transcription verification and lineage selection.
- External academic numeric benchmark comparison and independent human review remain pending.
- GitHub Actions run IDs 50152701068 and 50152732437 were observed with conclusion `failure`. The retried run 50152732437 also concluded failure; its job step lists were empty (`steps=[]`/`steps=null`) and the log endpoint returned 404. The available evidence does not reveal whether the cause is runner allocation, repository Actions policy/billing, or workflow infrastructure. Do not attribute this to PTA code without logs; local tests must not be described as CI success.
- Industrial validation, fouling validation and temporal generalization remain blocked by missing raw historian series and independent measurement data.

## 6. Reproduction

From the repository root:

\`\`\`bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m compileall -q pta.py tests scripts
python scripts/run_pta_reference_cases.py
\`\`\`

The command regenerates \`CASE-RUNS-2026-12-18.json\` (six complete runs with interval cascades), \`CASE-SUMMARY-2026-12-18.csv\` and \`PROVENANCE-MANIFEST-2026-12-18.json\` under \`results/pta/\`. The case runner verifies the source CSV Git blob SHA-1 values before execution.


## Superseding update — third refinery case and source audit (2026-12-18)

- The source-hash-guarded runner now declares seven executions: one Shiraz case, five Zawia naphtha-reformer sensitivity points, and one Zawiya CDU 2026 case at ΔTmin=20 °C.
- The canonical Zawiya CDU input is `datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv`, Git blob SHA-1 `43756ac2f8000cfc8e6afa002b7a5a6ef28bee08`. Its expected PTA target reproduces the 2026 article: QHmin=23,457.156 kW; QCmin=10,882.814 kW; heat recovery=47,800.391 kW; pinch 126/106 °C.
- The existing summary CSV and provenance manifest still describe the earlier six executions. They have **not** been regenerated after adding the seventh execution; do not use them as the final seven-run batch record.
- A direct 2022/2024/2026 source-table crosswalk is complete. The 2024 and 2026 tables match at displayed precision. The 2022 C-1/C-2 source enthalpy entries conflict with its own CP×|ΔT| calculations; its reported QHmin is not reproducible from the published CP/T table. See `research-management/ZAWIYA-CDU-2022-2026-SOURCE-VERSION-CROSSWALK-2026-12-18.md`.
- The CI workflow path filters now include the CDU CSV. Latest run after that change: `50157358447`, failure; both matrix jobs had `steps=null` and `logs_url=null`. No code assertion failure is established. CI is still not passing/verified.
- PR #3 remains open, draft and unmerged. The 12 local tests/compile/schema results previously reported apply to the prior six-run state and are not a substitute for executing the updated seven-run script.


## CI retry and documentation correction — 2026-12-18

- Retried the failed GitHub Actions run `50157847677` (attempt 2). It again concluded `failure` for both Python matrix jobs: `tests (3.11)` job `154680403453` and `tests (3.12)` job `154680402585`.
- GitHub returned empty job-step lists (`steps=[]`) and the job-log download endpoint returned HTTP 404 (`BlobNotFound`). The run metadata confirms event `pull_request`, but does not expose a workflow step, test output, or runner-level diagnostic. Therefore this is still an infrastructure/Actions observability blocker; it is not evidence that the PTA tests passed or that a PTA assertion failed.
- The branch README was corrected to describe seven cases: one Shiraz baseline, five Zawia reformer sensitivity points, and one Zawiya CDU case. Verified documentation commit: `8b94351508f02eb0a8880c2b66dee84611b23e36`.
- The repository's summary CSV still contains six rows and the provenance manifest still describes the pre-CDU two-source run. No seven-run batch JSON or regenerated seven-run manifest has been verified or committed. This remains the next computational gate.
- PR #3 remains open, draft and unmerged. Do not merge until the seven-run artifacts are regenerated and validated, CI is diagnosable/passing, and independent review is completed.


## Independent published numerical benchmarks — 2026-12-18

- Added two explicit-stream-data numerical benchmark regressions in `tests/test_pta_literature_benchmarks.py`.
- NPTEL Tutorial-02, Problem 1 (ΔTmin=10 °C; seven streams): independent interval cascade gives QHmin=3,025 kW, QCmin=3,575 kW and shifted pinch=35 °C (hot actual 40 °C; cold actual 30 °C), matching the source's Table 4 and stated results. Source: https://archive.nptel.ac.in/content/storage2/courses/103107094/module4/lecture2/Problem%20Table%20Analysis.pdf
- Cornell Process Design example attributed to Towler & Sinnott (ΔTmin=20 °C; four streams): independent interval cascade gives QHmin=2,900 kW, QCmin=600 kW and shifted pinch=90 °C (hot actual 100 °C; cold actual 80 °C), matching the source's reported example. Source: https://design.cbe.cornell.edu/index.php?title=Pinch_analysis
- Both benchmark tables were manually re-evaluated with an independent interval-cascade calculation from their published Ts/Tt/CP values; expected targets and pinch temperatures agree exactly at the reported precision.
- The benchmark cases are academic teaching examples, not peer-reviewed industrial validation or refinery data. They validate arithmetic/implementation only; they do not validate refinery stream transcriptions or industrial performance.
- The new regression test file is committed, but its GitHub Actions execution is not yet verified. Run 50163022471 also failed with both jobs exposing empty steps and no logs URL.


## Seven-case local reproduction and benchmark test execution — 2026-12-18

- The runner now writes repository-relative input paths into each result, avoiding machine-specific absolute paths. The updated runner blob is `5884a547500a3e63a29b7bab962c819cbd08cdcd` and its local Git blob hash matches the branch file.
- Executed `python scripts/run_pta_reference_cases.py` locally from a workspace populated with the exact fetched branch versions of `pta.py`, the runner, original tests, schema and all three source CSVs. Exit code 0; seven result objects generated (Shiraz ×1, Zawia reformer ×5, Zawiya CDU ×1).
- All three source CSV Git blob SHA-1 guards matched exactly. The result JSON contains interval-level cascades and source metadata; its SHA-256 is `9b946291ae3a8e4894acb1e647c786fb6fc8a1efc01e5e3f48c8db0a0e43f4a7` and local Git blob SHA-1 is `0760d8fe2b78f32231b56eb43a5dbec4f91ee181`.
- Draft 2020-12 schema validation passed for all 7 result objects (0 validation errors). Full local pytest suite passed: **14 passed** (12 existing tests + 2 new literature benchmark tests). `compileall` completed with exit code 0.
- Maximum absolute energy identity residual across the seven cases: `3.637978807091713e-12 kW`.
- The seven-row summary CSV is committed and its Git blob SHA-1 matches the locally generated CSV exactly: `25805765bca5a3954d3bc0a4bf39cbab10a5d7c7`. The provenance manifest is also committed and its blob matches the locally generated manifest exactly: `07ee254c759d9e6e4cc15de9393905bd297da4a2`.
- The full interval-level batch JSON was generated locally and its hash is recorded in the manifest, but the JSON file itself is **not yet committed** to the branch. The workflow now uploads it as an artifact when a runner reaches the upload step.
- GitHub Actions run `50163111462` failed again for both matrix jobs with empty step lists, no log URLs and no artifacts. Therefore local execution/verification is successful, but GitHub-hosted CI remains unverified; do not conflate these statuses.


## Latest Actions check — 2026-12-18

- After the local seven-run verification and documentation updates, GitHub Actions run `50164063231` also concluded failure for both Python matrix jobs.
- Both jobs again returned `steps=null`, empty step lists on detail retrieval, and `logs_url=null`; the run has no workflow artifacts. This confirms the artifact-upload step was not reached. The cause remains undiagnosed and must not be attributed to the PTA code.
- Local seven-run execution, 14 passing pytest tests, compileall and schema validation remain verified independently of GitHub-hosted CI.
