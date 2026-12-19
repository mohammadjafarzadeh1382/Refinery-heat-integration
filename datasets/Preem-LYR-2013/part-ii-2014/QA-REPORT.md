# Preem LYR Part II (2014) — stream-table transcription QA

**Review date:** 17 December 2026  
**Source:** Åsblad et al. (2014), *Pinch analysis at Preem LYR II — Modifications*, Chalmers University of Technology.  
**Public source PDF:** https://publications.lib.chalmers.se/records/fulltext/198580/198580.pdf  
**Rights:** The report is copyright-protected; no open redistribution licence was identified. These transcriptions are retained for internal research traceability only. Do not publish/repackage the table extracts without checking permissions.

## 1. Scope and source lineage

The 2014 report explicitly identifies itself as Part II of *Pinch analysis at Preem LYR* (2013). It states that Part II uses the stream data collected during Part I. The inventory was based on PFDs, process-information-system screenshots, internal studies and process-engineer input; the screenshots were taken on 23 April 2010 during a stable operating case. The 2014 tables are therefore a published subset of the same historical Preem LYR inventory, not an independent campaign or a new time series.

The 2020 Swedish refinery paper cites the 2013 Preem LYR report as reference 44 and this 2014 Part II report as reference 45 (printed p. 28); this establishes that the 212-stream case is the same Preem LYR site lineage, not a separate refinery. The 2020 study describes 212 hot/cold streams collected mainly in 2008 (Section 2.2, printed p. 7), whereas Part I documents screen dumps dated 23 April 2010 and inventory work in November–December 2011. Site identity is established, but the 212-row table's identity with the Part I workbook and exact snapshot overlap are not. Do not count these publications as independent refinery sites/campaigns or merge the row sets without a stream-ID/date crosswalk.

## 2. Transcribed source tables

| Source table | Unit | Rows | Hot | Cold | Source page |
|---|---|---:|---:|---:|---:|
| Table 5 | ICR 810 | 19 | 12 | 7 | 18 |
| Table 6 | MHC 240 | 12 | 8 | 4 | 27 |
| **Total** | **two units** | **31** | **20** | **11** | — |

Files:
- `ICR-810-table-5-stream-transcription.csv`
- `MHC-240-table-6-stream-transcription.csv`

The source-literal stream descriptions, stream type, inlet temperature, target temperature and duty are preserved. No mass flow, Cp, composition, pressure, exchanger area, U-value, timestamp, fouling resistance or cleaning event has been inferred.

## 3. Arithmetic screening (not an energy-balance closure claim)

| Unit | Hot duty sum (MW) | Cold duty sum (MW) | Hot minus cold (MW) |
|---|---:|---:|---:|
| ICR 810 | 239.5 | 178.6 | +60.9 |
| MHC 240, including flue-gas row | 138.3 | 111.6 | +26.7 |
| MHC 240, excluding flue-gas row | 132.2 | 111.6 | +20.6 |

These are arithmetic sums of the printed stream duties only. The report does not define these sums as a closed unit energy balance. The differences are therefore retained as **unresolved scope/reconciliation diagnostics**, not “corrected” by scaling, deleting streams or inventing missing duties. Before any energy-balance claim, the stream boundary and omitted heat sources/sinks must be established from the original inventory/PFDs.

## 4. Source-specific flags

1. **ICR stream-name discrepancy:** Table 5 prints `R-1802 to V-8102`; the report narrative elsewhere identifies the second reactor as `R-8102`. The table literal is retained. It is not silently corrected.
2. **MHC flue-gas row:** Table 6 includes `H-2401 Flue gas, after heater` (476 to 125 °C, 6.1 MW). The report later describes the flue-gas cooling segment as a *fictional cooler* used to screen waste-heat recovery, with 125 °C as an assumed minimum stack temperature. This row is therefore tagged as a calculated/potential source, not a measured process stream. The report also notes that some of this heat is already used to preheat combustion air in a common stack/air-preheater.
3. **Unit naming:** The report's section heading refers to “MHC 810”, while the specific unit and stream table are labelled “MHC 240”. The table's MHC 240 designation is preserved.
4. **Snapshot, not Historian:** the source inventory is a stable-operation snapshot from 2010-04-23; no time axis or event history is provided.
5. **No complete operating basis:** the report says the crude type and product mix at the time of collection were not available to the authors.
6. **No independent measurement validation:** the report notes instrumentation/property-estimation limitations and later compares pinch-violation totals with utility-target savings; differences are attributed to precision in extracted stream data.

## 5. Disposition

**Accepted for limited published steady-state case-study / algorithm regression use, with review flags.** The 31 rows are not the complete Preem LYR refinery inventory, not the 212-stream Swedish dataset, not raw Historian, and not independent validation. The 2013 full-site workbook remains unacquired. The 2015 HCU appendix transcription is a separate, smaller source extract from the same refinery and must not be added as independent plant coverage without stream-level lineage crosswalk.

## 6. Reproducibility

A deterministic validator checks:
- 19 ICR and 12 MHC rows;
- source units and source-table identifiers;
- numeric temperature/duty fields;
- hot/cold row counts;
- exact published hot/cold arithmetic sums;
- preservation and classification of the R-1802 label and MHC flue-gas screening row.

CI validates transcription integrity only; it does not establish physical balance closure or source permission for redistribution.


## 7. Cross-source ICR lineage with the 2015 HCU thesis

A subsequent row-level comparison against Murcia Mayo (2015), Appendix 9.1 Table 9.1, found a one-to-one match for all 19 ICR 810 stream rows. All 19 inlet and target temperatures agree after rounding the 2015 thesis values to the integer precision used in the 2014 report. 18/19 duties agree after rounding to 0.1 MW. The sole exception is 810-5B: 23.3 MW (2014) versus 23.36435 MW (2015), which rounds to 23.4 MW. The +0.06435 MW difference is preserved.

The crosswalk is `ICR-810-2014-vs-HCU-2015-LINEAGE-CROSSWALK.csv`. The two publications therefore represent the same 19-row ICR/HCU stream set, not independent datasets. The 2015 thesis additionally contains 32 temperature measurements and bounds, but no timestamps or historian cadence. The 2015 table is not merged into the 2014 CSV; both source versions remain separately traceable.
