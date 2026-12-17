# PINCHCO Literature Problems 2018 — independent audit

- Case folders: 7
- Stream tables: 7; process streams: 46 (24 hot / 22 cold)
- Utility tables: 7; result tables: 4; heat-pump scenarios: 1
- CSV inputs hashed: 19

## Independent mCp and unit checks

- Direct source-reported mCp × |ΔT| checks: 5
- Failed direct mCp checks: 0
- Maximum direct balance difference: 0.0%
- Stored derived mCp values screened (not independent): 13
- Derived mCp values inconsistent with Q/|ΔT|: 2
- Near-isothermal rows: 12
- Case 4 MJ/h values normalized to kW: 7 stream rows

## Case-specific findings

- Case 2 large 3H2C: mCp is derived, not source-reported. Two stored values (H2 and C2) do not reproduce the displayed Q/|ΔT| to 0.1%; they are retained and flagged, not corrected. The 376°C hot utility is above the maximum process-stream supply temperature (343°C); its utility type remains unclear.
- Case 3 Björk-Westerlund: all five directly reported mCp values are independently balance-consistent. Utility duties are not reported in Table 3.1; do not fill blanks from network results.
- Case 4 Barbaro-Bagajewicz: source duty and U*f are MJ/h-based. The explicit conversion factor is 3.6 to kW; stream and utility source values remain separate from standardized kW values. The cooling utility duty is zero as transcribed.
- Case 2 stored derived mCp values remain unchanged; a separate Q/|ΔT| recomputation column is provided for audit and correction review.

- Case 5.2 and 5.3 Ziyatdinov: several ΔT=0.1 K services are near-isothermal/latent; no sensible mCp should be inferred. Heat-pump case is stored separately and not recomputed without full source assumptions.
- Case 5.4 Ziyatdinov: stored derived mCp reproduces Q/|ΔT|; it is a derived field, not independent source validation. Table 5.5 and 5.6 target scenarios are distinct; do not mix the 10 K and 4 K EMAT data.
- Case 7 Ciric-Floudas 4H3C: mCp is blank in the source; no mCp inference is used. It is not the 3H3C six-stream Case 7 in PINCHCO-Benchmarks.

## Lineage

See lineage-review.csv. Cases 5.2/5.3 are related source-family cases with distinct topologies; Case 5.4 is another separate problem. Case 2 is a large member of the Ahmad/Jegede 3H2C family related to the PINCHCO Cases 13 and 19 but is not an exact duplicate.

## Quality flags

- Review flags: 2
- Critical flags: 0
- REVIEW: Case-2-Gundersen-Large-3H2C / streams.csv row 3 H2: stored derived mCp differs from Q/|ΔT| by 0.1851%
- REVIEW: Case-2-Gundersen-Large-3H2C / streams.csv row 6 C2: stored derived mCp differs from Q/|ΔT| by -0.5518%

## Disposition

This is a secondary literature benchmark compilation, not a collection of plant historian measurements. Preserve source values and units; derived mCp is not independent validation; near-isothermal services require phase-change treatment. Verify original primary publications before sensitive calibration or redistribution. No source CSVs were modified.
