# Data-quality report — DLR CoBra selected test days

**Source:** Zenodo 15862451, DOI 10.82481/cobra.2025  
**Review date:** 17 December 2026  
**Local scope:** CoBra20241125.zip, CoBra20250217.zip and CoBra20250218.zip only.

## 1. Acquisition and structural profile

The full Zenodo record describes 23 test days and a total record size of approximately 326.9 MB. The repository mirrors three selected test days (40,817,557 bytes total); the other 20 test-day ZIPs are not present locally.

| Test day | Data rows | Columns | Numeric cells | Missing cells |
|---|---:|---:|---:|---:|
| 20241125 | 19,010 | 266 | 4,999,630 | 0 |
| 20250217 | 24,616 | 267 | 6,498,624 | 0 |
| 20250218 | 18,368 | 267 | 4,849,152 | 0 |
| **Total** | **61,994** | **266–267** | **16,347,406** | **0** |

All 16,533,388 cells across the three CSV tables are nonempty. The difference between total cells and numeric cells consists of nonnumeric fields, including timestamp/day/time metadata and other categorical values; these are not missing-value markers. The raw ZIP files are unchanged.

The combined normalized-observation staging pipeline contains 16,705,742 long-form records across all dataset classes in 17 compressed shards (162,851,771 compressed bytes). This is a repository-wide total, not a CoBra-only count.

## 2. Timestamp and sampling QA

| Test day | Parsed timestamps | First timestamp | Last timestamp | Strictly increasing | Median interval | Gaps >1.5 s |
|---|---:|---|---|---|---:|---:|
| 20241125 | 19,010/19,010 | 2024-11-25 10:42:16 | 2024-11-25 15:59:05 | Yes | 1.0 s | 0 |
| 20250217 | 24,616/24,616 | 2025-02-17 09:32:46 | 2025-02-17 16:23:02 | Yes | 1.0 s | 1 |
| 20250218 | 18,368/18,368 | 2025-02-18 08:16:53 | 2025-02-18 13:23:03 | Yes | 1.0 s | 3 |

No duplicate or non-increasing timestamp intervals were detected. All rows have parseable timestamps. The 20250217 file has one two-second interval; 20250218 has three two-second intervals. Preserve these gaps; do not interpolate them silently.

Machine-readable results: COBRA-TIMESERIES-QA.csv, COBRA-SENSOR-INVENTORY.csv and COBRA-AUDIT-SUMMARY.json.

## 3. BFB003 mass-flow signal

The header BFB003-[Kg/s] appears in all three CSV files. The audit found:

| Test day | Numeric samples | Missing | Minimum (kg/s) | Maximum (kg/s) | Mean (kg/s) | Zero samples |
|---|---:|---:|---:|---:|---:|---:|
| 20241125 | 19,004 | 0 | 0.00 | 0.34 | 0.27234 | 1,625 |
| 20250217 | 24,603 | 0 | 0.00 | 0.30 | 0.21625 | 3,374 |
| 20250218 | 18,355 | 0 | 0.00 | 0.01 | 0.00113 | 15,354 |

The 20250218 signal is zero for approximately 83.6% of rows and has a maximum of 0.01 kg/s. This may reflect the operating mode or a disabled flow path; it is not evidence by itself of a faulty sensor. The 20250217 experiment description records a sink-flow setpoint of 0.245 kg/s, which is within the observed BFB003 range, but the exact BFB003-to-circuit assignment still requires visual P&ID confirmation.

No BFB003 correction has been applied. No verified DLR correction appendix was found.

## 4. Embedded-document audit and source mismatch

Nine PDFs were checked/extracted from the three ZIPs. The P&ID is a shared six-page version dated 15 October 2024; it contains the BFB003 tag but needs visual inspection for an exact circuit mapping. The protocol PDFs are scanned/poorly extractable; the 20250218 protocol has no selectable text.

A critical mismatch exists in the 20250218 ZIP:
- Zenodo's table of contents identifies CoBra20250218 as a Carnot-battery charging/discharging test.
- The CSV timestamp range confirms 18 February 2025.
- The embedded Experiment_description_CoBra20250218.pdf instead identifies itself internally as CoBra20241218, dated 18 December 2024, and describes a high-speed 70–80 krpm steady-state test.

Do not use that embedded PDF to segment the 20250218 CSV. Treat it as a stale or misattached document and request confirmation from DLR. The source issue is recorded in COBRA-DOCUMENT-ISSUES.csv. The 20241125 description also notes that its final steady-state phase was interrupted after 45 minutes by an emergency shutdown; exclude that interrupted segment from a complete steady-state benchmark.

## 5. Required physical checks

After mapping the exact sensor columns and confirming the fluid on each secondary circuit from the P&ID, calculate and compare:

1. Heat-sink duty: Q_sink = m_dot_I × cp × (T_II − T_I).
2. Heat-source duty: Q_source = m_dot_III × cp × (T_III − T_IV), with sign convention documented.
3. Brayton compressor fluid power: P_C = m_dot_3 × cp × (T_2 − T_1).
4. Brayton turbine fluid power: P_T = m_dot_3 × cp × (T_3 − T_4).
5. Full-boundary COP: Q_sink / (P_C − P_T + P_aux). The ASME paper's plotted comparison neglects auxiliary power; report that paper-comparable COP separately and explicitly state the auxiliary-power boundary.

The ASME paper uses constant cp for simplified power calculations. For independent validation, compare that convention with temperature-dependent air enthalpy where sensor data and property assumptions permit. Do not assume the secondary source/sink fluid is air solely because the Brayton working fluid is air; confirm each circuit medium and sensor tag from the test-day documentation.

## 6. Phase segmentation and exclusions

- Keep start-up, shutdown and rapid control transitions separate from steady-state segments.
- Segment recuperated and non-recuperated operation separately for 20241125; exclude its interrupted final segment from steady-state metrics.
- Segment each inventory-pressure setpoint separately for 20250217.
- For 20250218, use the Zenodo table-of-contents description provisionally, but do not use the mismatched embedded PDF. Obtain a correct experiment description before assigning exact charge/discharge phase boundaries.
- The ASME paper's filters are reference methods, not automatically transferable thresholds for every 2025 test.

## 7. Open issues

1. Visually verify BFB003's circuit assignment and its connection to the process heat extraction/heat-sink line.
2. Obtain a corrected or confirmed experiment description for 20250218 from DLR.
3. Inspect the scanned 20250218 protocol and all P&ID pages visually.
4. Calculate heat duties, cycle powers, COP and closure residuals by verified operating segment.
5. Compare uncertainty bounds using the paper's stated instrument accuracies.
6. Verify whether any DLR-authored BFB003 correction exists before applying any transformation.

**Disposition:** CSV STRUCTURE AND TIMESTAMP QA PASS; BFB003 SIGNAL PROFILE RECORDED WITHOUT CORRECTION; 20250218 DOCUMENT MISMATCH OPEN; PHYSICAL ENERGY-BALANCE VALIDATION PENDING. DATASET CLASS REMAINS PROCESS-DYNAMIC EXPERIMENTAL, NOT REFINERY.
