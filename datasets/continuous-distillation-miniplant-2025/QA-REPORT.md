# QA report — continuous distillation mini-plant

**Review date:** 17 December 2026  
**Dataset ID:** CONTINUOUS-DISTILLATION-MINIPLANT-2025  
**Disposition:** ARCHIVE VERIFIED; STRUCTURAL / TIMESTAMP / LABEL / YAML QA COMPLETED; LIMITED ANOMALY-WINDOW RECONCILIATION; PHYSICAL PROCESS VALIDATION STILL OPEN.

## 1. Immutable source archive

The original ZIP is committed once under `datasets/raw-public-binaries/Ancillary-lab-data/TUM-continuous-distillation-2025/ContinuousDistillationData.zip`. It is not duplicated in this dataset folder.

| Check | Result |
|---|---:|
| File size | 3,563,071 bytes |
| Expected MD5 | `9d57e894374486e130ff9885cd741f7e` |
| Actual MD5 | exact match |
| SHA-256 | `8076e5cec0c1137ab0902c305a2603a4c4ec672308db563ff9749a9b9a7a34ec` |
| ZIP CRC | PASS |
| Member count | 98 |
| CSV files | 45 |
| YAML files | 28 |
| YAML parse failures | 0 |

## 2. CSV inventory and coverage

- 45 CSV files; 69,817 rows; 1,812 columns summed across files.
- 28 timestamped time-series CSVs: 69,528 records.
- 17 non-time-series CSVs: 289 records (feature-overview / offline concentration-style files).
- No malformed CSV rows with extra columns were detected.
- Scenario breakdown:

| Scenario | Timed files | Rows | 30-second row-implied coverage |
|---|---:|---:|---:|
| A — water | 12 | 61,286 | 510.717 h |
| B — n-butanol/water | 9 | 4,916 | 40.967 h |
| C — reactive OME | 7 | 3,326 | 27.717 h |
| **Total** | **28** | **69,528** | **579.400 h** |

Summed first-to-last elapsed time across the experiment files is approximately 579.156 hours. The row-implied estimate agrees with the 2026 article's “around 580 hours” statement. The Zenodo record describes 630 hours; the discrepancy with the 2026 article and 2025 preprint duration summary remains documented and is not silently resolved.

## 3. Timestamp precision and intervals

- 28/28 timestamp columns parsed; timestamp parse failures: 0.
- Second-precision timestamps: 38,478.
- Minute-precision timestamps: 31,050.
- Adjacent intervals: 69,500 total; 38,452 can be evaluated at second precision and 31,047 remain ambiguous because at least one endpoint has minute-only precision.
- Of evaluable intervals: 38,434 exactly 30 seconds; 15 are within the 29–31 second near-nominal tolerance but not exact; 3 are longer non-nominal intervals; one exact second-precision timestamp repeat; zero out-of-order transitions.
- 15,525 repeated minute-precision timestamp rows are reported separately. These are not treated as exact duplicate measurements because the text timestamp has only minute precision.

No timestamps were sorted, interpolated, rounded or modified.

## 4. Duplicate and label-domain findings

**Six exact whole-row duplicate records** were found and retained:
- Five in Scenario A operating point 006 training series (adjacent duplicate rows with minute-only timestamp strings).
- One in Scenario B operating point 003 anomalous test series (rows 542–543 at 16:30:00 with second precision).

**One invalid anomaly-label value** was found and retained:
- Scenario B, operating point 002, `test_anormal_experiment_001.csv`, CSV row 400, timestamp 19:46:30.
- `Label (advanced/hard fault)` = 0.5.
- The documented advanced domain is 0, 1, 2 or 3. The value 0.5 is not rounded or mapped to another code pending source clarification.

No invalid label value was silently corrected.

## 5. YAML event extraction and time-window crosswalk

- 28 YAML documents parsed; 0 parse failures.
- 17 YAML documents contain anomaly event records; 37 events extracted.
- 140 experiment-condition/metadata fields extracted.
- All 37 event YAML records map to a same-path CSV file and have candidate within-file clock-window rows.
- Calendar-day alignment: 23 clock-only series; 8 single-day candidates; 5 ambiguous multi-day candidates; 1 event window with no candidate day in its paired dated CSV.
- The crosswalk has 16,016 candidate rows in the event windows, of which 5,784 have second-precision timestamps and 10,232 have minute-precision timestamps. These are candidate rows only; they are not all uniquely attributable to an event when calendar day or minute precision is ambiguous.
- 36/37 clock-window event candidates contain at least one `Label (common/all)=1`; one has no candidate calendar-day row and cannot be checked this way.
- Only three event records include both perturbation start and end timestamps. For these three, the candidate phase windows contain advanced-label codes 1 (cause), 2 (visible effect) and 3 (recovery). This supports an internal label-window consistency check, not independent proof of physical causation. The remaining 34 events lack a complete perturbation interval and cannot be evaluated against the full three-phase sequence.
- Five events have multiple candidate calendar days and one has no calendar-day candidate. All candidate matches retain the status `clock_window_candidate_match_not_calendar_proof`.

See:
- `validation/anomaly-event-metadata.csv`
- `validation/experiment-condition-metadata.csv`
- `validation/anomaly-label-window-crosswalk.csv`
- `validation/anomaly-label-phase-profile.csv`
- `validation/anomaly-label-qa-flags.csv`
- `validation/anomaly-label-reconciliation-summary.json`

## 6. Source and interpretation limitations

- Coriolis flow-meter columns identified by the paper are direct measurements; M103/M203 bottoms-flow values are derived from buffer-vessel mass balances.
- PDIC101/201 are differential-pressure proxies for reboiler level; PDIC102/202 measure packing differential pressure.
- Scenario B includes offline concentration analyses which are not continuous time-series sensors.
- Scenario B uses two acquisition systems aligned to a common 30-second grid; early 20-second readings are averaged by the authors. Scenario A timestamps may be minute-only; no 30-second timestamps are inferred from duplicate minute strings.
- The data represent laboratory mini-plant operation at nominal operating points after startup/shutdown removal. The article explicitly excludes slow degradation including fouling of internals, coking, corrosion, packing damage, foaming, leaks and maldistribution.

## 7. Validation boundary / remaining open work

**Completed:** archive integrity, CSV/YAML inventory, timestamp parsing, interval precision profiling, exact duplicate detection, label-domain scan, source-field provenance map, extraction of YAML event/condition metadata, and candidate event-label window crosswalk.

**Not completed:** independent process material-balance closure; calibration/uncertainty review of every sensor; independent physical plausibility checks for every channel; author confirmation for the 0.5 label and duplicate rows; calendar-day crosswalk for clock-only series; full source-verified alignment of every natural/induced event to sensor dynamics.

This dataset is not a refinery Historian or HEN stream database and cannot validate refinery exchanger fouling, HEN retrofit or long-term heat-transfer degradation.
