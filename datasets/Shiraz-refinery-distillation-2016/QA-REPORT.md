# Shiraz refinery distillation preheat train (2016) — source and engineering QA

**Source:** Khorshidi, Zare & Khademi (2016), *Analysis of Heat Exchanger Network of Distillation Unit of Shiraz Oil Refinery*.  
**PDF:** https://zenodo.org/records/1128147/files/10006068.pdf  
**Alternative publisher page:** https://publications.waset.org/10006068/analysis-of-heat-exchanger-network-of-distillation-unit-of-shiraz-oil-refinery  
**Review date:** 17 December 2026.

## 1. Scope and provenance

The article describes the preheat section of the distillation unit at Shiraz Oil Refinery. It reports five hot and two cold streams, six existing HEN schedule entries, no utilities in the existing threshold network, and an optimum `ΔTmin = 22.3 °C`. The authors state that temperatures and flow information were extracted from real operating data and that stream heat duties were calculated from those data. Therefore, the stream Q values are **author-calculated from operating inputs**, not independent duty-meter observations.

This is a published steady-state case, not raw Historian. No timestamps, sampling cadence, raw tag exports, row-level sensor uncertainty, composition or cleaning history are supplied.

## 2. Stream-table arithmetic

| Quantity | Value |
|---|---:|
| Stream rows | 7 |
| Hot / cold | 5 / 2 |
| Sum of published hot duties | 25,813.2 kW |
| Sum of published cold duties | 25,813.4 kW |
| Cold minus hot residual | +0.2 kW |
| Relative residual (vs hot total) | 0.000775% |
| Sum of six exchanger schedule duties | 25,813.2 kW |

For all seven streams, `FCP × |Ttarget − Tsupply|` reproduces the published Q to within 0.01683% relative difference. The 0.2 kW total hot/cold residual is consistent with printed precision. It is not evidence of independent energy measurement because Q was calculated by the authors from operating inputs.

## 3. Existing-network mapping

The six Table III schedule rows reproduce the published stream-duty totals:
- H1 → E101; H2 → E102; H3 → E103; H4 → E104 + E105; H5 → E129.
- C1 → E101 + E102 + E103 + E104; C2 → E105 + E129.
- H4's two exchanger duties sum exactly to its published 10,705.4 kW.
- C1's four exchanger duties sum exactly to 12,574.2 kW.
- C2's two exchanger duties sum to 13,239.0 kW versus published 13,239.2 kW (0.2 kW difference).

## 4. Exchanger-side temperature/duty inconsistency

A separate diagnostic applied each stream's published FCP to the terminal temperatures printed in Table III. Several individual exchanger-side duties do not match the exchanger Q, despite the overall stream and network duty totals reconciling closely. The largest absolute discrepancy is **1,156.9 kW** on the cold side of E104. The H4 hot-side residuals on E104 and E105 are approximately +224.47 and −224.31 kW, respectively, and largely cancel across the two H4 segments.

These are unresolved segment-level inconsistencies. They may reflect flow splitting, changing stream basis, schedule transcription, or other source-specific modelling choices; the article does not provide enough information to choose among these explanations. No temperature, FCP or duty was adjusted. Full side-by-side residuals are in `exchanger-side-duty-consistency.csv`.

The C2 temperature connection also changes from 164.4 °C at E105 outlet to 164.0 °C at E129 inlet (0.4 °C overlap/discontinuity); this is retained as printed.

## 5. LMTD, area and capital-cost reproduction

Using the Table III terminal temperatures:
- LMTD was recalculated for all six schedule rows.
- Area from `Q/(U × LMTD)` agrees with the reported area within 0.038 m² (maximum relative difference 0.0132%).
- For E101–E105, the reported capital costs reproduce the Table II formula `33,422 + 814 × A^0.81` to within about USD 0.02.
- E129 is different: applying the formula once to the grouped 690 m² gives about USD 195,637, not the reported USD 300,134.9. However, the figure labels **E129 A/B/C**, and `3 × [33,422 + 814 × 230^0.81]` gives USD 300,134.89, matching the reported cost to within USD 0.01.

This strongly supports interpreting the E129 Table III row as a grouped three-exchanger entry with 230 m² per unit and 690 m² total. The article text also says “six heat exchangers”; therefore the exact physical equipment count should be described as **six schedule entries, with E129 apparently grouping A/B/C**, rather than silently changing the source's count. The grouped interpretation is an arithmetic inference supported by Figure 2 and the cost formula, not a separately supplied equipment datasheet.

Detailed calculations are in `exchanger-design-cost-reproduction.csv`.

## 6. Source-field and metadata cautions

1. Table I's `h` column is printed with a `kW/m²°C` label and unusually large values (76.09–1,141.98). Preserve it literally; do not treat it as overall U.
2. Table III separately reports overall exchanger U in W/m²°C. These are distinct fields and are not merged.
3. The PDF's printed page numbers begin at 1269 and the stream table is printed on p.1270; the WASET bibliographic metadata also appears with a different page range (1277–1284). Use the source PDF's printed table/page identifiers and retain this metadata discrepancy pending publisher clarification.
4. The article states a threshold problem with no utilities in the existing network and an optimum `ΔTmin = 22.3 °C`; this is a source-reported result, not a raw plant measurement.
5. The article's source/licence status does not establish an open redistribution licence. Cite the paper and verify permissions before public redistribution or commercial reuse.

## 7. Disposition

**Accepted for steady-state refinery HEN benchmark/regression use with explicit review flags.** It is useful for testing stream targeting, HEN topology, LMTD/area calculations and capital-cost reproduction. It is not suitable for dynamic fouling modelling, Historian validation or independent measured-duty validation. The segment-level exchanger-side temperature/duty inconsistency must remain visible in any model comparison.
