# IndustryForge 2023 archive and refinery-context audit

## Source and version
- Zenodo record 23158813; immutable archive version 2023_20261003-1738; CC BY 4.0 with third-party notices.
- This is annual plant-level energy/production/CO2 context, not exchanger-level process data or historian time series.

## Integrity
- Checksum entries verified: 30; failures: 0.
- Parquet files profiled: 23; facility master rows: 4488; unique facility IDs: 4488.
- Embedded QA status counts: {'pass': 75, 'warn': 16, 'n/a': 5}.

## Documentation discrepancy
- README build ID: 2023_20261003-1738; data-dictionary build ID: 2023_20260815-0517.
- README installation count claim: 4 488; dictionary row-count claim: 4 645; dictionary column-count claim: 82.
- Actual facility master: 4488 rows, 83 columns. Build-ID mismatch: True; the dictionary refers to an earlier build directory and stale row/column counts, so the Parquet schema is authoritative for this archive.

## Refinery relevance
- Facility-master rows classified as refinery by sector or route: 117.
- Unique refinery facility IDs: 117; countries represented: 24.
- Refinery rows with any Concawe lineage tag: 93; direct Concawe id_feed/coord_feed/coord_source counts are 4/4/4. No facility names, IDs or coordinates are exported. Provenance distributions, anchor coverage and aggregate totals are separately recorded.
- Plant-master production total: 548.14 Mt/y versus reported national refinery anchor 546.11 Mt/y; difference 0.371% (scope/reconciliation check only).
- Annual refinery heat demand: 328.88 TWh/y; direct electricity: 59.20 TWh/y; ETS-verified CO2: 121.93 Mt/y.
- Derived aggregate heat intensity: 0.600 MWh/t; this is an annual screening ratio, not exchanger duty or measured process intensity.
- The plant master is bottom-up pre-anchoring energy data. Carrier files are a separate anchored layer; do not sum them into the master.
- Useful heat and hydrogen are not fuel carriers to add into totals; accounting_basis must be filtered before summing.
- The aggregate production-to-anchor comparison is a scope/reconciliation check, not independent validation; annual heat intensity is a derived screening ratio, not a unit-operation parameter.

## Scientific-use boundary
- Suitable for annual refinery energy-demand, production and emissions context, country-level comparison and heat-integration screening.
- Not suitable for reconstructing exchanger duty, stream temperatures, flow rates, fouling resistance, cleaning cycles or transient operation.
- No plant-level identity or coordinates are redistributed in the refinery aggregate summary because the licence notice says Concawe-derived refinery identity fields remain pending permission.

## Disposition
- Archive checksum and Parquet structure audit is reproducible.
- Use only the exact 2023_20261003-1738 manifest and its Parquet schemas for this version.
- Resolve the stale data-dictionary build reference and confirm Concawe permissions before any plant-level refinery identity use.


## Critical heat-intensity lineage audit — 17 December 2026

The refinery master contains 117 refinery facility rows, of which 116 have both production and process-heat demand. The country-level aggregate ratios in `REFINERY-AGGREGATE-SUMMARY.csv` are all 0.600 MWh/t. This is not evidence that 24 national refinery fleets independently exhibit identical measured heat intensity.

The source project's own method documentation states that refinery process heat is generated bottom-up as production multiplied by a route intensity; process heat has no Eurostat final-energy anchor and is summed over curated plant sources. Therefore this field is a model-derived recipe/output, not an independently measured plant heat-demand value. It must not be used to:
- calibrate or validate a refinery heat-demand model as if it were measured;
- infer exchanger duty, stream-level temperatures, heat-capacity flow or fouling;
- claim observed cross-plant or cross-country heat-intensity variation.

Use it only as a model scenario/context variable, clearly labeled as assumed/derived. The new `REFINERY-HEAT-INTENSITY-AUDIT.csv` reports the row counts and ratio range by country. The audit script now computes this explicitly on each run.

Source method reference: IndustryForge documentation, “How it is wired” and “Assumptions register” (process heat is a bottom-up sum of production × intensity): https://git.persee.minesparis.psl.eu/energy-alternatives/industryforge/-/tree/main
