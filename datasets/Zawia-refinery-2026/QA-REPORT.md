# QA report — Zawia catalytic reformer HEN (2026)

**Audit date:** 2026-12-17  
**Scope:** seven published process streams and published retrofit summary; no raw Historian.

## Source and classification
Eltnay et al. (2026), DOI 10.26629/jtr.2026.03. The article reports actual operational inputs for the catalytic naphtha reforming unit and stream identification from PFDs/operating records. The repository holds a transcription of Table 1, published results and a separate row-wise arithmetic check. Licence stated in the folder: CC BY-NC 4.0; preserve attribution and non-commercial conditions.

## Arithmetic check
- Seven process streams: 3 hot and 4 cold.
- All seven source duties agree with CP × absolute temperature interval to the precision shown.
- Maximum relative difference: 0.00753% (H1); remaining rows are below 0.001%.
- The check is an arithmetic consistency screen of published table values, not an independent sensor-level energy-balance validation.

## Source discrepancies and limitations
- The article prose describes an eight-exchanger final network including one heater and three coolers, while Table 2 reports four heat exchangers, one heater and three coolers. Preserve both statements; equipment count is not reconciled.
- No raw timestamped tags, sampling cadence, measurement uncertainty, complete stream composition, historian export or cleaning history is supplied.
- Published utility, area and cost figures are source-reported; they are not independently rebuilt from a complete exchanger network.

## Disposition
**ACCEPTED** for published refinery pinch/HEN case reproduction and algorithm regression, with equipment-count discrepancy disclosed.  
**NOT ACCEPTED** as raw Historian, longitudinal fouling evidence or independent cross-refinery validation.
