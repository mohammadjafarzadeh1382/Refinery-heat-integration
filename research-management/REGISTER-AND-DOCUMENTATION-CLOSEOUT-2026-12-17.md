# Register and documentation closeout — 2026-12-17

**Repository:** `Japharzadeh/Refinery-heat-integration`  
**Branch:** `main`  
**Baseline reviewed:** `26835e8a75427cc11a88317c4d3bcd9b8c02e043`  
**Disposition:** documentation and register reconciliation completed for the currently audited scope; external acquisition, independent review and infrastructure blockers remain explicitly open.

## 1. Scope and verified counts

The following repository files were read from GitHub at the reviewed baseline:

- `research-management/CURRENT-STATUS.md`
- `research-management/MASTER-DATASET-REGISTER.csv`
- `datasets/industrial-refinery-fouling/dataset-register.csv`
- `research-management/EVIDENCE-REGISTER.md`
- `research-management/DATA-REQUEST-REGISTER.md`
- `research-management/DATASET-COVERAGE-AUDIT-2026-12-17.md`
- `research-management/FIRST-LEVEL-DATASET-COVERAGE-RECONCILIATION-2026-12-17.md`

Verified register sizes at baseline:
- Master dataset register: **47 dataset records** (48 CSV lines including header).
- Industrial refinery fouling register: **9 evidence-family records** (10 CSV lines including header).
- First-level dataset directory inventory: **47 directories**; this is a folder count, not a count of independent datasets.
- The latest recorded coverage classification is 28 folders with review/QA artifacts, 16 README-only, 2 without a root README plus matching QA/review artifact, and 1 navigation alias. These are presence classes, not scientific acceptance grades.

## 2. Items closed in this documentation pass

| Item | Disposition | Evidence / action |
|---|---|---|
| P0-05 — evidence-register path reconciliation | **CLOSED for audited dossiers** | Added explicit evidence-register links for EPA/Swedish, Preem/REF-X, Brazil/Petrobras and this closeout. No assertion that every historical file has undergone a fresh scientific review. |
| P0-07 — baseline and commit traceability | **CLOSED for this review cycle** | Recorded the exact reviewed main-branch baseline SHA above; the closeout commit and subsequent file SHAs are retained in Git history. |
| Petrobras industrial register consistency | **CLOSED** | Corrected the fouling register summary from 52 to **70** source-evidence ledger rows, consistent with the committed ledger and validator. |
| EPA public-asset status wording | **CLOSED as a source-audit disposition** | The available-source audit is closed; missing workbooks, ACCDBs and docket attachment screening remain acquisition tasks, not hidden or marked complete. |
| Data-request register review | **CLOSED as an administrative review** | All 13 listed requests remain DRAFT / NOT SENT unless a sending receipt exists. No outgoing correspondence is claimed. |
| Dataset/folder count interpretation | **CLOSED** | The 47 first-level folders, 47 master-register records and 9 fouling-family rows are kept as distinct counts and must not be added together. |

## 3. Items deliberately NOT closed

These are genuine external, scientific or operational blockers. They remain open with explicit disposition; relabelling them CLOSED would be misleading.

### 3.1 Raw industrial data and permissions
- Rijeka: reported 61,170 five-minute observations; raw rows, tag dictionary and cleaning-event log not acquired.
- Brazil Soares 2025: reported 57,225 records; raw CSV confidential/not acquired.
- REF-X: 1,240-day/22-channel series and separate E04 series not acquired.
- Preem: full-site workbook and raw historian series not acquired.
- Swedish refinery: 212 stream rows not available as a complete machine-readable table.
- Suez: confidential supplementary Table S1 not obtained.
- Petrobras: raw historian, timestamps, cadence, tag dictionary and actual cleaning work orders not obtained.
- Algiers E101 CBA: 290-day raw series and native unit/tag crosswalk not obtained.
- EPA: Component 3 workbook, eight Component 4 companion spreadsheets, two standalone Component 2 ACCDBs and item-level non-CBI screening of docket attachments 0064–0069 remain unavailable/uncompleted.
- TUM mini-plant: metadata reviewed, binary not locally acquired; row-level QA remains blocked.
- Source-cell staging: not model-ready until source-specific adapters and provenance controls are complete.

