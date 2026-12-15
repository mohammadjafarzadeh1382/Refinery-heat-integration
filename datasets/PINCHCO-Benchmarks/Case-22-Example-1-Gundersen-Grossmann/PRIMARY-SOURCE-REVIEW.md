# PINCHCO Case 22 — primary-source CP crosswalk

**Case 22 source:** Daniel Declercq, *Pinch analysis with crisscross optimisation prior to design*, publisher PDF: https://www.pinchco.com/images/site/case22-pinchanalysiswithcrisscrossoptimisation-2019_05_21.pdf, Table 1, PDF page 2.

**Independent heat-capacity-flow source:** PINCHCO Case 20, *Synthesis of Heat Exchanger Networks – A Comparison of Methods*, publisher PDF: https://www.pinchco.com/images/site/case20-synthesisofheatexchangernetworks-acomparisonofmethods-2016_09_23_v3.pdf, Table 20.1, Problem 1.

## Cross-source result

Case 22 Table 1 reports the six process-stream temperatures and heat duties but omits mCp. The same six-stream Gundersen–Grossmann Problem 1 dataset is reproduced in Case 20 Table 20.1, which explicitly reports mCp. The six stream IDs, supply/target temperatures and heat duties match exactly; the independently printed mCp values are 20, 80, 1075, 25, 30 and 80 kW/K for H1, H2, H3, C1, C2 and C3 respectively.

The Case 22 rows therefore remain direct CP·ΔT arithmetic checks, but the provenance must point to the Case 20 table for CP and the Case 22 table for Q and endpoint temperatures. The repository CSV header is renamed to `mCp_kW_K_reported_in_Case20_Table20_1`; no source values are changed.
