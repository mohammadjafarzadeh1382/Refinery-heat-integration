# QA report — refinery preheat-train fouling case (2020)

**Audit date:** 2026-12-17  
**Scope:** published equipment geometry, fouling/cleaning parameters and economic assumptions. No raw historian series.

## Source and inventory
Lozano-Santamaria et al. (2020), *Processes* 8(12), 1623, DOI 10.3390/pr8121623. The folder contains Table A2 transcription for nine modelled exchanger sections and Table A3 economic parameters. These nine sections represent five physical exchangers, four with double shells.

## QA and scientific boundary
- The paper describes 1,240 daily-average operating points for flow and temperature, but the row-level time series is not publicly provided and is not stored here.
- Geometry, fouling kinetics, cleaning duration/cost and economic inputs are published model parameters; they are not historian observations.
- The paper's model was checked against actual refinery measurements, but the local archive does not contain those underlying observations.
- The 2022 dynamic-model paper is a related publication for the same hot-end refinery case. Do not count it as a separate independent plant dataset.
- Do not reconstruct the 1,240-day series from figures or parameter tables.

## Disposition
**ACCEPTED** for model-parameter reproduction and fouling/cleaning scenario studies with provenance retained.  
**NOT ACCEPTED** as a row-level time-series training set or independent raw-data validation set.
