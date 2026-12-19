# Research Management System

**Project:** Refinery Heat Integration, Fouling-Aware HEN Optimization and Data Reconciliation  
**Established:** 2026-12-16

## Purpose
This directory is the single operational control centre for the research. It prevents lost context, duplicated work, undocumented decisions, unsupported completion claims and confusion between measured, published, derived, simulated and synthetic data.

## Start every work session here
1. Read CURRENT-STATUS.md.
2. Open MASTER-CHECKLIST.md and identify the first open task in the active phase.
3. Read the relevant source, data, decision and experiment records.
4. Perform only work within the approved scope and dependencies.
5. Record exact outputs, evidence, methods, QA results and limitations.
6. Update CURRENT-STATUS, MASTER-CHECKLIST and CHANGELOG in the same work session.
7. Never mark DONE without evidence and acceptance criteria.

## Control documents
| File | Purpose |
|---|---|
| CURRENT-STATUS.md | Live dashboard, phase, blockers and next action |
| MASTER-ROADMAP.md | Scientific scope, phases, dependencies and gates |
| MASTER-CHECKLIST.md | Atomic tasks and acceptance criteria |
| EVIDENCE-REGISTER.md | Exact locations of data, code, sources and reports |
| DECISION-LOG.md | Scientific decisions and rationale |
| DATA-REQUEST-REGISTER.md | External data requests and response status |
| EXPERIMENT-REGISTER.md | Experiment and validation plan |
| CHANGELOG.md | Chronological record of changes |
| TEMPLATES/STEP-COMPLETION-TEMPLATE.md | Required completion report template |

## Status vocabulary
- NOT_STARTED: no evidenced work.
- IN_PROGRESS: work underway.
- BLOCKED: a named dependency prevents progress.
- NEEDS_REVIEW: output exists but has not passed review.
- DONE: acceptance criteria met and evidence linked.
- DEFERRED: postponed with recorded reason.
- NOT_APPLICABLE: outside scope with rationale.

DONE requires an existing output, recorded provenance, passed required checks, documented limitations and reproducibility or inspectability.

## Non-negotiable research-integrity rules
1. Never fabricate or silently fill missing values.
2. Preserve original source data; transformations create traceable new outputs.
3. Label values as measured, source-reported, transcribed, derived, estimated, simulated or synthetic.
4. A paper describing a dataset does not mean its raw file has been acquired.
5. Reusing derived inputs is not independent validation.
6. Benchmark reproduction is not industrial validation.
7. Prevent train/test, temporal and source leakage.
8. Do not count related publications as independent plants without a verified crosswalk.
9. Respect licences, confidentiality and redistribution restrictions.
10. Record failed attempts and unresolved discrepancies.
11. Link every reported result to data, code version, parameters and run record.
12. The checklist is the task-state source of truth; chat history is not a substitute.

## Existing repository records
This system supplements:
- ../DATA-ACQUISITION-TRACKER.md
- ../DATA-DICTIONARY.md
- ../DATA-SOURCES.md
- ../REMAINING-WORK-AND-VALIDATION-STATUS.md
- ../datasets/DATA-ACQUISITION-AND-QA-MASTER-LOG-2026-12-16.md
- ../datasets/normalized/ENERGY-BALANCE-AUDIT-RERUN-2026-12-16.md

Conflicts between records must be logged and reconciled, never silently overwritten.

## Repository inventory snapshot — 2026-12-17

- Tree snapshot and interpretation: inventory/REPOSITORY-TREE-SNAPSHOT-2026-12-17.md
- File inventory with Git blob SHA and duplicate IDs: inventory/REPOSITORY-FILE-INVENTORY-2026-12-17.csv
- Directory inventory: inventory/REPOSITORY-DIRECTORY-INVENTORY-2026-12-17.csv
- Machine-readable summary: inventory/REPOSITORY-INVENTORY-SUMMARY-2026-12-17.json
- Validator: ../scripts/validate_repository_inventory.py
## Dataset folder coverage scan — 2026-12-17

- Report: ../datasets/FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.md
- CSV inventory: ../datasets/FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv
- Coverage is presence-only and is not equivalent to scientific review completion.

## Scientific dataset QA follow-up — 2026-12-17

- Full repository-side QA follow-up: SCIENTIFIC-DATASET-QA-FOLLOW-UP-AND-CLOSURE-2026-12-17.md
- Current status: CURRENT-STATUS.md
- Evidence IDs EV-075–EV-079 record matrix, register, energy-balance, aggregate and source-evidence checks.
- Repository-side structural and available-source checks are closed for the audited scope; raw historian acquisition, source permissions, independent reviewer, source discrepancies, independent refinery validation and successful Actions execution remain open.

## Public refinery dataset suitability review — 2026-12-19

- Comparative source-fit decision: [PUBLIC-REFINERY-DATASET-SUITABILITY-REVIEW-2026-12-19.md](PUBLIC-REFINERY-DATASET-SUITABILITY-REVIEW-2026-12-19.md).
- EORC/Esfahan is accepted as published industrial fouling evidence, not raw Historian.
- Preem Part II's 31 published stream rows are accepted as a limited HEN source-table benchmark; the full-site workbook remains unacquired.
- Swedish 2020 is accepted for aggregate energy targeting only; the 212-row stream table is not publicly available in machine-readable form.
- EPA ICR is contextual facility/feed/emissions evidence, not exchanger-level HEN/fouling data.
- Algiers is a secondary published fouling case; OIL-019 is synthetic and test-only.
- No raw refinery Historian cohort or independent cross-refinery raw validation has been acquired.
