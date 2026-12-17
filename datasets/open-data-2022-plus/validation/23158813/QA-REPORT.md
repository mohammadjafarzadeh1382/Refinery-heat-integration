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
- README installation count claim: 4 488; dictionary plant-row claim: 30, 4 645.
- Build-ID mismatch: True. The dictionary refers to an earlier build directory and must not be treated as authoritative for this archive until reconciled.

## Refinery relevance
- Facility-master rows classified as refinery by sector or route: 117.
- Unique refinery facility IDs: 117; countries represented: 24.
- Refinery rows with Concawe source tags: 93; no facility names, IDs or coordinates are exported in the aggregate summary.
- The plant master is bottom-up pre-anchoring energy data. Carrier files are a separate anchored layer; do not sum them into the master.
- Useful heat and hydrogen are not fuel carriers to add into totals; accounting_basis must be filtered before summing.

## Scientific-use boundary
- Suitable for annual refinery energy-demand, production and emissions context, country-level comparison and heat-integration screening.
- Not suitable for reconstructing exchanger duty, stream temperatures, flow rates, fouling resistance, cleaning cycles or transient operation.
- No plant-level identity or coordinates are redistributed in the refinery aggregate summary because the licence notice says Concawe-derived refinery identity fields remain pending permission.

## Disposition
- Archive checksum and Parquet structure audit is reproducible.
- Use only the exact 2023_20261003-1738 manifest and its Parquet schemas for this version.
- Resolve the stale data-dictionary build reference and confirm Concawe permissions before any plant-level refinery identity use.
