# Scientific dataset QA follow-up and repository-side closure — 2026-12-17

**Repository:** Japharzadeh/Refinery-heat-integration  
**Branch:** main  
**Scope:** follow-up to the 47-folder/62-QA-document inventory. This report records additional reproducible checks and corrections made against the current GitHub files. It does not claim that unavailable industrial observations, independent peer review, or external permissions were obtained.

## 1. Repository inventory and folder matrix

- 47 first-level directories under datasets/.
- 1,106 tracked files under datasets/: 1,090 inside first-level directories and 16 directly at datasets/ root.
- 47/47 first-level directories contain README.md.
- 62 QA-named documents exist across 46 first-level directories; the remaining industrial-case-studies directory is a qualitative case-study container with child documentation.
- The master dataset register contains 47 unique records and 20 columns. Its folder paths resolve. It represents 42 of 47 first-level directories; the five intentionally unrepresented paths are administrative/derived containers: independent-historian-validation, normalized, open-industrial-historian, raw-public-binaries and recovered-public.
- The coverage CSV was corrected to the exact field schema expected by scripts/validate_dataset_directory_coverage.py. An independent replay of its checks confirmed 47 unique directories, README flags, referenced QA/review paths, alias classification and non-negative counts.
- Sixteen files at datasets/ root are not included in the sum of per-folder counts; the matrix correctly describes the 47 child directories only.

## 2. Energy-balance and canonical data checks

### 2.1 Canonical 223-row table
The current core-streams-canonical-v1.csv contains 223 records and 25 columns. Replaying the classification rules in validate_normalized_streams.py yields:

| Classification | Rows |
|---|---:|
| PASS_ROUNDING | 130 |
| REVIEW_SMALL_MISMATCH | 2 |
| FAIL_MAJOR_MISMATCH | 1 |
| NOT_INDEPENDENT_CP_DERIVED_OR_UNAVAILABLE | 64 |
| NOT_INDEPENDENT_DUTY_DERIVED_OR_UNAVAILABLE | 23 |
| EXCLUDED_PHASE_CHANGE | 3 |
| **Total** | **223** |

The major discrepancy remains PINCHCO Case 23 C10 (13.0444%). The 64 CP and 23 duty rows are not independent checks; three phase-change services are excluded from sensible-heat CP×ΔT validation.

### 2.2 Separate 180-row provenance audit
A code review found the rerun script's DIRECT provenance allowlist omitted reported_source_CP_and_enthalpy_change. Nine Zawiya CDU 2026 rows had source-reported CP and enthalpy-change values and pre-existing direct-check statuses, but the script did not recompute them. The allowlist was corrected.

Independent recalculation of all 180 rows then matched the archived row-level output and all 19 dataset-summary records:
- 137 direct checks: 134 pass, 2 review, 1 fail.
- 42 derived/non-independent.
- 1 missing prerequisite.

This correction changed the validator's coverage, not source values. It does not change the Case 23 C10 quarantine or convert formula-derived quantities into independent validation.

### 2.3 Separate processed 223-row staging audit
The processed audit remains a distinct table and yields 207 pass, 10 review, 2 fail and 4 not_testable. It has a source_file for every row and does not assign a relative-error percentage to not_testable rows. Nynas phase/condensation exceptions, PINCHCO Case 23 C10 and Zawiya 2022 C-1/C-2 match the documented source-specific dispositions.

These three 223/180-row outputs have different schemas and denominators; they must never be combined.

## 3. Aggregate and integration-contract checks

- Suez ADU: five recalculation rows; the source-reported hot/cold reduction percentages reproduce the stored calculations (13.491228/11.690269% and 21.126771/19.682324%). The Table 4 conclusion-target differences remain disclosed.
- Swedish refinery: five aggregate reconciliation rows; 817, 817, 434 and 212 checks reproduce. The 146 MW inventory difference remains diagnostic only, not a closed network balance.
- Canonical data-integration contract: version 1.0.0; six fouling source families in the matrix; source-origin vocabulary, nonempty blockers/next actions, and common-time-series eligibility gates are consistent. All six remain gated from common time-series training.

## 4. Source-evidence ledgers checked

The source-evidence CSVs and corresponding assertion logic were independently checked for these families:

| Family | Evidence rows |
|---|---:|
| INA/MOL Rijeka | 16 |
| Japan four refineries | 35 |
| Polish CDU | 11 |
| Brazil Apio 2023 | 10 |
| Brazil Soares 2025 | 45 |
| Petrobras FoulingTR | 70 |
| Preem/US | 25 |
| REF-X hot end | 24 |
| TOTAL Normandy/Grandpuits | 24 |
| **Total source-evidence records** | **260** |

These are evidence-ledger records, not process observations. The Petrobras row PTBR-069 had a missing unit field; it was corrected to retain both figure-derived units (US$/bbl and kg_CO2/bbl) and the figure-digitization provenance. The source-evidence checks do not prove access to underlying raw data.

## 5. Evidence-register integrity

Duplicate evidence IDs in the register were reconciled. The Case 24 evidence remains EV-068 to EV-070; EPA/Swedish, Preem/REF-X, Brazil/Petrobras and administrative closeout are EV-071 to EV-074; the latest follow-up controls are EV-075 to EV-079. IDs are unique in the current register.

## 6. CI status and execution boundary

The master-register workflow run 50134520351 was retried (attempt 2). It again concluded failure with no executed steps and no retrievable job log. Therefore:
- The Python validators were not executed by GitHub Actions.
- This is not a demonstrated validator assertion failure.
- It is not a CI PASS.
- The structural and arithmetic results in this report are independent replays of the relevant assertions over the GitHub-returned text/CSV/JSON content, not a claim that the Python scripts themselves ran.

## 7. Remaining external/scientific blockers

1. No authorized raw refinery Historian cohort with timestamps, tag dictionary, quality flags and event/cleaning records is present for independent cross-refinery validation.
2. Rijeka, REF-X, Preem, Petrobras, Soares, Apio and Algiers raw datasets remain author/owner access requests; their published summaries must not be relabelled as raw data.
3. Full Swedish 212-stream table, Suez confidential supplement, EPA missing workbooks/ACCDBs and selected docket attachments remain unavailable or unreviewed at item level.
4. Source discrepancies remain open until an authoritative correction is obtained: PINCHCO Case 23 C10, Zawiya 2022 C-1/C-2, Shiraz segment residuals, Algiers unit/boundary conflicts and Petrobras 25-versus-35 exchanger lineage.
5. Licence/reuse status remains unresolved for selected restrictive or non-open sources. Repository presence is not redistribution permission.
6. A named independent second reviewer has not been appointed; P0-06 remains blocked.
7. Model implementation, data reconciliation/uncertainty, optimization, independent validation and manuscript review are separate research phases and are not closed by dataset QA.

## 8. Disposition

**CLOSED FOR CURRENT REPOSITORY-SIDE STRUCTURAL AND AVAILABLE-SOURCE QA:** folder coverage, matrix schema, register paths/IDs, the listed row-level arithmetic replays, selected source-evidence ledgers and evidence-register numbering.

**NOT CLOSED:** raw-data acquisition, permissions, independent review, authoritative resolution of source discrepancies, independent industrial validation, and successful GitHub Actions execution.

No synthetic or digitized substitute has been relabelled as raw Historian data. No external data request was sent and no author response or permission grant is claimed.
