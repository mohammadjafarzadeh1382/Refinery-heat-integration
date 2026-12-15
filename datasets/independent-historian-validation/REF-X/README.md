# REF-X refinery preheat-train dataset — acquisition record

**Status: source located; thesis PDF download not yet mirrored; raw historian time series not obtained.**

## Primary source

Federico Lozano Santamaria (2020), *Optimization of refinery preheat trains undergoing fouling: control, cleaning scheduling, retrofit and their integration*, PhD thesis, Imperial College London.

- Official Imperial Spiral record: https://spiral.imperial.ac.uk/entities/publication/e2d38b5f-6e52-4843-a9ac-bca50ef99244
- DOI: https://doi.org/10.25560/96766
- CORE PDF endpoint identified during source search: https://files.core.ac.uk/download/511316852.pdf
- Official record identifies the thesis PDF as approximately 29.33 MB and Open Access.

## Related publication

*Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling* (2022), DOI: https://doi.org/10.1080/01457632.2021.1963537

The publication reports plant measurements summarized as daily averages over 1,240 days, with five flow and 17 temperature channels (22 channels total). This is evidence that a long operational measurement record was used; it does **not** establish that the complete timestamped 1,240 × 22 table is publicly downloadable.

## Data boundary and validation cautions

1. The thesis and related paper are source documents, not themselves proof that the raw historian export is openly downloadable.
2. Published plots, summary tables, fitted parameters, model predictions, and simulated trajectories must not be relabelled as raw historian measurements.
3. The 2020 thesis and 2022 paper concern the same REF-X hot-end case and must not be counted as two independent refinery datasets.
4. Do not treat model-generated pressure-drop/soft-sensor values as measured historian tags.
5. The 1,240-day data panel is not yet present in this repository. No independent historian validation metrics (MAE, RMSE, bias, R², heat-balance closure) have been calculated from REF-X raw measurements.
6. The CORE PDF download attempt in this work session failed. Therefore the PDF binary is not mirrored here; use the official Imperial record or CORE endpoint above to obtain it manually.

## Required next acquisition steps

- Obtain the thesis PDF from the official Imperial record.
- Inspect the thesis and its appendices for the original daily plant-measurement table or downloadable supplementary files.
- If the raw 1,240-day panel is absent, request the original timestamped measurements from the thesis author and/or the plant data owner.
- Request data dictionary, units, tag definitions, timezone/date convention, missing-data flags, maintenance/cleaning events, and written permission for research use.
- Preserve the original file unchanged, record SHA-256, and place it under `datasets/independent-historian-validation/REF-X/raw/` only after provenance and permission are documented.
- Run the repository's [independent historian validation protocol](../independent-historian-validation/VALIDATION-PROTOCOL.md) only on actual measured source data.

## Suggested raw-data structure

```text
REF-X/
├── raw/          # immutable original export; not yet acquired
├── cleaned/      # derived, versioned cleaning outputs
├── metadata/     # data dictionary, units, tag crosswalk, provenance
├── event-logs/   # cleaning, shutdown, maintenance, operating events
└── permission/   # data-use and publication permission
```

## Current acquisition checklist

- [x] Identify the official thesis record and DOI.
- [x] Identify the related dynamic-model publication and the reported 1,240-day / 22-channel scope.
- [x] Record the distinction between published evidence and raw historian data.
- [ ] Successfully download and archive the thesis PDF.
- [ ] Confirm whether the thesis contains the complete 1,240-day data table.
- [ ] Obtain the raw historian panel and metadata.
- [ ] Obtain use/publication permission.
- [ ] Run independent, chronological historian validation.

**Do not mark REF-X as independently validated until the raw measured panel and its provenance are available.**
