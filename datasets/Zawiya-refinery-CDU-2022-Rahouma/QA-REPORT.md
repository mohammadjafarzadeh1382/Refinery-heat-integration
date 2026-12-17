# QA report — Zawiya CDU original 2022 stream-table version

**Audit date:** 2026-12-17  
**Scope:** nine published Table 1 streams and source-version comparison; no raw Historian.

## Source transcription
Rahouma, Krir and Abdullah (2022), *Optimizing Design of Heat Exchanger Network Grassroots for Crude Oil Distillation Unit at Zawia Oil Refining Plant*, Table 1. Nine rows are archived with original labels and source values. The study describes PFD/plant-data-derived steady-state information, not a timestamped historian export.

## Row-wise arithmetic screen
- Six hot and three cold streams.
- Seven of nine rows agree with the source CP × ΔT formula within small printed-rounding differences.
- C-1: source duty 17,296.8 kW versus CP × ΔT = 19,308.096 kW; discrepancy 11.628%.
- C-2: source duty 53,915.2 kW versus CP × ΔT = 51,529.608 kW; discrepancy 4.425%.
- The later 2024 and 2026 publications report C-1/C-2 values consistent with CP × ΔT. No author correction notice has been verified; the 2022 values remain unchanged.

## Lineage and interpretation
The 2022, 2024 and 2026 publications describe the same Zawiya CDU source family. The 2024 and 2026 stream tables match at published precision; they are not independent refinery campaigns. Do not average or merge versions. The cross-source CSV retains row-level differences.

## Limitations and disposition
No raw PI/Historian tags, timestamps, uncertainty bounds, compositions, measured/estimated flags or source workbook are available. No explicit open redistribution licence was identified.
**ACCEPTED WITH MAJOR SOURCE DISCREPANCIES** for version-comparison and pinch-method testing only.  
**NOT ACCEPTED** for independent measured-duty validation or cross-refinery validation. C-1/C-2 remain unresolved source exceptions.
