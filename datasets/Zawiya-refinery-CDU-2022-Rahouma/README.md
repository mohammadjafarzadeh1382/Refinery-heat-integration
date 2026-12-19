# Zawiya CDU — original 2022 published stream-data version

## Primary source

Asma Almukhtar Rahouma, Nuha Almuktar M. Krir and Abduelmaged Abduallah (2022), “Optimizing Design of Heat Exchanger Network Grassroots for Crude Oil Distillation Unit at Zawia Oil Refining Plant,” *International Science and Technology Journal*, Volume 31, November 2022.

- Official PDF: https://www.stcrs.com.ly/istj/docs/volumes/Heat%20Exchanger%20Network.pdf
- Source: Table 1, printed page 6; Table 2 (reported utility targets and total utility), printed page 13.
- Study boundary: atmospheric crude distillation unit and preheat train at Zawia Oil Refining Plant; the article states the unit was built in 1974 and has 120,000 BPD capacity.
- The authors state that process data were extracted from refinery PFDs and plant data.

## Archived files

- `streams/published-stream-table.csv`: exact transcription of all nine Table 1 rows, preserving source stream labels, temperatures, CP values and signed enthalpy changes.
- `validation/stream-duty-reconciliation.csv`: non-destructive comparison of the source's stated `ΔH=CP(Ts−Tt)` formula against each printed duty.
- `validation/cross-source-stream-version-reconciliation.csv`: row-by-row comparison with the September 2024 Journal of Applied Science version and the 2026 Zawiya CDU version already stored in this repository.

## Important primary-source findings

1. **C-1 and C-2 contain material source-table inconsistencies.**
   - C-1: `CP×ΔT = 19,308.096 kW`, while the 2022 table prints `17,296.8 kW` (11.629% difference).
   - C-2: `CP×ΔT = 51,529.608 kW`, while the 2022 table prints `53,915.2 kW` (4.426% difference).
   - The 2024 paper prints approximately 19,308.09 and 51,529.60 kW for those same streams; the 2026 table in the repository matches those values.
   - Original 2022 values have not been overwritten. This may indicate a source-table correction/revision, but no author correction notice was verified.
2. The other seven stream duties agree with the source formula to within small printed-rounding differences.
3. The 2022 paper reports `QHmin=23,831.5 kW` and `QCmin=10,882.8 kW` at its selected `ΔTmin=20°C`.
4. The 2024 paper reports `QHmin=23,457.156 kW` and `QCmin=10,882.814 kW`; it states these data came from the crude distillation unit at Al-Zawiya Oil Refining Company.
5. The 2026 repository version reproduces the 2024 Table 1 stream values and the same utility targets. Treat 2024 and 2026 as matching published versions of the same stream-data set unless primary author evidence establishes a new plant measurement campaign.
6. Rahouma et al. (2022), Table 2, reports total utility=34,340 kW, but its own QHmin+QCmin values sum to 34,714.3 kW. The reported QHmin is 374.344 kW above the PTA result from the common printed CP/T inputs (23,457.156 kW); QCmin differs by only 0.014 kW. Preserve these source inconsistencies rather than modifying the 2022 source CSV.

## Research interpretation

These are three publications/data versions for the same Zawiya crude-distillation unit, not three independent refineries. Direct cross-version comparison shows all nine stream IDs, supply/target temperatures and CP values match at displayed precision; the 2024 and 2026 ΔH columns also match one another and CP·ΔT. The 2022 discrepancy is therefore confined to its published enthalpy entries and associated utility balance, not a demonstrated change in operating temperatures/CP or a new operating campaign:
- 2022 Rahouma et al.: original published version with two conflicting crude-stream duties (C-1, C-2).
- 2024 Rashed et al.: Table 1 values for all nine streams, including C-1/C-2 values consistent with CP·ΔT.
- 2026 Ali et al.: a further published version whose nine stream values match the 2024 table exactly.

Keep these versions separate in validation, preserve every source value, and do not average them. A formal reconciliation should seek an author-confirmed correction or the original process material/heat-balance workbook. This is a published-table comparison, not a raw historian export or an independent operating campaign.

## Limitations and reuse

The paper does not supply raw historian time series, row-level sensor identifiers, measurement/estimate flags, complete compositions or exchanger-by-exchanger instrument records. No explicit open-data licence was identified; retain full attribution and verify redistribution rights before republication.
