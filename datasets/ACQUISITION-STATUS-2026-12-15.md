# Refinery heat-integration data acquisition – verified status

Status date: 15 December 2026  
Repository: https://github.com/Japharzadeh/Refinery-heat-integration

This file is the current evidence-based status of the eight requested acquisition workstreams. It separates data actually present, public summaries/transcriptions, files that are linked but not mirrored, and datasets that require permission from a third party. An article mentioning a dataset is not evidence that the underlying file has been acquired.

| Requested item | What is actually in the repository | What is still missing | Status |
|---|---|---|---|
| Full raw Preem LYR refinery workbook | 2013 report provenance; separate 2015 HCU appendix transcription (19 stream records + 32 temperature measurements) | Full 2013 all-unit workbook “Pinch Analysis at LYR-Data”, PFD tag crosswalks, supporting worksheets and original data-quality annotations | Author/CIT access required |
| Rijeka 61,170-point series | Six-channel published descriptive statistics, crude-property summaries, exchanger geometry; 5-minute sampling and study metadata | The actual timestamped 61,170-row operating series, raw + preprocessed files, imputation/outlier log and sensor/event metadata | Corresponding-author request required |
| Swedish refinery 212 streams | Site-level stream totals, 122 hot / 90 cold count and energy-target Table 1 transcription | The complete row-level 212-stream table and unit/area mapping | Author/refinery-owner request required |
| Thermophysical stream properties | Data dictionary, normalized canonical table, and source-specific property fields where reported; EPA selected feed HHV/density/API/elemental extract | Per-stream pressure, composition, phase, Cp(T), enthalpy, density/viscosity/conductivity, basis and provenance across target refinery datasets | Incomplete; source-specific requests required |
| 1,240-day refinery fouling series | 2020/2022 fouling case metadata, nine exchanger sections, geometry, deposition/removal and cleaning economics; paper describes daily averages | Timestamped daily plant measurements and associated operating/cleaning events | Author/plant permission required |
| Suez ADU stream table | Publicly reported aggregate scenario data, heat-savings/economics and source inconsistency notes | Supplementary Table S1 detailed hot/cold stream data, subject to SOPC confidentiality and permission | Plant-owner permission required |
| Primary-source PDF/Excel files | 22 original binaries are committed (15 EPA files, six research PDFs and one ancillary laboratory ZIP); exact hashes in `datasets/raw-public-binaries/ACQUISITION-MANIFEST.csv` | Component 3 Excel, Component 4 spreadsheets, full Preem workbook, REF-X thesis PDF and 2022 article PDF | Partial; binary mirror successful, access-gated items remain |
| Public EPA ICR files and extraction | Component 1 ACCDB, three Component 2 ZIPs and all 11 Component 1–4 docket memo PDFs mirrored; Component 3 selected 9-row facility extract plus Tables V-1 to V-3 aggregate CSVs | Component 3 Excel workbook, separate Component 4 summary spreadsheets, two oversized Component 2 ACCDB files, and any releasable non-CBI facility submission extracts | Partially complete; public binary and structured extraction committed |

## Completed public-source extraction this pass
1. EPA Component 3: a traceable nine-record paired extract from the official non-CBI facility-average tables in the EPA 2012 memorandum is in datasets/EPA-2011-Refinery-ICR/processed/component3-feed-chemistry-selected-9-records.csv; method and limits in COMPONENT-3-EXTRACTION-NOTES.md.
2. Existing public refinery data were rechecked against their provenance: Preem HCU 2015 appendix, Swedish site summaries, Rijeka 2025 process summaries and exchanger geometry.
3. Data requests 01–07 already exist under requests/. These are drafts only. No emails have been sent and no third-party data has been received during this pass.
4. The EPA overview and public paper links are recorded. **This early-pass statement is superseded by the final verified binary archive section below:** 22 original binaries were subsequently committed and rechecked against the manifest.

