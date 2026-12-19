# Dataset acquisition and relevance register — 2026-12-19

Scope: refinery process integration, heat-exchanger-network (HEN) modelling, fouling analysis, and independent validation.

This register distinguishes downloadable public files from reports, derived data, request-only data, and synthetic samples. A public download does not automatically mean that it is raw historian data or suitable for independent validation.

## Ranked acquisition assessment

| Rank | Source | Download status | Evidence type | Relevance to this study | Recommended use |
|---:|---|---|---|---|---|
| 1 | Preem Lysekil — Pinch Analysis at Preem LYR (2013) | Public PDF available | Published refinery energy inventory and derived stream/utility analysis; not the underlying raw stream workbook | Very high for HEN / pinch / energy-integration method benchmarking | Archive the citation and link; use reported stream/utility results and clearly label derived/estimated values. Do not represent it as raw historian data. |
| 2 | EPA ICR Component 1 | Direct public ACCDB listed by EPA (56.75 MB) | Non-CBI refinery process/control questionnaire database | High as contextual/process-unit/equipment/energy-use metadata; not a time-series exchanger dataset | Download and inspect schema, facility IDs, fields and coverage before using in analysis. |
| 3 | EPA ICR Component 3 | Public spreadsheet listed by EPA; docket-linked | Distillation-feed composition; 130 facility submissions described in EPA memo, with CBI values partly aggregated | Medium-high as feed chemistry / crude-property context; no HEN or exchanger time series | Download spreadsheet and memo; inspect facility attribution, analytes, units, missingness and QA notes. |
| 4 | EPA ICR Component 4 | Public unit-specific memos and spreadsheets listed by EPA | Emissions source tests for refinery units (FCC, delayed coker, reformer, hydrogen, SRU, cooling water, fuel gas, wastewater, etc.) | Low-medium; useful process context, not direct fouling or HEN validation | Select only unit-specific files that add relevant operating/energy context; do not bulk-import unrelated emission reports. |
| 5 | EPA ICR Component 2 | Public ZIP listed by EPA (31.88 MB); larger ACCDB also listed | Emissions inventory | Low for core HEN/fouling model; potentially useful for environmental co-benefit analysis | Prefer the ZIP over the 569.78 MB ACCDB if an emissions extension is pursued. |
| 6 | OIL-019 Sample (Hugging Face) | Public sample files; dataset card states ~14.1 MB | Explicitly synthetic refinery sample; CC-BY-NC-4.0 stated on dataset card | Low for scientific evidence; useful for pipeline/software tests only | Keep isolated under synthetic/test data; never use as real industrial validation. Review license before redistribution. |
| 7 | Esfahan refinery CDU preheater fouling study (2013) | Article page/abstract accessible; raw underlying plant files not confirmed publicly downloadable | Published field-study results and figures based on process/maintenance information | High topical relevance to fouling and operating variables, but not a verified downloadable raw dataset | Cite and extract only clearly reported values/figures with provenance; do not claim access to raw plant records. |
| 8 | Rijeka refinery preheat exchanger time series (2025 paper) | Not public download; authors say data available on request | Real industrial time series, 61,170 five-minute samples as described in the paper/report | Very high for fouling model development | Request the raw data, metadata, pressure/pressure-drop tags and cleaning/maintenance events from the authors. |
| 9 | Preem underlying stream-extraction workbook / LYR-Data appendices | Not confirmed as public download; 2013 report says supporting stream file is administered by CIT | Detailed stream-level data and calculation background, some estimates | Potentially very high for HEN | Request the workbook and supporting PFD/stream identification files from CIT/Preem/Chalmers. |
| 10 | REF-X, Swedish 212-stream set, Suez raw data | Identity/source file not verified in the reviewed material | Unverified claims | Unknown | Do not download, cite, or register as verified until a primary source and exact file are found. |

## Primary source links

- EPA refinery ICR landing page: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector
- EPA Component 1 ACCDB (56.75 MB): https://www.epa.gov/sites/default/files/2016-06/petroleumrefineryicr_component1_non-cbi_master_copy_to_post.accdb
- EPA Component 2 ZIP (31.88 MB): https://www.epa.gov/sites/default/files/2016-07/petrefactualemissionshapcapotherthru20140131.zip
- EPA Component 3 technical memorandum: https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0078/content.pdf
- EPA Component 3 docket document: https://www.regulations.gov/document/EPA-HQ-OAR-2010-0682-0078
- Preem Lysekil 2013 report PDF: https://publications.lib.chalmers.se/records/fulltext/193621/193621.pdf
- Preem Lysekil 2014 report page: https://research.chalmers.se/en/publication/198580
- Rijeka fouling paper: https://doi.org/10.3390/s25164936
- Esfahan refinery fouling paper: https://doi.org/10.1016/j.applthermaleng.2012.08.025
- OIL-019 synthetic sample card: https://huggingface.co/datasets/xpertsystems/oil019-sample

## Important source limitations

1. Preem report states stream data were extracted from PFDs, process-computer screen dumps, studies and process-engineer input; some unavailable values were estimated. The underlying stream workbook is administered by CIT. The public PDF is therefore a derived research/reference source, not a raw historian export.
2. EPA Component 3 memo states 130 facility submissions were received; 30 CBI submissions are represented only in an aggregate dataset that cannot be traced to an individual refinery. EPA also notes that some values were quality checked but the spreadsheet should not be treated as final.
3. EPA Components 2 and 4 are emissions-oriented. They must not be described as exchanger historian or fouling datasets.
4. Rijeka data availability is by request to the authors, not a confirmed public download.
5. The OIL-019 sample is explicitly synthetic and must be kept separate from real industrial evidence.
6. No source in this register currently supplies the full combination of raw refinery historian tags, exchanger-level pressure/temperature/flow histories, tag crosswalk, and cleaning/maintenance event log required for strong independent validation.

## Recommended acquisition order

1. Download and inspect EPA Component 1 and Component 3 files; record exact file hashes, workbook/table schemas, facility identifiers, units and missingness.
2. Download the EPA Component 4 spreadsheets selectively only where they support a defined process-unit sub-question.
3. Download the EPA Component 2 ZIP only if emissions/co-benefits are included in the paper.
4. Use the Preem PDF as a published refinery HEN reference; separately request the underlying stream workbook from CIT/Preem.
5. Request Rijeka raw time series and event metadata from the authors.
6. Keep synthetic OIL-019 solely in a clearly labelled test/benchmark area, if needed.

## Storage and provenance policy

- Do not commit credentials, private plant records, CBI, or data received under a non-redistribution agreement.
- Before mirroring third-party files, check the source's redistribution/license terms. If unclear, store a citation, source URL, metadata, checksum and retrieval script rather than the binary.
- Do not commit large binary files blindly. Inspect file size, format, license, contents and Git/LFS constraints first.
- Every downloaded file must have a source record, retrieval date, SHA-256, license/access note, evidence class (raw / published transcription / derived / synthetic), and a short description of permitted research use.
- Do not use any of these public reference datasets as a substitute for independent raw historian validation.
