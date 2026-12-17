# OIL-019 sample — independent profile and structural QA

**Classification:** synthetic sample; not measured refinery data.
**Pinned revision:** a57667616d96ded1ea754097b08ae5c0871013b8.
**License:** CC-BY-NC-4.0 (non-commercial only).

## Dataset totals

- CSV files: 8
- Total rows: 210,820
- Raw CSV bytes: 14,750,463
- Refinery IDs: 30
- Unit IDs: 360
- Exactly 12 units per refinery.

## Table row counts

| Table | Rows |
|---|---:|
| refinery_units.csv | 360 |
| distillation_columns.csv | 25,500 |
| cracking_operations.csv | 18,400 |
| process_control_loops.csv | 108,000 |
| heat_exchanger_network.csv | 43,200 |
| refinery_alarm_events.csv | 5,000 |
| blending_operations.csv | 10,000 |
| refinery_labels.csv | 360 |

## Structural QA

- All eight source schemas and row counts match the pinned manifest.
- All detail-table unit keys resolve to the unit master.
- Exactly 300 control snapshots and 120 exchanger rows occur per unit.
- HX inlet temperature exceeds outlet temperature in every row.
- Labels cover each unit once; blending has no refinery/unit foreign key.
- All supplied timestamps parse; ranges are recorded in profile-summary.json.

## Data-quality flags

- Critical physical-domain flags: 1.
- conversion_pct above 100% is physically impossible and is retained in the source file but excluded from valid-range modelling unless corrected by the publisher.
- Row-level details are in data-quality-flags.csv.

## Data-quality flags

- Critical physical-domain flags: 1.
- conversion_pct above 100% is physically impossible; the original row is retained and flagged, not silently corrected.
- Row-level details are in data-quality-flags.csv.

## Diagnostic results (not physical validation)

- Tray number vs. distillation temperature Pearson r: 0.005449.
- Fouling factor vs. heat duty Pearson r: -0.005822.
- Optimization label vs. throughput Pearson r: -0.012546.
- Unit-level anomaly flag rate: 0.0417.

The publisher states that the fields are predominantly marginal Gaussian/uniform samples; labels are independently sampled; fouling is not runtime-conditioned; distillation temperature is not conditioned on tray position; and the control-loop table is a single per-unit sequence rather than a multi-loop network.
These descriptive correlations do not establish physical relationships or predictive validity.

## Scientific disposition

**Accept only as a synthetic software/pipeline test fixture. Exclude from measured refinery stream datasets, real-plant ML evidence, independent industrial validation and fouling-progression validation.** The HX table has no timestamps, exchanger geometry, flow/CP, process-service pairing, U-value, area or network connectivity, so it cannot support a defensible HEN energy-balance reconstruction.
Original CSV files are unchanged; this report and profile-summary.json are derived diagnostics only.
