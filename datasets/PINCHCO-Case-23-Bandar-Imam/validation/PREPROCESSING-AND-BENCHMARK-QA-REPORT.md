# PINCHCO Case 23 — primary-source re-extraction and scientific QA

**Audit date:** 2026-12-17  
**Dataset:** Bandar Imam Aromatics Plant — PINCHCO Case 23  
**Author shown in source:** Daniel Declercq  
**Primary source:** https://www.pinchco.com/images/site/case23-benchmarksolutionforthebandarimamaromaticsplant.pdf (13 pages)

## 1. Scope and classification

This is a published steady-state process-integration / heat-exchanger-network (HEN) benchmark. The PDF says the Bandar Imam Aromatics Plant was an existing plant but was studied as a grass-roots project with simplifying assumptions. It must not be described as a complete operating historian, real-world time series, raw measurement archive, or fouling dataset.

This audit rechecks Table 23.1, recomputes all 16 process-stream heat duties using Q = mCp × |Ttarget − Tsupply|, checks the aggregate process/utility balance, and transcribes Tables 23.2–23.4 and Figures 23.2–23.10 into structured files. No source value is silently changed.

## 2. Source-preserving artifacts

| Artifact | Coverage | Disposition |
|---|---|---|
| processed/streams.csv | 16 source-reported process streams (6 hot, 10 cold), Table 23.1 | Existing values retained; independently rechecked |
| processed/utilities.csv | Flue gas, steam and cooling water; unit-cost assumptions, Table 23.1 | Existing values retained; independently rechecked |
| validation/stream-duty-reconciliation.csv | 16 row-by-row calculations, signed/absolute residual and percent mismatch | New calculated audit file; never overwrites source values |
| processed/network-results.csv | Table 23.2, Figure 23.2, Table 23.3 (8 rows), Figures 23.3–23.10 (8), Table 23.4 (12 comparisons) | 30 source-result records |
| validation/PREPROCESSING-AND-BENCHMARK-QA-REPORT.md | Source, units, discrepancies, energy balance, networks and acceptance criteria | This audit |
| scripts/validate_pinchco_case23.py | Reproducible checks of original CSVs and derived transcriptions | New Python validator |
| .github/workflows/validate-pinchco-case23.yml | CI validation | New workflow |

The PDF is linked, not mirrored. A public URL alone does not establish an open redistribution licence for the PDF or the extracted tabular content.

## 3. Units, definitions and source formula

- Stream temperatures: °C.
- Heat duty: kW.
- Corrected U·f: kW/(m²·K), as printed.
- Heat-capacity flow mCp: kW/K.
- Utility costs: USD/(kW·year).
- Published annual heat-exchanger cost formula: 26,600 + 4,147.5 × A^0.6. The source text explicitly states exponent 0.6. The previous README transcription of 0.62 was incorrect and must be corrected.
- Steam utility duty is zero; the source narrative states that steam is not required at the selected flue-gas heating load of 8,700 kW.

For hot and cold sensible-heat streams, the magnitude of the temperature interval is used for this arithmetic check. This check is not a full HEN model and does not infer a corrected stream variable.

## 4. Row-level heat-duty reconciliation

For each stream, Qcalc = mCp × |Ttarget − Tsupply|. Relative mismatch is 100 × |Qcalc − Qsource| / |Qsource|.

