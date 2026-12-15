# Raw refinery data acquisition register — 15 December 2026

This register separates true raw refinery data from published aggregates, laboratory datasets, derived values and access-gated historian files. It is intentionally conservative: no synthetic or reverse-engineered rows are counted as raw refinery observations.

## Highest-value newly confirmed public route: EPA Component 3

The US EPA's 2011 Petroleum Refinery Information Collection Request includes a Component 3 distillation-feed spreadsheet. The EPA's technical memorandum reports 130 facility submissions. The workbook contains five tabs, including **Non-CBI Raw Data**, facility averages, facility information and aggregate data. The raw tab is a compilation of facility-submitted sample results. Thirty CBI submissions are represented only in an anonymized aggregate, not as identifiable refinery records. The memo says some values were not fully quality-checked and should be treated as representative of industry submissions rather than final validated values.

This is genuine refinery-derived sample data and is valuable for crude/feed characterization, but it is **not** a hot/cold process-stream table: it does not by itself provide stream supply/target temperatures, exchanger duties or HEN matches. The public spreadsheet is referenced from the official EPA page/docket but was not present in the existing 22-file binary archive. Do not mark it downloaded until the actual XLSX is retrieved and its hash verified.

Primary evidence:
- EPA landing page: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector
- EPA Component 3 memo: https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0078/content.pdf
- Docket: https://www.regulations.gov/docket/EPA-HQ-OAR-2010-0682/document

## EPA data already archived

The repository already contains 15 EPA binaries (Component 1 non-CBI database, Component 2 ZIP/HEM files, aerial maps and Component 1–4 docket memoranda). The Component 1 database and Component 2 inventories are operational/process/emissions context, not raw thermal stream tables. The Component 4 PDFs describe selected source tests; the corresponding summary spreadsheets still need acquisition and schema review. EPA identifies facility-submitted raw Component 1–4 documents in docket records 0064–0069.

## Additional public dataset discovered

Ma et al. (2024) deposited global refinery plant-level process-unit carbon-emissions/decarbonization workbooks on Zenodo. The record lists seven XLSX files, including a plant-level, process-unit-based carbon-emissions workbook. These are useful for refinery/unit context and emissions analysis, but they are **not** raw temperatures, mass flows, heat capacities or exchanger duties and must not be used as HEN stream data.

Zenodo record: https://zenodo.org/records/14059681

## Status of raw data that remain access-gated

- Preem LYR full stream workbook: CIT/Preem access required.
- Rijeka CDU 61,170-row five-minute historian data: corresponding-author request required.
- Swedish refinery 212-row stream table: author/refinery-owner request required.
- REF-X 1,240-day, 22-channel historian data: author/refinery-owner request required.
- Suez ADU detailed stream table: owner permission required.
- EU28 XLSX: public dataset, but previous API download attempt returned HTTP 401; its refinery values are reboiler/condenser aggregates, not complete stream data.

## Exact distinction required in all downstream analysis

1. **Raw measurements/submissions:** source-provided facility observations; preserve unchanged and retain source IDs/flags.
2. **Published transcriptions:** exact values manually transcribed from a paper/table; not raw instrument files.
3. **Aggregates:** facility or sector totals; never expand into invented stream rows.
4. **Derived values:** calculated CP, duty, properties or normalized values; retain formulas and source fields.
5. **Synthetic/benchmark data:** useful for algorithm testing only; never claim industrial validation.

The machine-readable companion is `RAW-REFINERY-DATA-PRIORITY-REGISTER.csv`.
