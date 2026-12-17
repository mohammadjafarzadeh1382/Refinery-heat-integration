# QA report — canonical normalized refinery/HEN stream layer

**Audit date:** 2026-12-17  
**Scope:** canonical 223-row stream/segment table and its source-basis energy-balance screening. This is a harmonization layer, not a new source dataset.

## Inventory and provenance
- Canonical table: 223 normalized records from 20 selected source files.
- Source records remain in their source-specific folders; this table is a derived view.
- Units are normalized only where a documented conversion exists; source units and source labels remain traceable.
- core-streams-validation-summary.csv is legacy/superseded; use stream-energy-balance-audit-summary-v2.csv and the dated rerun artifacts.
- The thermophysical-property coverage matrix distinguishes values present in sources from values archived locally.

## Energy-balance screen
The repository's staging report records:
| Result | Rows |
|---|---:|
| Pass (≤1%) | 207 |
| Review (1–5%) | 10 |
| Fail (>5%) | 2 |
| Not testable | 4 |
| **Total** | **223** |

The separate dataset-level summary shows direct source CP/Q checks only where both quantities are independently source-reported. Derived CP/duty, phase-change services and missing values are not counted as independent checks. PINCHCO Case 23 remains the principal material discrepancy: three rows exceed 0.1%, with C10 at approximately 13.0444%; preserve source values and keep it quarantined pending source clarification.

## Acceptance boundary
- **Accepted:** canonical schema and traceable normalization as a working research layer.
- **Not accepted:** as a physically homogeneous single-plant dataset, raw historian, or independently validated industrial training set.
- **Before model fitting:** verify units, timestamps, sensor corrections, fluid identity, boundary conditions, missingness and licence for each contributing source.
- CI/integrity results apply only to the exact run/commit recorded in the source audit; this report does not claim a new CI execution on the current commit.
