# EXP-14 — Primary-source transcription cross-check for refinery PTA cases

**Date:** 18 December 2026  
**Branch:** `feature/pta-engine-v0.1`  
**Review type:** single-reviewer desk audit against the primary source PDFs and extracted table content  
**Purpose:** verify that the committed stream-table transcriptions used by the PTA runner reproduce the values printed in the cited primary sources. This is not a second-person independent review or raw-data validation.

## Scope and evidence

The audit covered the four source tables underlying the three refinery PTA lineages:

| Case lineage | Archived input | Primary-source location | Rows checked |
|---|---|---|---:|
| Shiraz distillation (2016) | `datasets/Shiraz-refinery-distillation-2016/processed/published-stream-table.csv` | Khorshidi et al., Table I, printed p. 1270 | 7 |
| Zawia catalytic reformer (2026) | `datasets/Zawia-refinery-2026/processed/streams.csv` | Eltnay et al., Table 1, printed p. 27 | 7 |
| Zawiya CDU (2022) | `datasets/Zawiya-refinery-CDU-2022-Rahouma/streams/published-stream-table.csv` | Rahouma et al., Table 1, printed p. 7 | 9 |
| Zawiya CDU (2026) | `datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv` | Ali et al., Table 1, printed pp. 157–158 | 9 |

Primary source links:
- Shiraz 2016: https://zenodo.org/records/1128147/files/10006068.pdf
- Zawia reformer 2026: https://doi.org/10.26629/jtr.2026.03
- Zawiya CDU 2022: https://www.stcrs.com.ly/istj/docs/volumes/Heat%20Exchanger%20Network.pdf
- Zawiya CDU 2026: https://doi.org/10.5281/bjwzfy38

## Results

### 1. Shiraz distillation — 7/7 rows match

All seven stream IDs/names, hot/cold classifications, supply and target temperatures, FCP values, source Q values and the printed `h` field match Table I. The source explicitly states that real operating temperature and flow information were extracted and stream heat duties were calculated from those data. Accordingly, source Q is author-calculated from operating inputs, not an independent duty-meter measurement.

The repository's separate arithmetic audit reports a maximum relative difference of 0.01683% between FCP×|ΔT| and source Q. The exchanger-side diagnostic remains a separate issue: applying global stream FCP to the individual Table III temperature intervals produces large segment residuals, including −1,156.9 kW on E104 cold side. The source does not provide enough flow-split or exchanger-side basis detail to resolve these values. No input was changed.

**Bibliographic issue found:** the PDF's own printed pagination runs 1269–1276, with Table I on p. 1270. The WASET bibliographic export lists 1277–1284. The project now records the PDF pagination and explicitly retains the metadata conflict pending publisher clarification. This does not affect the stream transcription.

### 2. Zawia catalytic reformer — 7/7 rows match

All seven stream rows match Table 1, including the three hot streams, four cold streams, endpoint temperatures, CP values and signed source heat loads. The source states that the thermal data were extracted from PFDs and plant operational records. It does not provide the underlying raw records or a timestamped historian export in the paper/archive.

The committed row-wise CP×|ΔT| audit is consistent with the source loads to the printed precision (maximum relative difference 0.00753%). At ΔTmin = 25 °C, the repository PTA result is QHmin = 4,450.035 kW and QCmin = 3,932.777 kW, compared with source-reported 4,450.09 and 3,932.73 kW. Differences are −0.055 and +0.047 kW respectively. These are close numerical comparisons, not evidence that the original HINT project or all network-design assumptions were independently reproduced.

The source contains a separate equipment-count inconsistency: its prose describes eight final units including one heater and three coolers, while Table 2 lists four heat exchangers, one heater and three coolers. Preserve both statements.

### 3. Zawiya CDU 2022 — 9/9 rows match; two source-duty conflicts confirmed

All nine stream IDs, names, types, temperatures, CP values and source enthalpy values match the Table 1 source image. The paper defines the enthalpy change as ΔH = CP(Ts−Tt), which provides an internal arithmetic check.

The hot rows and C-3 are close to CP×ΔT at source precision. Two cold-stream values are materially inconsistent:

| Stream | Source ΔH magnitude (kW) | CP×|ΔT| (kW) | Difference, calculated − source (kW) |
|---|---:|---:|---:|
| C-1 | 17,296.8 | 19,308.096 | +2,011.296 |
| C-2 | 53,915.2 | 51,529.608 | −2,385.592 |

These conflicts are preserved exactly as published. The source-reported utility targets (QHmin 23,831.5 kW; QCmin 10,882.8 kW) are retained as reported targets only. The 2022 stream table is not treated as a self-consistent PTA input for reproducing those targets.

### 4. Zawiya CDU 2026 — 9/9 rows match; source rounding residual confirmed

All nine stream rows match Table 1, including stream type, endpoint temperatures, CP and enthalpy-change magnitudes. The source reports total hot duty 58,683.205 kW and total cold duty 71,257.533 kW. It reports QHmin−QCmin = 12,574.342 kW, versus a stream-duty deficit of 12,574.328 kW, a 0.014 kW residual attributed to rounding of displayed cold-stream CP values.

The source itself states that CP×|ΔT| differs from C-1 enthalpy by 0.006 kW and C-2 by 0.008 kW, and agrees for C-3. The repository's `stream-energy-balance-check.csv` reproduces those exact differences. The PTA implementation calculates from the displayed CP and endpoint temperatures; consequently its calculated total cold duty is 71,257.547 kW, not the source's rounded enthalpy-column sum of 71,257.533 kW. This basis distinction must remain explicit in manuscript tables and comparisons.

## Consolidated disposition

- **Transcription errors found:** none in the four checked source stream tables.
- **Source-internal arithmetic conflicts:** Shiraz exchanger-side segment duties; Zawiya CDU 2022 C-1/C-2 enthalpy values; minor Zawiya CDU 2026 cold-stream rounding residual.
- **Bibliographic metadata conflict:** Shiraz PDF pagination versus WASET export.
- **Source-specific equipment-count conflict:** Zawia reformer prose versus Table 2.
- **Raw Historian availability:** none of these four published tables supplies a raw timestamped historian export with tag mapping, measurement flags and maintenance events.
- **Independent review:** still required. This was a single-reviewer desk audit and must not be described as an independent second-person validation.

No source data were altered in this experiment. All calculations and claims are restricted to the printed source tables and archived derived checks.
