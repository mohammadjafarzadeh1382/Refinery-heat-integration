# QA report — independent refinery Historian validation package

**Audit date:** 2026-12-17  
**Scope:** protocol, intake schema and provenance templates only. This is not a raw-data QA report.

## 1. Current evidence state

- No authorized, timestamped raw refinery Historian export is present in this package.
- The raw observation schema is a header-only template; it contains no measurement rows.
- The REF-X subfolder contains source documentation, a 10-row Figure 15 channel inventory and a six-row exchanger-parameter transcription. Neither CSV is the 1,240-day Historian panel.
- Rijeka remains an author-request candidate; its 61,170-row series is not locally present.
- REF-X remains an author/owner-request candidate; its 1,240-day panel is not locally present.
- No author or refinery data owner has been contacted through this repository workflow; the stored messages are drafts.

## 2. Source-count reconciliation — REF-X

The Imperial thesis reports 1,240 daily-average time points, five flow indicators and seventeen temperature indicators. A complete rectangular panel would therefore contain 22 channel values per day (27,280 channel-time values), subject to missingness and the source's filtering/imputation rules.

The 2020 Processes Figure 15 channel inventory contains only ten plotted inlet series: five flow rates and five inlet temperatures for Crude, BPA, SS4, SS5 and RS. It is a visual channel inventory, not the complete 22-channel data dictionary and not a row-level time-series extract. The remaining temperature indicators must not be inferred from Figure 15.

The separate 1,174-day E04 case is a related same-refinery evidence window. Its exact row/date overlap with the 1,240-day REF-X panel is unresolved. The 445-day estimation / 729-day prediction split is same-site temporal evidence, not external-refinery validation.

## 3. Protocol review

### Accepted controls
- Immutable source intake, file hashes and permission gate.
- Original timestamps, timezone, tag names, units and measurement locations retained.
- Raw, filtered, excluded and imputed values separated.
- Chronological/event-aware splits and frozen-model test.
- Heat-duty reconciliation with traceable thermophysical properties and uncertainty.
- Explicit separation of measured inputs, calculated U/Rf, simulated outputs and direct inspection evidence.
- No use of graph-digitized traces, synthetic samples or model-generated labels as raw measurements or ground truth.

### Required normalization improvements
The original long-form observation schema is retained. It is suitable as the per-tag/per-timestamp sample table, but it should not be the only table in a future intake. Five companion header-only templates have been added:

1. schemas/TAG-DICTIONARY-SCHEMA.csv — original tags, canonical mapping, location, units, cadence and calibration.
2. schemas/EVENT-LOG-SCHEMA.csv — cleaning, maintenance, startup/shutdown, bypass, trip, feed changes and calibration as interval events.
3. schemas/LAB-ASSAY-SCHEMA.csv — crude/feed laboratory samples with explicit time-window linkage to Historian records.
4. schemas/PROPERTY-BASIS-SCHEMA.csv — Cp/enthalpy/density/viscosity and other properties with validity interval, pressure/temperature/composition basis and method.
5. schemas/FILE-MANIFEST-SCHEMA.csv — original filename, byte count, SHA-256, provider, licence, permission and redistribution status.

Event flags in the sample table may be derived convenience columns only. The authoritative event record must remain in the separate event log. Laboratory assays must not be joined to five-minute or daily rows without a documented sample/blend/time linkage rule. Property values must carry their calculation method and validity basis.

## 4. Structural checks

The package validator checks:
- uniqueness and required fields of the observation and companion schema headers;
- that schema templates remain header-only until data receipt;
- that Figure 15 contains exactly ten plotted inlet series (five flow and five inlet-temperature rows);
- that the Table 3 parameter transcription remains a six-row, nine-section table;
- that the acquisition status continues to state that raw data and independent validation are blocked.

This is a documentation/schema integrity check only. It cannot certify any unseen source file or process measurement.

## 5. Disposition

**PASS — protocol and intake-schema package structure.**  
**BLOCKED — raw historian acquisition.**  
**NOT RUN — independent industrial model validation.**

No RMSE, MAE, bias, R², heat-balance closure or fouling prediction accuracy can be reported until authorized raw observations and their metadata are received.


## CI verification

- Dedicated GitHub Actions run: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50087568082 — **SUCCESS**.
- The first run exposed a validator expectation error: the Table 3 CSV has 11 columns (Parameter, Unit and nine exchanger sections), not 10. The validator was corrected; the source CSV was not changed.
- The passing CI checks schema uniqueness/required fields, header-only templates, ten Figure 15 plotted series, six Table 3 parameter rows and the blocked/not-run acquisition status.
- This CI pass certifies package structure only; it does not validate unseen historian observations or model performance.
