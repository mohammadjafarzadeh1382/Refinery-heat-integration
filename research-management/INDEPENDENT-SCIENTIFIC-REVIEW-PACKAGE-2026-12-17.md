# Independent scientific review package — 2026-12-17

**Project:** refinery heat integration, fouling and process-data reconciliation  
**Repository:** `Japharzadeh/Refinery-heat-integration`  
**Review status:** NOT YET PERFORMED — reviewer not appointed  
**Purpose:** enable a genuinely independent researcher to audit the work without relying on the authors' summaries.

## 1. Independence and reviewer eligibility

The reviewer must be a named human researcher who:
- has relevant expertise in process integration/Pinch analysis, refinery heat-exchanger networks, fouling or industrial process data;
- did not create the audited dataset transcriptions, validation scripts or model outputs;
- has no undisclosed financial, supervisory or authorship conflict;
- can inspect the cited primary sources and the exact frozen repository commit;
- agrees to provide a written, attributable review.

A model-generated critique, the authors' own second pass, a coauthor's routine check, or a successful CI run is not an independent human review.

## 2. Review scope

The reviewer should assess these separate claims, not issue one blanket approval:

| Review module | Required examination | Acceptance evidence |
|---|---|---|
| R1 Source fidelity | table/figure/page mapping, units, rounding, transcription, source lineage | sampled cell-level cross-check with page/table references |
| R2 Data provenance | reported, digitized, calculated, simulated and synthetic labels | no category conflation; traceable transformations |
| R3 Energy and mass balance | stream duties, utility boundary, sign conventions, phase changes | independent recalculation and residual table |
| R4 Fouling physics | U, area, Rf/Rd, deposit thickness, cleaning/event semantics | equations, units and identifiability limitations checked |
| R5 Model validity | assumptions, parameter estimation, leakage, temporal split, uncertainty | reproducible critique of code and validation design |
| R6 Cross-case comparability | plant boundary, exchanger identity, operating basis, overlap | no unsupported merging/double counting |
| R7 Rights and ethics | licence, consent, anonymization, CBI/confidential data | release-safe disposition |
| R8 Manuscript claims | evidence supports each abstract/conclusion claim | claim-to-evidence matrix with overclaims identified |

## 3. Priority sample for the first independent pass

1. Normalized canonical stream table and 180-row energy-balance rerun.
2. PINCHCO Case 23, especially quarantined C10 and source/result discrepancies.
3. Zawiya CDU 2022 C-1/C-2 and related-case lineage.
4. Shiraz 2016 segment-level exchanger residuals.
5. Suez 2023 utility boundary and scenario discrepancies.
6. Swedish 212-stream aggregate boundary and missing row-level source.
7. Preem lineage and overlap limits.
8. Petrobras/Brazil 2011–2025 cohort separation and hydraulic Rf calculation.
9. Rijeka and REF-X availability/claim limitations.
10. Reproducibility scripts and workflow execution evidence.

The reviewer may reduce the sample only with a written rationale. The reviewer must not be asked to certify raw-data validation when no raw historian is present.

## 4. Materials to provide

- Frozen commit SHA and repository tree snapshot.
- Master dataset register, evidence register and data-request register.
- Dataset-specific SOURCE-REVIEW, QA-REPORT, validation CSVs and source references.
- Exact scripts/commands and dependency versions.
- Known discrepancies and quarantined records, including failed/review/not-testable rows.
- Licence and reuse register.
- Explicit statement that GitHub Actions attempts with no executed steps are unverified, not successful.

## 5. Required review output

The reviewer returns:
1. reviewer name, affiliation, expertise and conflict-of-interest declaration;
2. commit SHA and files actually inspected;
3. methods and independent calculations performed;
4. findings classified Critical / Major / Minor / Editorial;
5. exact file/row/source location for each finding;
6. correction recommendation and whether the issue blocks publication;
7. a claim-level verdict: Supported / Supported with limitation / Unsupported / Not assessable;
8. signed date and permission to archive the review.

## 6. Reviewer response form

### Reviewer identity and independence
- Name:
- Affiliation:
- Expertise:
- Conflict statement:
- Date:
- Commit reviewed:

### Findings
| ID | Severity | File/row/source | Finding | Evidence/calculation | Required action | Publication blocker? |
|---|---|---|---|---|---|---|

### Claim-level verdict
| Claim | Verdict | Limitation or evidence |
|---|---|---|

### Overall recommendation
- Acceptable for stated limited scope / Major revision / Not acceptable / Insufficient evidence.
- Conditions before resubmission:

## 7. Current gate status

- Named reviewer: NOT APPOINTED.
- Reviewer invitation: NOT SENT.
- Independent human report: NOT RECEIVED.
- Cross-refinery raw historian validation: NOT PERFORMED.
- Internal independent arithmetic checks: available for the explicitly listed datasets only; they do not satisfy R1–R8 as a whole.

No reviewer identity, approval, signature or external endorsement may be invented or inferred.
