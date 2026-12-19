# Manuscript workspace

**Working title:** Evidence-Aware Reproducibility and Heat-Integration Assessment of Published Refinery Cases  
**Branch:** `feature/pta-engine-v0.1`  
**Status:** Internal working drafts; not submission-ready.

## Draft sections

| Manuscript section | File | Status |
|---|---|---|
| 1. Introduction | [INTRODUCTION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md](INTRODUCTION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md) | Initial draft added 2026-12-19; author and source-page review required |
| 2. Materials and methods | [METHODS-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md](METHODS-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md) | Updated 2026-12-19 with restricted HEN formulation and solver-status protocol; final citation and technical review required |
| 3–4. Results | [RESULTS-DRAFT-PTA-CASE-REPRODUCTION-v0.1.md](RESULTS-DRAFT-PTA-CASE-REPRODUCTION-v0.1.md) | Updated 2026-12-19 with EXP-21 restricted HEN outcomes; figure/table freeze and cross-check against raw outputs remain |
| 5. Discussion | [DISCUSSION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md](DISCUSSION-DRAFT-EVIDENCE-AWARE-REFINERY-HEAT-INTEGRATION-v0.1.md) | Initial draft added 2026-12-19; numerical, source-page and independent technical review required |
| 6. Conclusions | Not yet drafted as a standalone section | Pending discussion and final scope lock |

## Central evidence and citation controls

- The canonical bibliography is maintained in [../references/references.bib](../references/references.bib).
- The machine-readable source register is [../references/references.csv](../references/references.csv).
- Claim-to-source mapping is maintained in [../references/CITATION-MAP.md](../references/CITATION-MAP.md).
- Research limitations, data-access status and validation gates are recorded under `research-management/`.

## Manuscript-wide claim rules

1. Count the 2022, 2024 and 2026 Zawiya CDU publications as one publication lineage, not three independent refineries.
2. Describe the eligible PTA cases as reproductions/calculations from published steady-state stream tables; do not call them independent industrial validation.
3. Treat the two educational PTA examples as numerical implementation benchmarks, not refinery validation.
4. Describe EXP-12/13 as displayed-precision sensitivity, not empirical uncertainty, confidence intervals or operating variability.
5. Keep PTA targeting, exchanger candidate screening and restricted HEN optimization as separate stages.
6. Report solver time limits without a primal incumbent as `NOT_SOLVED`; do not infer infeasibility.
7. Do not claim raw-Historian fouling prediction or temporal validation until the required raw series, tag crosswalk and maintenance-event records are obtained and audited.
8. Keep the manuscript Draft until independent technical review, bibliographic verification, figure production and author approval are complete.

## Immediate writing sequence

1. Reconcile the Methods and Results drafts with the latest archived EXP-21A–EXP-21L outputs and current solver statuses.
2. Freeze the case-level results tables and figure captions from committed machine-readable outputs.
3. Draft the Discussion around reproducibility, source lineage, precision sensitivity and the targeting-to-synthesis boundary.
4. Draft and verify the Abstract only after the Results, Discussion and Conclusions have been cross-checked.
5. Complete an independent source-transcription/equation review and final journal-specific formatting.
