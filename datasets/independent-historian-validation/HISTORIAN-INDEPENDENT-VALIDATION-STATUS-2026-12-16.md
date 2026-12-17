# Independent validation against real refinery historian data — acquisition status (16 December 2026)

## Executive result

**Status: BLOCKED — source historian rows not yet obtained. No independent historian validation has been run.**

This is an evidence-based stop, not a model failure. The repository currently contains no raw timestamped refinery historian export for either of the two identified candidates. Published summary statistics, graphs, transcribed stream tables, simulated model outputs, or values reconstructed from figures cannot substitute for raw historian records. No performance metric (RMSE, MAE, bias, energy-balance closure, fouling prediction accuracy, or confidence interval) is reported here because none can be calculated defensibly without the source records and channel metadata.

## Candidate 1 — INA/MOL Rijeka 2025

Primary source: Ujević Andrijić and Rimac, *Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting*, Sensors 25(16), 4936 (9 August 2025), DOI https://doi.org/10.3390/s25164936.

Verified in the publisher/PMC article:
- one refinery heat exchanger in the CDU preheat train;
- 61,170 observations at five-minute cadence;
- six channels: hot/cold mass flow and hot/cold inlet/outlet temperatures;
- the article says its process data came from the plant history database;
- the Data Availability Statement says the data are available on request from the corresponding authors.

Repository inspection:
- `datasets/refinery-fouling-2025/processed/` contains published summary tables, exchanger geometry, metadata and a variable dictionary;
- no timestamped 61,170-row CSV or raw historian export exists in this dataset folder;
- `DATA-AVAILABILITY.txt` accurately records that no raw rows have been received;
- a detailed raw-data specification and an email draft exist at `datasets/refinery-fouling-2025/RAW-DATA-REQUEST-SPECIFICATION.md` and `requests/02_RIJEKA_REFINERY_FOULING_TIMESERIES_REQUEST.md`.

**Decision:** suitable high-priority candidate, but unavailable for independent reanalysis until the corresponding authors provide the row-level data and permission.

## Candidate 2 — REF-X 1,240-day industrial preheat train

Primary sources:
- Lozano Santamaria (2020), Imperial College London PhD thesis, *Optimization of refinery preheat trains undergoing fouling: control, cleaning scheduling, retrofit and their integration*.
- Lozano-Santamaria and Macchietto (2022), *Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling*, DOI https://doi.org/10.1080/01457632.2021.1963537.
- Lozano-Santamaria et al. (2020), *Processes* 8(12), 1623, DOI https://doi.org/10.3390/pr8121623.

Verified source description:
- 1,240 daily-average time points over approximately 3.5 years;
- five flow channels and seventeen temperature channels (22 channels; 27,280 channel-time values if the panel is complete);
- measurements describe a real refinery preheat-train case;
- the journal article describes daily-average plant measurements but does not publish the complete row-level historian panel as a downloadable CSV;
- the papers/thesis also include model-generated and simulated data. Those outputs must not be relabelled as measured historian data.

Repository inspection:
- `datasets/refinery-preheat-train-dynamic-model-2022/` contains primary-source evidence, data-availability and licence notes, but no raw 1,240 × 22 historian panel;
- `datasets/refinery-preheat-train-2020/processed/` contains equipment/model parameter transcriptions, not the full historian time series;
- an email draft exists at `requests/03_DYNAMIC_REFINERY_FOULING_1240DAY_DATA_REQUEST.md`;
- the 2020 and 2022 papers describe the same REF-X hot-end case and must not be counted as two independent refinery datasets.

**Decision:** strong candidate for dynamic out-of-sample validation if the original historian panel and preprocessing masks can be obtained. Not currently executable.

## Other actual-plant evidence is insufficient for this task

A separate published refinery preheat-train study describes a three-hour measurement window sampled every five minutes, but uses an averaged operating snapshot for its case studies. That is not a substitute for a long, timestamped historian panel suitable for independent dynamic validation. Published stream tables and static plant case studies remain useful for arithmetic/source checks, not historian-based model validation.

## Required delivery gate — do not start validation until all mandatory items are present

1. Original raw values with timestamps and timezone/UTC offset.
2. Original historian tag names, measurement locations, units, engineering ranges and quality codes.
3. Equipment and stream crosswalk, including tube/shell side and inlet/outlet designation.
4. Separate raw, cleaned, filtered and imputed versions; missing/outlier/imputation masks and exact preprocessing log.
5. Operating-event records: cleaning/overhaul, shutdown/startup/trip, bypass, throughput, crude/feed blend and operating-mode changes.
6. Relevant thermophysical properties or composition/property calculation basis for each stream and operating period.
7. Sensor calibration/maintenance information and measurement uncertainty, where available.
8. Written permission/licence covering analysis, derived results and publication/repository deposit.

For Rijeka, the minimum source panel is 61,170 rows × 6 channels plus time index and metadata. For REF-X, the minimum is 1,240 daily rows × 22 channels plus time index and tag crosswalk. The actual row counts may differ only if the data owner documents why.

## Validation protocol to execute after receipt

