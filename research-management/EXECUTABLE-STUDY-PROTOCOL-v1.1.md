# Executable study protocol — design v1.1

**Date:** 2026-12-17  
**Parent documents:** `RESEARCH-DESIGN-CHARTER-v1.md`, `COMPUTATIONAL-METHOD-SPECIFICATION-v1.md`  
**Status:** PRE-REGISTRATION DRAFT — no new model result is claimed.

## 1. Purpose

Translate the provisional research design into a reproducible sequence of analyses. The primary study is an evidence-aware, fouling-sensitive assessment of refinery heat-integration decisions. It does not claim access to a new raw refinery historian cohort, independent multi-refinery validation, or a novel universal fouling predictor.

## 2. Primary question and estimands

**Primary question:** How do documented source-data limitations, source conflicts and defensible operating/design assumptions affect calculated heat-integration targets and the stability of engineering conclusions across published refinery cases?

Primary estimands, calculated separately for each eligible case:
1. Minimum hot utility, (Q_{H,min}) (kW).
2. Minimum cold utility, (Q_{C,min}) (kW).
3. Maximum heat recovery under the PTA assumptions (kW).
4. Hot- and cold-side pinch temperatures (°C).
5. Change in each target across the declared ΔTmin grid relative to that case's own baseline.
6. Target range and rank/order changes across documented source-conflict scenarios.
7. Fraction of cases for which the qualitative decision (e.g., target direction or preferred scenario) remains unchanged under admissible scenarios.

Do not pool absolute MW values across differently sized plants as if they were comparable. Cross-case summaries use within-case normalized changes and report denominators.

## 3. Case eligibility gates

A case enters the **primary PTA analysis** only if all conditions hold:
- A defined process boundary and a traceable source version exist.
- Every included stream has hot/cold role, supply and target temperatures, and usable CP (kW/K) or source-supported enthalpy segmentation.
- Units and sign conventions can be normalized without guessing.
- No unresolved critical contradiction affects an included stream; quarantined rows are excluded and listed.
- The source transcription can be traced to a page/table/figure.

A case can enter a **secondary contextual analysis** when it has only aggregate energy targets or partial stream evidence. Such cases cannot produce reconstructed composite curves or independent stream-level validation.

A case can enter **fouling scenario analysis** only after its exchanger-specific input sufficiency audit passes. It enters **temporal validation** only with raw timestamped measurements, tag mapping, quality flags, maintenance/cleaning events, usage rights and a predeclared untouched test horizon. No currently identified case is assumed to pass this last gate.

### 3.1 Provisional case disposition

| Case | Intended role | Gate / limitation |
|---|---|---|
| Zawia naphtha reforming 2026 | Primary PTA candidate | Published stream table; reported CP and endpoints; no raw time series; confirm source boundary and equipment-count wording |
| Shiraz distillation 2016 | Primary PTA candidate | Stream-level calculations feasible; preserve exchanger-side residuals and do not treat calculated duties as independent measurements |
| Zawiya CDU 2026 lineage | Primary PTA candidate, version-aware | Treat 2022/2024/2026 as one lineage; preserve source-version conflicts; no independent replication claim |
| Kaduna VDU 2021 | Secondary/conditional PTA candidate | PFD-derived and source-calculated stream duties; use for method reproduction, not independent duty validation |
| Preem LYR | Context / partial stream analysis | Published subset only; do not imply complete refinery inventory |
| Swedish refinery 2020 | Aggregate context | 212 streams reported but full stream-level table unavailable in repository |
| Suez ADU 2023 | Aggregate scenario context | Confidential detailed stream table; compare only declared published aggregate boundaries |
| PINCHCO Case 23 | Quarantined stress test | C10 major source inconsistency; exclude from base case until resolved |
| REF-X 2020/2022 | Conditional fouling scenario | Published geometry/parameters; raw 1,240-day series unavailable; dynamic simulation only if all required model inputs are source-supported |
| Rijeka 2025 | Descriptive metadata only | 61,170 observations reported, raw series unavailable here; no time-series model fitting |
| TUM mini-plant | Software/data-pipeline auxiliary test only | Laboratory mini-plant, not refinery or fouling validation |

Final primary cases are not frozen until a row-level eligibility checklist is completed and independently reviewed.

## 4. Locked analysis sequence

### A — Source and lineage freeze
For each case, record DOI/URL, publication date/version, access date, source file hash where available, plant/unit boundary, lineage group, licence, table/page, and whether each field is measured-origin, source-reported, transcribed, source-calculated, project-calculated, simulated, aggregate or synthetic.

### B — Input qualification
1. Preserve raw transcription unchanged.
2. Normalize units into canonical fields while retaining original value/unit.
3. Check temperature direction and stream role.
4. Recalculate (Q_{calc}=CP,|T_s-T_t|) only for eligible sensible-heat streams.
5. Calculate the relative arithmetic discrepancy only when (Q_{source}
e0).
6. Mark the check as independent only when Q, CP and endpoints are independently reported.
7. Quarantine missing, contradictory, phase-change or boundary-incompatible rows; never impute missing CP, pressure, flow, enthalpy or timestamps.

