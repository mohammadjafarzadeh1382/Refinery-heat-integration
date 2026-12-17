# PINCHCO Case 24 – Crude Fractionation Unit

**Source PDF:** https://www.pinchco.com/images/site/case24-benchmarksolutionsforacrudefractionationunit.pdf

**Dataset type:** published steady-state HEN benchmark. The PDF contains 21 pages.

## Files
- `processed/streams.csv`: all 13 process streams transcribed from Table 24.1 (11 hot, 2 cold).
- `processed/utilities.csv`: heating and cooling utility records and unit cost assumptions.
- `processed/network-results.csv`: 23 source-result records from Tables 24.2–24.4 and Figure 24.5 (including all 18 Table 24.3 comparisons).
- `processed/reduced-grid-bands.csv`: 15 source rows (13 streams plus 2 utilities) from Table 24.4.
- `validation/stream-duty-reconciliation.csv`: independent mCp × ΔT check for all 13 process streams.
- `validation/PREPROCESSING-AND-BENCHMARK-QA-REPORT.md`: full method, calculations, source limitations and acceptance boundary.
- Original PDF is linked above; its binary is not mirrored. Its explicit redistribution licence was not established.

## Units
Temperatures °C; heat duties kW; shift values K; corrected (U f) in kW/(m² K); heat-capacity flow rate kW/K. Cost assumptions USD/(kW·year). HEX-unit cost: 25,000 + 55.0 × Area USD/year.

## Source-reported benchmark
Pinch at 210 °C (MCR); heating 20,375 kW; cooling 8,593.98 kW; criss-cross area 12,943.94 m²; annual total cost 3,285.36 thousand USD/year. These are source-reported values, not independently reproduced results.

## Verified QA
- 13 process streams: 11 hot, 2 cold; max |mCp × ΔT − Q| = 0.05 kW (passes 0.1 kW tolerance).
- Aggregate process/utility balance = −0.02 kW (passes 0.1 kW tolerance).
- Annual utility cost = 2,123.4398 kUSD/y; area/investment cost = 1,161.9167 kUSD/y; total = 3,285.3565 kUSD/y, matching Table 24.2 within printed rounding.
- Tables 24.2–24.4 and Figure 24.5 were transcribed. No-EMAT and EMAT=10°C results remain separate groups.
- Dedicated CI [50046880287](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50046880287) completed SUCCESS.

## Status
Source re-extraction, stream/aggregate balance and Table 24.2 cost checks: PASS. Full HEN synthesis and match-level independent reproduction remain open under P7-02; no global-optimality, historian or fouling-data claim is made.