## Exact boundary of what cannot be self-completed
- Full Preem, Rijeka raw series, Swedish 212-stream rows, 1,240-day measurements and Suez Table S1 are not included as public machine-readable datasets in the primary sources reviewed. Access requires an author, refinery owner, or data administrator to supply the material and approve its research/reuse terms.
- No CBI data are requested, reconstructed or included.
- The public EPA Component 3 extract is feed-level refinery chemistry/physical properties. It does not provide complete process-stream pressure, Cp(T), enthalpy, flow, exchanger duty or HEN network connectivity.
- Original PDF/XLSX/ACCDB/ZIP transfer to this session's working environment failed; therefore no binary is described as downloaded or archived. The primary-source binary register records the actual state and source links.

## Recommended sequence when external responses/files become available
1. Preserve every received original file unchanged, record source URL/provider, date, licence, byte size and SHA-256.
2. Extract into a separate processed directory; never overwrite the source binary.
3. Keep measured, estimated, calculated, reconciled, imputed and simulated values in separate provenance fields.
4. Require the data dictionary, source units, sensor IDs, timestamp basis and quality flags before normalizing time-series data.
5. Run independent stream energy balances and unit checks before adding rows to datasets/normalized/core-streams-canonical-v1.csv.


## Property-field completeness
A field-by-field source matrix is archived at datasets/normalized/THERMOPHYSICAL-PROPERTY-COVERAGE-MATRIX.csv. It records source-reported, derived, partial, aggregate-only and unavailable fields without filling gaps with assumed values.

## Additional verification and deposited material (15 December 2026)
- The nine facility-level Component 3 examples in the EPA paired-table CSV were checked against the public memorandum Tables IV-1A and IV-1B.
- Three new machine-readable EPA Component 3 sector-level tables were committed: Table V-1 equal-weight averages/ranges (16 component rows), Table V-2 throughput-weighted averages and estimated annual throughputs (16 rows), and Table V-3 analyte-range facility counts (24 rows). These are public non-CBI aggregate results, not raw process-stream data.
- A six-variable Rijeka raw-time-series dictionary and an explicit acquisition/QA specification were added. The existing six-variable summary statistics and exchanger/crude metadata remain the only numerical Rijeka data in the repository; the 61,170 timestamped observations have not been received.
- EPA Component 3 structure and grouped totals can be checked with `datasets/EPA-2011-Refinery-ICR/validate_component3_public_extracts.py`.

**The overall acquisition is still incomplete.** No new author/refinery-owner datasets were received in this pass. Original public binary acquisition was subsequently completed for 22 files, as detailed in the final verified archive section below. No access requests were sent.

## EPA public file locator update
The official EPA landing page links were followed to record specific public docket IDs. The full component-by-component artifact index is now stored in `datasets/EPA-2011-Refinery-ICR/EPA-DOCKET-ITEM-CROSSWALK.csv`. It includes the Component 1 and 2 memoranda, Component 3 memo/workbook, all eight Component 4 unit-level source-testing summaries, and the 0064–0069 facility submission range. At the time this intermediate docket-index update was written, original binaries were not yet mirrored. This statement is superseded by the final verified archive inventory below.

## Primary-source binary pass (15 December 2026)
A GitHub Actions run (run ID `49439098957`) successfully downloaded and signature-checked ten original public binaries, including:
- EPA Component 1 non-CBI ACCDB;
- EPA Component 2 all-pollutants ZIP, HEM inputs ZIP, and refinery map ZIP;
- Preem LYR 2013 full-report PDF and separate 2015 HCU thesis PDF;
- Swedish refinery 2020 paper, Suez ADU 2023 paper, and 2020 refinery fouling paper PDFs;
- TUM continuous-distillation laboratory ZIP (ancillary, non-refinery).

Total verified source bytes: 144,738,852 (10 source files). The compressed Actions artifact is 88,709,758 bytes; manifest contains the HTTP result, byte count and SHA-256 for each source. ZIP archives passed integrity tests, PDFs passed signature/page-count checks, the Access file identifies as a Microsoft Access database, and the TUM ZIP MD5 matches the Zenodo publisher metadata.

The first `git push` was rejected because `main` moved forward during the workflow. It was a stale-ref race, not a file/download failure. The archive is preserved in the Actions artifact; a subsequent workflow revision will rebase on latest `main` and retry. Do not mark the binaries as committed until the repository tree confirms them.

