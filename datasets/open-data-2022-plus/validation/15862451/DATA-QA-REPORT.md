# Data-quality report — DLR CoBra selected test days

**Source:** Zenodo 15862451, DOI 10.82481/cobra.2025  
**Review date:** 17 December 2026  
**Local scope:** CoBra20241125.zip, CoBra20250217.zip, CoBra20250218.zip only.

## 1. Acquisition and structural profile

The full Zenodo record describes 23 test days and a total record size of approximately 326.9 MB. The repository mirrors three selected test days (40,817,557 bytes total); the other test-day ZIPs are not present locally and must not be treated as acquired.

| Test day | CSV data rows | Columns | Nonempty cells retained by current profile |
|---|---:|---:|---:|
| 20241125 | 19,010 | 266 | 5,056,660 |
| 20250217 | 24,616 | 267 | 6,572,472 |
| 20250218 | 18,368 | 267 | 4,904,256 |
| **Total** | **61,994** | **266–267** | **16,533,388** |

The source-profile pipeline records each value with archive path, source row and source column. CSV parsing uses delimiter sniffing with a fallback; the CSV column dictionary is being expanded to include the sensor headers and conservative unit hints. Original ZIP files are unchanged.

## 2. Current QA status

- ZIP-level acquisition: source MD5 and repository SHA-256 verified by the acquisition workflow.
- CSV structure: three files read; 61,994 data rows and 266–267 columns.
- Sensor dictionary and unit mapping: pending regenerated CSV column dictionary.
- Timestamp monotonicity, duplicate timestamps, 1-Hz gaps and clock resets: pending dedicated time-series audit.
- Missing-value and numeric-range audit: pending updated CSV profile output.
- Sensor-to-P&ID mapping: pending manual confirmation against each test-day P&ID.
- BFB003 correction: no primary-source correction verified; no correction applied.
- Energy-balance checks: not yet run; no source values are overwritten.

## 3. Required physical checks

After mapping the exact sensor columns and confirming the fluid on each secondary circuit from the P&ID, calculate and compare:

1. Heat-sink duty: Q_sink = m_dot_I × cp × (T_II − T_I).
2. Heat-source duty: Q_source = m_dot_III × cp × (T_III − T_IV), with sign convention documented.
3. Brayton compressor fluid power: P_C = m_dot_3 × cp × (T_2 − T_1).
4. Brayton turbine fluid power: P_T = m_dot_3 × cp × (T_3 − T_4).
5. COP using the paper's stated boundary: Q_sink / (P_C − P_T + P_aux). If auxiliary power is unavailable, report the paper-comparable value separately and explicitly state that auxiliaries are excluded.

The ASME paper uses constant cp for its simplified power calculations. For this repository's independent validation, compare that convention with temperature-dependent air enthalpy where the sensor data and property assumptions permit. Never assume that the sink/source secondary circuit is air solely because the Brayton working fluid is air; confirm the medium and sensor tags from the test-day documentation.

## 4. Phase segmentation and exclusions

- Keep start-up, shutdown and rapid control transitions separate from steady-state segments.
- Segment recuperated and non-recuperated operation separately for 20241125.
- Segment each inventory-pressure setpoint separately for 20250217.
- Treat 20250218 as a transient charging/discharging dataset; do not label its 30-minute discharge as steady state.
- The ASME paper's filters (motor speed threshold, pressure-derivative screening and exclusion of transition periods) are useful reference methods, but its thresholds must be checked against the selected 2025 protocols before reuse.

## 5. Open issues

1. Complete the sensor dictionary with units and BFB003 tag search.
2. Check timestamp cadence, duplicate rows, missingness and out-of-range values per sensor.
3. Map heat-source/sink and Brayton-loop sensor positions to the P&ID.
4. Calculate heat duties, cycle powers, COP and closure residuals by operating segment.
5. Compare uncertainty bounds using the paper's stated instrument accuracies.
6. Locate and verify any DLR-authored correction for BFB003 before applying any transformation.

**Disposition:** STRUCTURALLY PROFILED; SENSOR-LEVEL QA AND PHYSICAL BALANCE VALIDATION PENDING. DATASET CLASS REMAINS PROCESS-DYNAMIC EXPERIMENTAL, NOT REFINERY.