| Stream | Source Q (kW) | mCp (kW/K) | ΔT (K) | Calculated Q (kW) | Signed residual (kW) | Relative mismatch |
|---|---:|---:|---:|---:|---:|---:|
| H1 | 29721.30 | 131.51 | 226.00 | 29721.26 | -0.04 | 0.00013% |
| H2 | 567108.10 | 1198.96 | 473.00 | 567108.08 | -0.02 | 0.00000% |
| H3 | 18926.00 | 378.52 | 50.00 | 18926.00 | 0.00 | 0.00000% |
| H4 | 18275.90 | 589.55 | 31.00 | 18276.05 | 0.15 | 0.00082% |
| H5 | 32401.60 | 186.22 | 174.00 | 32402.28 | 0.68 | 0.00210% |
| H6 | 70296.00 | 116.00 | 606.00 | 70296.00 | 0.00 | 0.00000% |
| C1 | 42280.50 | 119.10 | 355.00 | 42280.50 | 0.00 | 0.00000% |
| C2 | 71070.60 | 191.05 | 372.00 | 71070.60 | 0.00 | 0.00000% |
| C3 | 31744.40 | 377.91 | 84.00 | 31744.44 | 0.04 | 0.00013% |
| C4 | 54642.50 | 160.43 | 341.00 | 54706.63 | 64.13 | 0.11736% |
| C5 | 22060.90 | 1297.70 | 17.00 | 22060.90 | 0.00 | 0.00000% |
| C6 | 27530.00 | 2753.00 | 10.00 | 27530.00 | 0.00 | 0.00000% |
| C7 | 19739.00 | 197.39 | 100.00 | 19739.00 | 0.00 | 0.00000% |
| C8 | 12857.50 | 123.16 | 104.00 | 12808.64 | -48.86 | 0.38001% |
| C9 | 46646.30 | 95.98 | 486.00 | 46646.28 | -0.02 | 0.00004% |
| C10 | 4594.30 | 1997.50 | 2.00 | 3995.00 | -599.30 | 13.04442% |

### Row-level disposition

- 13 rows: PASS_WITH_ROUNDING under a 0.01% relative tolerance.
- C4: 64.13 kW absolute residual; 0.11736%. Minor source-level inconsistency.
- C8: 48.86 kW absolute residual; 0.38001%. Minor source-level inconsistency.
- C10: 599.30 kW absolute residual; 13.04442%. Major source-level inconsistency.
- No value is corrected or normalized. C10 remains quarantined for any validation that requires internally consistent Q, mCp and temperatures.

The source network diagrams repeat approximately 54,642 kW for C4 and 12,857 kW for C8, and repeat approximately 4,594 kW for C10. This confirms those labels were not introduced only by the repository CSV. These diagrams are from the same publication, however, and are not an independent measurement set.

## 5. Aggregate energy balance

Source-reported totals from Table 23.1:

| Quantity | Total |
|---|---:|
| Hot process-stream duty | 736,728.90 kW |
| Cold process-stream duty | 333,166.00 kW |
| Flue-gas heating | 8,700.00 kW |
| Steam heating | 0.00 kW |
| Cooling-water duty | 412,262.90 kW |

The aggregate balance is Qhot,process + Qheating + Qsteam = Qcold,process + Qcooling.

Left side = 736,728.90 + 8,700.00 + 0.00 = 745,428.90 kW.  
Right side = 333,166.00 + 412,262.90 = 745,428.90 kW.  
**Residual = 0.00 kW.**

This aggregate equality does not cancel the C4/C8/C10 per-row inconsistencies. A benchmark can balance globally while containing a mis-specified individual stream row.

## 6. Utility cost cross-check

Using Table 23.1 unit prices:

- Flue gas: 8,700 × 35 = 304,500 USD/y.
- Cooling water: 412,262.9 × 2.1 = 865,752.09 USD/y.
- Steam: 0 × 27 = 0 USD/y.
- Sum = 1,170,252.09 USD/y = **1,170.25209 kUSD/y**, consistent with Table 23.2's rounded **1,170 kUSD/y**.

The Table 23.2 investment cost of 6,635 kUSD/y is retained as source-reported. The source formula depends on individual exchanger areas; aggregate area alone is insufficient to reconstruct the sum of area-dependent costs without the unit-by-unit area vector. Do not back-calculate it using an equal-area assumption and claim exact reproduction.

## 7. Network synthesis and benchmark results

### Table 23.2 — pinch-analysis target

The source reports vertical area 28,414 m², criss-cross area 28,328 m², utility cost 1,170 thousand USD/year, 19 minimum units for segregated systems at the pinch (17 for a single system), investment cost 6,635 thousand USD/year and total cost 7,805 thousand USD/year. The grid diagram contains 32 integration bands; an LP on the unreduced grid generates 153 heat-exchanger units before simplification. The pinch is caused by hot stream H2. The selected flue-gas heating load is 8,700 kW; steam is not required.

### Table 23.3 — one-heater and two-heater scenarios

