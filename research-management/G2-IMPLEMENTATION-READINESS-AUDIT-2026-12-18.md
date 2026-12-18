# G2 implementation-readiness audit — 18 December 2026

**Repository:** https://github.com/mohammadjafarzadeh1382/Refinery-heat-integration  
**Branch:** main  
**Purpose:** Verify that the three provisional primary steady-state PTA cases have traceable repository inputs and QA records before implementation.  
**Status:** PARTIAL PASS — repository artifact audit only. This is not an independent source-PDF re-transcription or final case freeze.

## 1. Audit method and boundary

The current `main` tree was inspected. For each provisional G2 case, the dataset README and QA report were read and the required stream-table / validation artifacts were identified. This audit checks repository readiness and the limits already documented in those files. It does not claim that source PDFs were independently re-read line by line in this audit, that an independent reviewer has approved the cases, or that a PTA model has been executed.

## 2. Case-by-case readiness

| Case | Repository inputs | Existing QA evidence | Critical limitations | G2 status |
|---|---|---|---|---|
| Zawia catalytic naphtha reformer (2026) | `datasets/Zawia-refinery-2026/processed/streams.csv`; `case-results.csv` | Seven stream rows (3 hot, 4 cold); published Q agrees with CP·|ΔT|; max reported relative discrepancy 0.00753% | Arithmetic consistency is not independent duty validation; no raw historian, timestamps, uncertainty or cleaning history; source equipment-count wording conflicts | READY FOR PTA IMPLEMENTATION WITH DISCLOSURE |
| Shiraz distillation preheat section (2016) | `datasets/Shiraz-refinery-distillation-2016/processed/published-stream-table.csv`; `existing-network-exchangers.csv` | Seven streams (5 hot, 2 cold); stream duty totals differ by 0.2 kW; LMTD/area and cost reproduction documented | Q values were calculated by source authors; exchanger-side residual reaches 1,156.9 kW; preserve the segment-level issue and do not claim independent measured duty | READY WITH ROW/SEGMENT QUARANTINE FLAGS |
| Zawiya CDU Unit 10 (2024/2026 publication version) | `datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv` | Nine streams (6 hot, 3 cold); arithmetic checks pass at printed precision | 2022/2024/2026 are one plant/unit lineage; 2022 C-1/C-2 conflicts remain; no raw historian, exchanger geometry or explicit redistribution licence | READY FOR VERSION-AWARE PTA; NOT AN INDEPENDENT SITE VALIDATION |

## 3. Lineage decision

The three primary PTA candidates represent three refinery/unit case studies: Zawia catalytic reforming, Shiraz distillation, and Zawiya atmospheric distillation. The Zawiya 2022, 2024 and 2026 publications are one CDU lineage and must not be counted as separate plants. The 2024 and 2026 stream tables match at published precision; the 2022 version's C-1/C-2 conflicts remain separately archived.

This supports a provisional three-case computational comparison only. It does not establish three independent raw historian campaigns or independent sensor-level duty validation.

## 4. Required work before freezing G2

- [ ] Re-open each cited primary source PDF and verify every included stream row against the original table, including sign, units, page/table, and transcription.
- [ ] Record the exact source PDF checksum or a documented reason it cannot be archived.
- [ ] Complete stream-by-stream boundary checks for utilities, splits, bypasses, recycle and phase-change services.
- [ ] Produce a frozen inclusion/exclusion CSV with a reason for every excluded or quarantined row.
- [ ] Implement and test the PTA targeting pipeline before reporting any newly calculated targets.
- [ ] Compare the implementation against source-reported targets and an analytically hand-checkable benchmark.
- [ ] Obtain independent technical review of the source transcriptions and case-boundary decisions.
- [ ] Resolve or explicitly retain the licensing/reuse status before public redistribution of any transcribed table.

## 5. Implementation order

1. Implement a deterministic constant-CP PTA targeting routine with declared ΔTmin, shifted temperatures, interval heat balances, cascade, minimum utilities and pinch temperatures.
2. Unit-test edge cases and energy conservation.
3. Run the Zawia reformer case first because its seven-stream table has directly reported CP and endpoints and no unresolved stream arithmetic discrepancy.
4. Run Shiraz with the exchanger-side inconsistency isolated from the stream-targeting calculation.
5. Run one Zawiya CDU version as the primary case and retain the alternative publication version as a source-version scenario.
6. Export machine-readable outputs, input hashes, software version, scenario IDs, logs and QA summaries.
7. Update the experiment register only after actual execution; a script or planned workflow alone is not a completed experiment.

## 6. Claims permitted after this audit

Permitted: the repository contains three traceable published refinery/unit stream-table candidates with documented QA and known source limitations; they are ready for a provisional PTA implementation subject to the checklist above.

Not permitted: final G2 closure; independent measured-duty validation; raw historian analysis; temporal fouling prediction; external multi-refinery validation; or a claim that the PTA implementation has already reproduced the published targets.

## 7. Repository files inspected

- `research-management/CASE-ELIGIBILITY-WORKSHEET-G2-2026-12-17.md`
- `research-management/EXECUTABLE-STUDY-PROTOCOL-v1.1.md`
- `datasets/Zawia-refinery-2026/README.md` and `QA-REPORT.md`
- `datasets/Shiraz-refinery-distillation-2016/README.md` and `QA-REPORT.md`
- `datasets/Zawiya-refinery-CDU-2026/README.md` and `QA-REPORT.md`

---
Audit integrity: this document records repository readiness, not new empirical results. All source values and pre-existing QA conclusions remain unchanged.