### C — Baseline PTA
Run the published ΔTmin first when specified and reproducible. Then run ΔTmin = 10, 15, 20, 25 and 30 °C only where the stream data support a constant-CP PTA. Retain a case's source convention separately if it is not comparable with the grid.

For every run, export:
- shifted interval boundaries and active hot/cold streams;
- interval heat balance and unadjusted/adjusted cascade;
- (Q_{H,min}), (Q_{C,min}), recovered heat and pinch temperatures;
- cascade minimum/non-negativity and total-duty checks;
- excluded stream IDs and reasons;
- software version, input hash and scenario ID.

### D — Source-conflict scenarios
Only source-documented alternatives enter the principal epistemic scenario set. For each conflict, calculate:
- source version A;
- source version B;
- quarantined/excluded row result, where physically and mathematically admissible.

Do not select a preferred source value solely because it produces a more attractive energy target. Analyst-defined stress multipliers are a separate sensitivity class and must be labelled as such.

### E — Sensitivity and robustness
Primary sensitivity is deterministic:
- ΔTmin grid;
- documented source-version alternatives;
- documented rounding/interval bounds where available;
- one-at-a-time analyst-defined stress tests only as a separately labelled exploratory appendix.

Report absolute changes, within-case percentage changes, ranges, and any reversal in the ordering of alternatives. Do not report probability, confidence intervals, Monte Carlo distributions or Sobol indices unless joint distributions and dependencies are justified by evidence.

### F — Fouling coupling — conditional
Do not couple a fouling curve to a refinery HEN merely because both appear in the same paper. First verify exchanger identity, process side, geometry, fluid properties, operating conditions, initial resistance and parameter units. If REF-X input sufficiency is incomplete, report a bounded literature-parameter scenario or stop; do not reconstruct its unavailable 1,240-day measured series.

### G — Independent verification
Use academic HEN cases and published network examples as software regression tests. These establish algorithmic correctness within tested cases, not industrial validity. Keep the benchmark suite separate from the refinery evidence set. A second reviewer should independently inspect the final case transcriptions and the interpretation of source conflicts.

## 5. Predeclared decision rules

- **Include:** all primary PTA gate conditions pass.
- **Include with limitation:** calculation is possible but a disclosed non-critical limitation remains; results are labelled secondary.
- **Quarantine:** a critical source conflict, missing input or incompatible boundary can change the target and cannot be resolved.
- **Exclude:** no defensible stream-level or aggregate calculation can be made from the available evidence.
- **No independent validation claim:** unless a genuinely independent, untouched measured dataset and its provenance are available.

A result is described as **robust within the tested evidence envelope** only if its direction and decision classification remain unchanged across all predeclared admissible scenarios. This is not a probability statement and does not imply robustness outside the tested envelope.

## 6. Planned figures and tables

1. Evidence lineage and case eligibility flow diagram.
2. Case-level stream-data completeness/provenance matrix.
3. Source arithmetic QA and dependency classification table.
4. PTA energy-target plots by case and ΔTmin.
5. Source-conflict scenario range plots.
6. Within-case robustness and rank-reversal matrix.
7. Conditional fouling input-availability table and, only if eligible, fouling scenario outputs.
8. Claim-to-evidence matrix separating demonstrated results from unavailable validation.

## 7. Reproducibility and release requirements

- Every input dataset has a stable case ID, source reference, licence note and checksum where applicable.
- Every derived output is regenerated by a version-controlled script from committed inputs.
- Tests include at least one analytically hand-checkable case, a published academic benchmark, edge cases (equal temperatures, zero duty, duplicate boundaries, no active streams) and a case with quarantined rows.
- CI must show an actual workflow run with completed jobs and logs. A missing runner or absent job steps is **NOT EXECUTED**, never PASS.
- The final release includes environment/dependency versions, command-line instructions, input/output manifests and a limitations statement.
- No third-party copyrighted source table or restricted raw data is republished without permission/licence.

## 8. Stop/go gates before manuscript results

| Gate | Go condition | If not met |
|---|---|---|
| G1: novelty | Closest prior work mapped; defensible incremental contribution stated | Reframe question or stop |
| G2: case eligibility | At least three independent case lineages pass primary or clearly bounded secondary criteria | Narrow to method/reproducibility paper; no multi-refinery generalization |
| G3: PTA verification | Tests and independent benchmark comparisons pass | No numerical claims |
| G4: source uncertainty | All critical source conflicts are disclosed and scenario-coded | Quarantine affected case |
| G5: fouling | Input audit passes for the claimed analysis | Remove dynamic fouling claims |
| G6: validation | Validation tier accurately stated and data independence demonstrated | Restrict claims to verification/reproduction |
| G7: review | Independent technical review of data and code completed | Mark as internally reviewed only |

## 9. Current status

This protocol is a preregistration draft. It defines what will be done; it does not assert that the analyses have been run, that novelty is proven, that the case set is final, or that the model has passed tests.