The source contains eight summary rows, four for one heater and four for two heaters, all with 18 exchangers and 0–3 splits. They are transcribed in processed/network-results.csv. The lowest listed total cost is the two-heater / 3-split case at 6,646.03 thousand USD/year (9,794 kW heating; 30,715 m² area). The one-heater / 3-split table row is 6,657.97 thousand USD/year.

The source notes that two-split networks have the lowest heating loads and areas but do not have the lowest total annual cost. It also reports best-design average targeted area of 1,559 m², actual average area 1,706 m² and standard deviation 3,550 m², indicating a highly unequal exchanger-area distribution.

### Figure 23.3 versus Table 23.3 — unresolved discrepancy

Figure 23.3 reports 8,714 kW heating, 30,683 m² area, 1,170.77 kUSD/y energy cost, 5,492.40 kUSD/y capital cost and 6,663.17 kUSD/y total cost (18 exchangers, 3 splits).

The corresponding Table 23.3 one-heater / 3-split row reports 8,717 kW, 30,702 m², 1,170.88 kUSD/y, 5,487.08 kUSD/y and 6,657.97 kUSD/y (18 exchangers, 3 splits).

Both representations are preserved as separate records. The publication does not identify which representation, if either, is a corrected version. The discrepancy is not silently reconciled.

### Figures 23.3–23.10 and Table 23.4

The eight Figure headers are transcribed as individual network records, not collapsed into the eight Table 23.3 summaries. Table 23.4's twelve published literature-comparison rows are separately transcribed. For the first two literature rows, area is printed as n.a.; utility and capital-cost components are not separately reported. Table 23.4 reports heating in MW, whereas Figures 23.3–23.10 and Table 23.3 report kW; the source units are retained in a dedicated field.

## 8. Source inconsistencies and limitations

1. C4 and C8 show small but nonzero source-level duty-vs-mCpΔT discrepancies; C10 shows a major 13.04442% mismatch.
2. The diagrams repeat the same duty labels and cannot serve as independent data.
3. Figure 23.3 header and Table 23.3 first row disagree materially despite both describing an 18-unit, 3-split one-heater configuration.
4. The exponent in the annual HEX formula is 0.6, not 0.62; the source text on the following page explicitly states 0.6.
5. The annual capital cost is area-dependent at individual exchanger level. The source's aggregate area is not sufficient to reproduce the sum without each exchanger's area.
6. Table 23.4 heating loads are in MW; other tables/figures use kW.
7. This is a steady-state benchmark, not a time series; no timestamps, plant tag dictionary, calibration, uncertainty, cleaning events, fouling resistance or long-term production data are included.
8. The 32 integration bands and 153 LP-generated heat exchanger units are intermediate grid/match counts, not the final simplified network exchanger count.
9. The source does not establish global optimality of the final HEN.

## 9. Acceptance status

- Table 23.1 transcription reviewed against primary PDF: PASS_FOR_SOURCE_TRANSCRIPTION.
- 16 row-wise heat-duty checks: 13 PASS_WITH_ROUNDING / 2 MINOR_SOURCE_MISMATCH / 1 MAJOR_SOURCE_MISMATCH.
- Aggregate process/utility energy balance: PASS (0.00 kW residual).
- Table 23.2–23.4 and Figure 23.2–23.10 source-result transcription: COMPLETE; one Figure23.3/Table23.3 mismatch preserved.
- Independent LP/HEN synthesis, exchanger-match and network-topology reproduction: NOT COMPLETED.
- C10: QUARANTINED_FOR_ROW_LEVEL_VALIDATION; C4/C8: SOURCE_MISMATCH_RETAINED.
- Suitability: attributed steady-state HEN benchmark; NOT_HISTORIAN; NOT_FOULING; NOT_INDEPENDENT_INDUSTRIAL_VALIDATION.

## 10. Reproducibility

Run python scripts/validate_pinchco_case23.py. A dedicated GitHub Actions workflow runs the same checks when Case 23 source, QA or validation scripts change.

## Primary source

Daniel Declercq, PINCHCO, Case 23 — Benchmark Solution for the Bandar Imam Aromatics Plant, 13-page PDF: https://www.pinchco.com/images/site/case23-benchmarksolutionforthebandarimamaromaticsplant.pdf