Outstanding binary failures/limits: EPA docket PDF downloads returned 403; the first PMC request for Rijeka returned HTML instead of PDF; the first Taylor & Francis PDF endpoint returned 403; an incorrect guessed Imperial thesis API URL returned 404. The direct MDPI/Spiral URLs have now been corrected in the download script for a clean retry. The full EPA Component 2 ACCDBs (569.78 MB and 220.07 MB) are over the per-file threshold and were not committed.

## Final verified public-binary status (15 December 2026)
A successful GitHub Actions run committed 22 original source files to `main` (total 163,089,033 bytes). The exact paths, sizes, HTTP codes and SHA-256 hashes are in `datasets/raw-public-binaries/ACQUISITION-MANIFEST.csv`. The mirror contains 15 EPA binaries (four public data packages plus 11 docket PDFs), six refinery research PDFs and one clearly separated ancillary TUM laboratory ZIP.

The Component 3 workbook, separate Component 4 summary spreadsheets, two oversized Component 2 ACCDB files, REF-X 2020 thesis PDF and 2022 dynamic-fouling article PDF remain unmirrored. Two PDF downloads failed (HTTP 530 and 403 respectively); oversized files were excluded by the repository limit. These limitations do not change the author/owner access requirements for private plant historian data.


## Definitive acquisition result — latest verification (15 December 2026)
This section supersedes earlier provisional transfer notes in this file. GitHub Actions run [49498241712](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49498241712) completed successfully and pushed archive refresh commit `950439c`. The current Git tree was queried after the push and confirms **22 original binary files totalling 163,089,034 bytes** under `datasets/raw-public-binaries/`. The latest manifest contains **25 attempts: 22 downloaded and 3 failed**. The failures are the 2022 Taylor & Francis PDF (HTTP 403), the 2020 Imperial REF-X thesis PDF (HTTP 522), and the Mendeley EU28 workbook (HTTP 401; its public API download endpoint requires OAuth authorization). The EU28 workbook is not mirrored. Its public metadata page confirms the workbook is 81.4 kB and CC BY 4.0, but its refinery subset is reboiler/condenser heat aggregates, not full stream records.

The full Preem LYR workbook, Rijeka 61,170-row time series, Swedish 212-stream table, REF-X 1,240-day historian export and confidential Suez Table S1 remain unavailable without author/refinery-owner delivery and reuse approval. EPA Component 3 and Component 4 summary spreadsheets and the 569.78 MB / 220.07 MB Component 2 Access databases also remain unmirrored. Request drafts exist, but **no emails have been sent**. See `datasets/FINAL-ACQUISITION-RESULT-2026-12-15.md` for the detailed verified boundary and next steps.


## Latest correction and additions — 15 December 2026

This addendum supersedes any earlier status statements in this file that say the EU28 workbook was not mirrored or that only 22 original binary objects are present across the full dataset repository.

- `datasets/raw-public-binaries/` contains 22 original binary files (163,089,034 bytes).
- The original EU28 XLSX is additionally stored at `datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx` (83,341 bytes; SHA-256 `c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e`). Total: 23 original binary objects across both archive locations.
- Nynas refinery distillation Table 5 is now transcribed as 22 published stream rows (15 hot, 7 cold) in `datasets/Nynas-refinery-2011/`, with a separate non-destructive duty-reconciliation QA CSV. This is a published table transcription, not raw historian data.
- The 2020 Swedish 212-stream article cites the 2013 Preem LYR report. A common underlying stream source is plausible but not yet confirmed. The Preem/CIT workbook is the first acquisition target; a crosswalk must resolve whether the 212-row set is a subset or revision before it is counted as another independent dataset.
- EPA's official page confirms that the Component 3 spreadsheet and Component 4 unit spreadsheets exist. The current guessed docket attachment endpoints returned HTTP 403; the spreadsheet files are not marked acquired. EPA's own public page is the authoritative locator: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector
- Still not received: Preem full-site workbook, Rijeka 61,170-row time series, REF-X 1,240-day/22-channel historian series and Suez confidential detailed stream table. No author or owner emails have been sent; request drafts remain under `requests/`.