### A. Immutable intake and provenance
- Store the original delivery unchanged in a restricted raw-data location, not in a public repository unless redistribution is explicitly authorized.
- Record provider, receipt date, permission, filename, byte size and SHA-256.
- Create a separate working copy; never overwrite raw values.
- Preserve the exact source tag and unit alongside canonical names.

### B. Time-series integrity
- Parse timestamps with the declared timezone; check duplicates, ordering, daylight-saving shifts, gaps, irregular intervals and channel alignment.
- Compare observed cadence and row count with the source-reported cadence/count.
- Report missingness per tag and contiguous gap; keep raw missing flags separate from imputation.
- Identify operating regimes, feed changes, startup/shutdown, cleaning and maintenance windows before splitting data.

### C. Sensor and process quality
- Check instrument ranges, stuck sensors, spikes, impossible step changes, drift, calibration periods and cross-channel consistency.
- Screen hot/cold temperature direction, flow plausibility and physically possible exchanger terminal approaches.
- Do not infer mass flow from volumetric flow without density at the matching process conditions.
- Do not calculate Q from mass flow and temperature alone without a defensible Cp/enthalpy/property basis.
- Use heat-duty reconciliation as a diagnostic with uncertainty propagation; do not force tube-side and shell-side duties to equality by silently altering measurements.

### D. Independent model validation
- Freeze the model and hyperparameters before evaluating the held-out period.
- Use chronological splits, not random row splits. Keep contiguous periods and event regimes intact; prevent leakage from overlapping LSTM windows.
- Prefer an initial clean/low-fouling period for baseline training only where the source event history supports that assumption.
- Evaluate on later unseen operating periods and separately report feed/throughput regimes, post-cleaning periods and abnormal events.
- Report MAE, RMSE, bias, R², normalized errors, prediction-interval coverage and residual autocorrelation for each measured channel; include baseline persistence/physical-model comparisons.
- For fouling outputs, compare against independently available cleaning/event evidence or independently measured resistance/inspection data. A model-generated fouling label is not ground truth.
- For energy balances, report hot-side and cold-side residuals, uncertainty intervals and the share of records within predeclared engineering tolerance. Do not reuse a derived Q as independent ground truth.
- Keep tuning, validation and final test periods separate. Publish the exact split dates and exclusions.

### E. Reproducibility and release
- Save scripts, environment lock, tag dictionary, QA reports, train/validation/test manifest and hashes.
- Publicly release only anonymized/authorized derived data. If raw records cannot be redistributed, provide code and a reproducible manifest without exposing protected plant data.
- Run automated CI on the sanitized validation package and archive the exact run/commit IDs.

## Current status checklist

| Item | Status |
|---|---|
| Identify real historian candidates | Complete |
| Verify published cadence/channel counts and data-access terms | Complete |
| Inspect repository for raw timestamped historian exports | Complete |
| Preserve existing request drafts and data dictionaries | Complete |
| Obtain Rijeka 61,170-row raw historian export | Blocked — author request required; no response/data on record |
| Obtain REF-X 1,240 × 22 raw historian panel | Blocked — author/plant-owner permission required |
| Receive tag dictionary, event logs, raw/filtered/imputed masks | Not received |
| Run independent historian validation | Not run — must not claim completion |
| Publish validated results and CI evidence | Pending data receipt |

## External contact status

The repository contains email drafts, but no email has been sent and no third party has been contacted through this workflow. No data-use permission has been granted. This report does not imply otherwise.

## Final conclusion

The independent Historian-validation stage is **not complete**. The acquisition and validation protocol is now documented, but the essential primary evidence is missing. It is scientifically impossible to close this stage with the current repository contents. The next valid action is to obtain at least one authorized, timestamped raw historian export and its tag/event/quality metadata, then execute the protocol above. Synthetic data, digitized chart traces, paper summary statistics, or simulated model outputs must not be used to claim real-historian validation.


## Intake-package schema audit — 2026-12-17

- Rechecked the 1,240-day REF-X evidence against the thesis: five flow indicators plus seventeen temperature indicators are source-reported; 27,280 is the conditional count of channel-time values only if all 22 channels are populated for all 1,240 days.
- Reconciled the apparent Figure 15 count: its repository CSV lists ten plotted inlet series (five flow + five inlet temperatures), not the complete 22-channel panel. This subset boundary is now explicit in the REF-X README and the package QA report.
- The existing long-form observation schema is header-only. Five companion header-only templates now separate tag dictionary, event intervals, laboratory assays, thermophysical-property basis and source-file manifest.
- Event flags in a sample table are convenience fields only; event intervals remain authoritative in a separate event log. Laboratory assays require explicit time/blend linkage. Property values require validity and composition/pressure/temperature basis.
- Added QA report, deterministic schema/source-boundary validator and dedicated GitHub Actions workflow.
- No raw Historian file was acquired, no email was sent, no permission was granted, and no independent model validation was run.
- Disposition: protocol/schema structure can be checked automatically; industrial validation remains BLOCKED until authorized raw data and metadata are delivered.
