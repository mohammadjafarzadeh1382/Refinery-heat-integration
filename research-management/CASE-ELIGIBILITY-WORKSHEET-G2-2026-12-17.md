# Case eligibility worksheet — design gate G2

**Date:** 2026-12-17  
**Status:** PROVISIONAL; not a record of completed final case selection.  
**Parent:** `EXECUTABLE-STUDY-PROTOCOL-v1.1.md`

## 1. Purpose and scoring rule

This worksheet applies the G2 gate case by case. No weighted quality score is used. A case must pass every mandatory condition for the intended analysis. Passing the PTA gate does not imply passing the fouling or temporal-validation gate.

Legend: **PASS** = evidence in the repository supports the condition; **PARTIAL** = usable with explicit scope restriction; **FAIL** = condition is not met; **OPEN** = not yet checked or requires reviewer decision.

## 2. Current evidence-based screening

| Case | Traceable source and boundary | Stream inputs usable for PTA | Independent duty evidence | Source conflicts / lineage | Provisional PTA decision | Fouling / temporal decision |
|---|---|---|---|---|---|---|
| Zawia naphtha reformer 2026 | PASS — source and unit identified | PASS — 7 streams, 3 hot/4 cold, CP and endpoints | FAIL — Q arithmetic consistency only | PARTIAL — equipment count wording differs | INCLUDE candidate with disclosure | FAIL — no raw time series or fouling history |
| Shiraz distillation 2016 | PASS — unit and preheat boundary described | PASS — 7 streams, 5 hot/2 cold | FAIL — Q author-calculated from operating inputs | PARTIAL — exchanger-side residuals up to 1,156.9 kW remain | INCLUDE candidate with segment-level flags | FAIL — no temporal/fouling data |
| Zawiya CDU 2026 lineage | PASS — Unit 10 boundary and source identified | PASS — 9 streams, 6 hot/3 cold; PTA target reproduced from 2026 table | FAIL — CP×ΔT consistency is not independent duty evidence | PARTIAL — 2022/2024/2026 version conflict retained; 2024/2026 matching version treated as one lineage | INCLUDE 2026 table for primary PTA; 2022 remains a separate source-version scenario | FAIL — no raw time series/fouling data |
| Kaduna VDU 2021 | PASS — VDU/PFD source identified | PARTIAL — 8 PFD-derived streams; source duties formula-defined | FAIL — no independent duty measurement | PARTIAL — TAC source values differ slightly | SECONDARY method-reproduction case only | FAIL — no temporal/fouling data |
| PINCHCO Case 23 | PASS — benchmark source identified | PARTIAL — C10 major discrepancy | FAIL — not an industrial measured-duty validation | FAIL for base case — C10 13.04442% discrepancy | QUARANTINE C10; stress-test only | Not applicable |
| Preem LYR subset | PARTIAL — unit subsets, not full refinery | PARTIAL — 31 published rows | FAIL — historical process-data basis, not raw tag series | OPEN — overlap/crosswalk to related sources | Supplementary only pending boundary crosswalk | FAIL — no raw historian cohort |
| Swedish refinery 2020 | PASS — site-wide source identified | FAIL — detailed 212-row table unavailable | FAIL — aggregate values only | PARTIAL — site inventory/target boundary limitations | Aggregate context only | FAIL — no exchanger time series |
| Suez ADU 2023 | PASS — unit and scenario source identified | FAIL — detailed stream table confidential/unavailable | FAIL — aggregate scenario values only | PARTIAL — published scenario balance differences retained | Aggregate scenario context only | FAIL — no raw series |
| REF-X 2020/2022 | PASS — paper lineage and modeled train identified | Not a PTA stream case | FAIL — raw 1,240-day series unavailable | OPEN — full variable/parameter sufficiency audit | Not applicable to primary PTA | OPEN — model-input audit required; no temporal validation |
| Rijeka CDU 2025 | PASS — study and unit described | Not a published complete PTA stream table | FAIL — descriptive statistics only | PARTIAL — raw 61,170-row file author-request-only | Not a PTA case | FAIL until authorized raw series received |
| TUM mini-plant | PASS — laboratory source/archive verified | Not a refinery PTA case | Not applicable | PASS for archive provenance; wrong domain for core claim | EXCLUDE from industrial case set | Auxiliary parser tests only; no refinery fouling validation |

## 3. G2 decision

The evidence currently supports **three provisional refinery stream-table cases for primary steady-state PTA reproduction**:
1. Zawia naphtha reformer 2026.
2. Shiraz distillation 2016.
3. One selected publication version of the Zawiya CDU lineage.

Kaduna VDU remains a secondary algorithm-reproduction case because its source duties are formula-defined from CP and temperature differences. It must not be counted as an independent duty validation.

This is a three-case computational comparison, not three independent raw Historian datasets. The first three cases represent three different published refinery/unit case studies; source independence and operational independence are not demonstrated at historian level.

## 4. Required checks before freezing the case set

- [ ] Verify source transcription file paths and exact commit hashes for all three primary candidates.
- [ ] Re-open the source PDFs and independently verify every included stream row, units, and table/page citation.
- [ ] Verify case boundaries and whether any stream represents a utility, bypass, split, recycle or phase-change service.
- [ ] Produce a case-specific exclusion list and freeze it before running the PTA.
- [ ] Choose one Zawiya CDU publication version for the main run; retain earlier versions only in the source-version scenario.
- [ ] Obtain independent technical review of the transcription and case-boundary decisions.
- [ ] Confirm licence/reuse terms for every source and derived transcription before public release.

## 5. Claims allowed at this stage

Allowed:
- reproducible calculation of steady-state PTA targets from published stream tables, where the case-specific gate passes;
- arithmetic consistency checks and source-dependency classification;
- comparison of source versions and explicit uncertainty scenarios;
- algorithm verification against academic HEN benchmarks.

Not allowed:
- raw refinery Historian analysis;
- independent sensor-level energy-balance validation;
- longitudinal fouling prediction or cleaning-event validation;
- independent multi-refinery time-series validation;
- claims that all three cases are fully independent operating campaigns;
- generalization to all refineries without a wider, representative evidence base.

## 6. Gate outcome

**G2 = PROVISIONAL GO for implementation of the steady-state PTA pipeline, subject to the checklist in Section 4.**  
**G4/G5/G6 remain open:** source uncertainty implementation, fouling input sufficiency and validation-tier declaration must be resolved before final manuscript claims.

This worksheet is a screening snapshot. A later source re-check or independent review may change a case's disposition; all changes must be versioned.


### Zawiya CDU version selection update — 2026-12-18

- Selected Ali et al. (2026) as the canonical PTA input because its Table 1 contains all nine streams and Table 2 reports reproducible targets.
- PTA at ΔTmin=20 °C reproduces QHmin=23,457.156 kW, QCmin=10,882.814 kW and 126/106 °C pinch temperatures.
- Rahouma et al. (2022) remains a separate source version with QHmin=23,831.5 kW; the 2026 article attributes the approximately 374.4 kW difference to different stream data/net balance.
- Rashed et al. (2024) and Ali et al. (2026) share the same target values and are not counted as independent cases.
- Detailed QA: `datasets/Zawiya-refinery-CDU-2026/validation/PTA-REPRODUCTION-QA-2026-12-18.md`; full audit: `research-management/ZAWIYA-CDU-2026-PTA-SOURCE-AND-VERSION-AUDIT-2026-12-18.md`.
- Independent transcription review and row-level 2022/2024/2026 crosswalk remain OPEN.
