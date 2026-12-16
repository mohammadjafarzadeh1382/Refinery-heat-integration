# QA report — continuous distillation mini-plant (metadata-only audit)

**Review date:** 2026-12-16  
**Dataset ID:** CONTINUOUS-DISTILLATION-MINIPLANT-2025  
**Status:** METADATA REVIEWED; BINARY NOT ACQUIRED; DATA-LEVEL QA BLOCKED.

## Completed source-level checks
| Check | Result | Boundary |
|---|---|---|
| Zenodo record identity and DOI | PASS | Public metadata verified |
| Zenodo version and publication date | PASS | v1, 17 November 2025 |
| Related journal article and DOI | PASS | Scientific Data 13, 1369 (2026), published 1 October 2026 |
| Zenodo licence | PASS | CC BY 4.0 |
| ZIP name, displayed size and MD5 | PASS as metadata | Actual bytes not downloaded; checksum not tested |
| Process-scenario description | PASS | Water, n-butanol/water, reactive OME |
| Sensor and actuator categories | PASS at article-description level | Exact channel inventory awaits archive files |
| Measurement-versus-derived flow distinction | PASS at article-description level | Exact column mapping awaits file inspection |
| Anomaly label semantics | PASS at article-description level | Exact CSV headers/row labels await file inspection |
| Time axis and preprocessing | PASS at article-description level | Actual timestamp behavior not tested |
| Material-balance loss statements | PASS as source-reported statements | Not recomputed from raw runs |
| Archive integrity and extracted file inventory | BLOCKED | No ZIP bytes available |
| Exact row counts, duplicates, gaps, missingness and ranges | BLOCKED | Payload not acquired |
| Per-experiment anomaly-window reconciliation | BLOCKED | CSV/YAML files not acquired |

## Source-version and metadata discrepancies
1. Zenodo describes 28 experiments and 630 hours; the 2026 article's indexed Background & Summary describes approximately 580 hours. Earlier preprint summary tables give 630 hours. Keep this unresolved until the exact v1 ZIP is inspected and each experiment duration is computed.
2. Zenodo lists the ZIP at 3.6 MB, while separate indexed snapshots show record-level data volume of 2.5 GB and 263.7 MB. These are different metadata observations and their relationship is not established.
3. The dataset record title and final journal article title differ slightly; both DOI citations are preserved.

## Scientific-use disposition
This dataset is suitable only as a supplementary laboratory time-series/anomaly-detection pipeline resource. It is not a refinery stream table, industrial Historian, HEN benchmark or fouling dataset. The article explicitly excludes slow degradation faults including coking, corrosion and fouling.

## Acquisition blocker
The official binary URL was attempted from the current runtime and could not resolve zenodo.org. This is an environment DNS/network limitation, not evidence that the file is unavailable on Zenodo. The raw ZIP has not been committed to GitHub. All data-dependent QA remains blocked.


## Verified metadata CI
- Run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49679854656
- Result: SUCCESS — Mini-plant metadata and optional archive gate.
- Tested commit: 3d59cd1fa76bc6a1cad7187a1ffe94be257751bf
- QA log artifact: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49679854656/artifacts/16945281538 (ID 16945281538).
- The log explicitly records BLOCKED because the ZIP is absent; the workflow verifies metadata and provenance manifests only. No checksum, extraction or row-level data checks are claimed.
