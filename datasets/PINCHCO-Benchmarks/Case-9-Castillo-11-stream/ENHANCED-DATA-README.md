# Enhanced Castillo nitric-acid benchmark – corrected BFW data, mCp and mass flow

Primary reference used for this enriched transcription: PINCHCO, *Benchmark Solutions for Literature Problems*, section 10, Table 10.1 (PDF p.66).
PDF: https://pinchco.com/images/site/benchmarksolutionsforliteratureproblems.pdf

This file is an enhanced version of the 11-stream Castillo nitric-acid benchmark already stored in `streams.csv`. It includes the source descriptions, directly reported mCp values and mass flows from Table 10.1. It must not be counted as a separate independent process dataset.

## Important correction
The report explicitly says the original dataset contained an error in boiler-feed-water preheating (cold stream C4): only BFW for internally used steam was included, while BFW for export steam was omitted. The corrected Table 10.1 reports C4 as 90°C → 180°C, 493.21 kW, mCp 5.4801 kW/K and mass flow 4.607 t/h. This corrected value supersedes any lower/alternative C4 duty transcribed from earlier versions.

## Important process-boundary warning
The source further states that published HEN networks are scientifically/mathematically interesting but have lost their link to the real process: H4 (condensate), H5 (steam), C4 (BFW preheat) and C5 (steam) were treated as process streams in some published networks even though these are utilities. The file preserves them as source rows but explicitly marks them as utility-related. Cooling water (CW) is a separate utility row and is not one of the eleven process streams.

## Fields and units
Temperatures in °C, duty in kW, U*f in kW/(m² K), mCp in kW/K, mass flow in t/h. The source values are transcribed without recalculation. The row class flags are interpretive metadata based on the source's process-boundary discussion; they do not alter the original table entries.

## Reproducibility
Keep this richer transcription separate from the compact original `streams.csv`. Use the source-defined process boundary for physical refinery interpretation. For algorithmic benchmark comparison, reproduce the conventional 11-row table and also report the result when utility-related rows are removed from the process-stream set. Do not mix the two definitions silently.
