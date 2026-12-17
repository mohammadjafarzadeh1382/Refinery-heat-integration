# QA report — Zawiya CDU published stream-data version (2026)

**Audit date:** 2026-12-17  
**Scope:** nine published Table 1 streams and reported pinch targets; no raw Historian.

## Source and inventory
Ali et al. (2026), atmospheric distillation Unit 10 at Zawiya Refinery. Nine source streams: six hot and three cold. The published table is transcribed in streams/published-stream-table.csv; the independent arithmetic screen is in validation/stream-energy-balance-check.csv.

## Arithmetic checks
- All nine rows reproduce the source CP × |Ts−Tt| values to published precision.
- Maximum relative difference: 0.00003108% (C-1); C-2 difference is approximately 0.00001553%.
- The source reports a 0.014 kW difference between stream-data and utility-target balances and attributes it to rounded cold-stream CP values.

## Lineage and limitations
The article explicitly identifies the same Zawiya CDU as the 2022 study; the 2024 and 2026 nine-stream values match at published precision. These are publication versions of one plant case, not three independent refineries or operating campaigns. Preserve the 2022 C-1/C-2 discrepancies separately.
No raw Historian rows, timestamps, tags, composition, exchanger areas, U-values, fouling history or source workbook are supplied. TAC cannot be independently reproduced from the published cost assumptions. No explicit open redistribution licence was identified.

## Disposition
**ACCEPTED** for published pinch-target and stream-table version comparison with lineage caveats.  
**NOT ACCEPTED** as raw Historian or independent cross-refinery validation.
