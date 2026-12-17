# PINCHCO benchmark archive — independent audit

## Coverage

- Case folders: 20
- Stream-table CSV files (including variants): 24
- Utility-table CSV files (including variants): 21
- Source/existing case CSV files: 47
- Derived Case 9 boundary/reconciliation CSV views: 3
- All case CSVs hashed: 50
- Stream rows across all stream-table variants: 198 (do not sum as independent streams)
- Unique direction/temperature/duty signatures within PINCHCO: 165 (exact source-value signature; not necessarily unique plant observations)

## Independent mCp × |ΔT| checks

- Directly source-reported mCp/Q pairs checked across CSV records: 101 (repeated variants are included; not an independent-plant count)
- Failed checks (>1% difference): 0
- Maximum absolute relative difference: 0.05714286%
- Rows without directly reported mCp: 92
- Isothermal/phase-change rows excluded from sensible-heat checks: 5

Only source-reported mCp is used for independent energy-balance checking. Fields explicitly named as derived are not treated as independent measurements. Derived mCp=Q/|ΔT| is provided separately for screening and is not counted as validation.

## Case 9 process-boundary view verification

- Process-only rows: 7 (C1, C2, C3, H1, H2, H3, H6)
- Utility-related / cooling rows: 5 (C4, C5, CW, H4, H5)
- Enhanced mCp/Q checks: 12; maximum relative difference 0.01445087%.
- Legacy compact C4: 54.87 kW; enhanced corrected C4: 493.21 kW. Both source versions remain preserved separately.

## Important source and boundary warnings

- Case 6 MAGNETS: source heat and U*f headers state MW-based units while narrative/utility loads are kW-scale. Source values are preserved; standardized kW use is not authorized until source units are resolved.
- Case 9 Castillo: conventional 11-row benchmark includes BFW/steam rows treated as process streams in older networks. Enhanced transcription classifies H4/H5/C4/C5 as utility-related and CW as utility. It also contains corrected BFW C4 duty 493.21 kW, whereas the compact legacy table has 54.87 kW; never merge these versions silently.
- Case 13 and Case 19 are mid-size/small scale variants with the same temperature topology and approximately 10:1 duties.
- Case 8 and Case 21 share the same four process streams but use different utility/optimization contexts.
- Case 15's mCp comes from a second PINCHCO source table (Case 4 Table 4.1), not Case 15 Table 15.1 itself.
- Case 25 utility costs are exceptionally high and unexplained in the source; retain only for sensitivity analysis.
- Case 26 Example 1 includes latent/isothermal streams; only two sensible streams are checked.
- Missing mCp, utility duty, currency or source property is left blank; no inferred value replaces the source.

## Utility-cost outliers

- Case-25-Faria-9-stream/utilities.csv / Heating: 566167.0 (source_units); source value retained and flagged for economic sensitivity.
- Case-25-Faria-9-stream/utilities.csv / Cooling: 53349.0 (source_units); source value retained and flagged for economic sensitivity.

## Dataset lineage / overlap

See cross-archive-lineage-review.csv and within-archive-overlap-review.csv. Repeated benchmark variants are retained as source variants but must not be counted as independent industrial plants or independent stream datasets.

## Data-quality flags

- Review flags: 0
- Critical flags: 0

## Disposition

PINCHCO files remain literature benchmark transcriptions, not plant historian datasets. The derived normalized view preserves original fields, records temperature conversions separately and does not infer missing mCp or utilities. Source PDFs are linked, not mirrored; numerical table reuse rights are not stated as a blanket open-data licence. Review individual source permissions before redistribution.
