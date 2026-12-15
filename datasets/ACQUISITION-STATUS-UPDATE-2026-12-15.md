# Additional acquisition and source-verification update — 15 December 2026

This update records primary-source checks and newly structured published evidence. It does **not** claim receipt of restricted raw data.

## Newly verified published evidence

### Swedish refinery 212-stream case
The open-access 2020 paper confirms 16 process units in seven process areas; 90 cold and 122 hot streams; aggregate cold-stream heat demand 1,226 MW; aggregate hot-stream cooling demand 1,372 MW; 409 MW furnace heat; 167 MW process steam; 650 MW direct process heat recovery; 25 MW additional HP boiler steam; and 434 MW current hot utility. The source says the majority of stream temperatures and heat loads were collected in 2008 with process-engineer assistance. The article does not provide a complete machine-readable 212-row table.

Structured evidence file: `datasets/Swedish-refinery-2020/processed/published-site-energy-evidence.csv`.

Primary source: https://www.mdpi.com/1996-1073/13/4/958

### Rijeka 2025 fouling study
The open-access article confirms 61,170 five-minute observations from one CDU exchanger, six channels (two mass flows and four temperatures), and the published AES exchanger geometry. The article's Data Availability Statement says the data are available on request from the corresponding authors. The repository has the six variables' published descriptive statistics and now also stores a structured source metadata file. Neither file contains the raw chronological observations.

Structured metadata: `datasets/refinery-fouling-2025/processed/published-source-metadata.csv`.

Primary source: https://www.mdpi.com/1424-8220/25/16/4936

### Preem LYR
The public 2013 report confirms an 18-unit refinery inventory and provides aggregate energy context. It explicitly states that the detailed workbook and background material are administered by CIT. The 2015 HCU appendix remains a partial public transcription, not the full refinery stream inventory.

Structured published aggregate evidence: `datasets/Preem-LYR-2013/processed/published-refinery-energy-context.csv`.

Primary source: https://research.chalmers.se/en/publication/193621

### EU28 industrial process/waste heat data
The Mendeley landing page confirms a CC BY 4.0 dataset compiled across paper, chemical, refinery and food sectors. Its refinery data are based on distillation-column reboilers and condensers, not complete refinery hot/cold process-stream inventories. The 81.4 kB XLSX binary download failed with HTTP 401 in the acquisition run and is not in this repository. The public preview aggregates are already stored in `datasets/EU28-industrial-waste-heat-2020/processed/sector-summary-preview.csv`.

Primary source: https://data.mendeley.com/datasets/gyxjmvzbx8/1

## Access-gated items — still not obtained

1. Preem LYR full `Pinch Analysis at LYR-Data` workbook and PFD/tag crosswalk: CIT/Preem permission required.
2. Rijeka 61,170-row chronological historian data: corresponding-author request required.
3. Swedish refinery 212 individual stream records and unit mapping: author/refinery-owner request required.
4. REF-X 1,240-day daily historian series (five flow and seventeen temperature channels): author/refinery-owner request required.
5. Suez ADU supplementary Table S1: source paper identifies underlying plant data as confidential; plant-owner permission required.
6. EU28 full XLSX: public dataset, but authenticated download was not completed; no preview values have been presented as the full workbook.

## Integrity rules
- Aggregate source figures are stored as aggregate evidence, not expanded into fictitious stream rows.
- Summary statistics are not raw observations.
- A paper's figure or table is not an independent validation dataset when derived from the same source.
- No email is claimed as sent and no third-party permission is claimed as granted.
- These files improve traceability and reproducibility but do not close the outstanding primary-data access requests.

## Completion status
Public article-level data extraction: updated.  
Raw access-gated refinery datasets: outstanding.  
Full research completion: not yet achieved.