No synthetic or digitized substitute has been relabelled as raw industrial data. No author, refinery, EPA or permissions request is recorded as sent without a verifiable receipt.

### 3.2 Scientific discrepancies and independent review
- PINCHCO Case 23 C10 remains quarantined pending source clarification.
- Zawiya 2022 C-1/C-2 source discrepancies remain preserved; no averaging or silent correction.
- Shiraz segment-level residuals and E129 grouping inference remain disclosed.
- Swedish 146 MW inventory difference is not a closed-network energy residual.
- Petrobras 25-versus-35 exchanger boundary and cross-publication tag/row overlap remain unresolved.
- Algiers E101 flow-unit/measurement-boundary conflicts remain unresolved.
- EPA Component 3 and Swedish source lineages do not create stream-level historian validation.
- A named independent second reviewer has not been appointed or documented. P0-06 therefore remains **OPEN / BLOCKED — reviewer nomination required**.
- Independent cross-refinery validation remains **NOT PERFORMED** because no qualifying raw refinery historian cohort is archived.

### 3.3 CI infrastructure
- The three latest Brazil/Petrobras/master-register Actions runs ended with runner assignment failure (`runner_id=0`, `steps=[]`). Validators did not execute. This is not a validator assertion failure and is not a PASS.
- Previously successful runs remain historical evidence only for their exact tested commits. They do not certify later commits.
- Re-run the affected workflows only after a functioning GitHub Actions runner is available; inspect job steps and logs before claiming success.

## 4. Governance disposition

| Control | Status |
|---|---|
| P0-05 evidence-path reconciliation | CLOSED for audited evidence packages; broader scientific re-review remains phase work |
| P0-06 named owner and independent reviewer | OPEN / BLOCKED — independent reviewer not appointed |
| P0-07 reviewed baseline and traceability | CLOSED for baseline `26835e8a75427cc11a88317c4d3bcd9b8c02e043` |
| Phase 1 repository folder coverage | INVENTORY RECONCILED; scientific/source completeness remains IN_PROGRESS |
| Phase 2 systematic literature review | IN_PROGRESS |
| Phase 3–6 model, fouling, reconciliation and optimization | NEEDS_REVIEW / NOT_STARTED as appropriate; no completion claim |
| Phase 7 independent industrial validation | BLOCKED / NOT PERFORMED |
| Phase 8 manuscript | NOT_STARTED |
| Phase 9 submission package | NOT_STARTED |

## 5. Acceptance rule for future closure

A row can be marked CLOSED only when its stated scope is met by a reproducible artifact, a verifiable source, or a documented reason that the task is no longer applicable. An unavailable external dataset may be marked `CLOSED_FOR_PUBLIC_SOURCE_AUDIT; ACQUISITION_BLOCKED`, but never `DATA_RECEIVED` or `VALIDATED`. A source discrepancy can be closed only by authoritative correction; otherwise it stays visible as an unresolved limitation.

## 6. Final result

The administrative reconciliation pass is complete for the listed files and known register discrepancies. The project is **not** fully closed: P0-06, raw-data acquisition, permissions, source discrepancies, independent industrial validation, and runner-dependent CI remain open. No new raw data, author response, permission grant, independent review or successful CI run is claimed in this closeout.


## Post-commit CI check — 2026-12-17

After the register commits, GitHub Actions created runs `50132554247` (master register) and `50132544242` (industrial fouling register). Both concluded `failure`; the returned job objects had `steps=null`, and the job-log download returned `BlobNotFound`. Therefore the validators' execution/result cannot be established. These runs are recorded as **CI EXECUTION UNVERIFIED / INFRASTRUCTURE OR LOG-AVAILABILITY FAILURE**, not as CSV assertion failures and not as PASS. The local structural inspection performed through the GitHub-returned text confirmed 20 columns across 47 master records and 10 columns across 9 fouling-register records; this is a structural check only, not a substitute for CI.
