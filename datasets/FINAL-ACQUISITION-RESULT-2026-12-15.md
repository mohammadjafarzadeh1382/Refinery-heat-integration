# Final data-acquisition result — 15 December 2026

Repository: https://github.com/Japharzadeh/Refinery-heat-integration  
Branch: `main`  
Latest acquisition workflow: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49498241712  
Verified acquisition commit: `950439c1af6f7e3290f384800a723b37b2af60de`

## What is actually archived

The GitHub tree was independently checked after the workflow completed successfully:

- **22 original binary files** are present under `datasets/raw-public-binaries/`.
- Total original binary size: **163,089,034 bytes**.
- The original raw-public-binaries acquisition manifest contains **25 attempts: 22 downloaded and 3 failed**. A separate follow-up recovery manifest later records the EU28 XLSX as a successful download.
- Every successful manifest row records its source URL, observed byte count, SHA-256 and HTTP status.
- The GitHub Actions run completed successfully; its acquisition, artifact-upload and commit/push steps all succeeded.

The 22 files comprise:
- **15 EPA items:** Component 1 non-CBI Access database; three Component 2 ZIP packages; and eleven Component 1–4 docket memorandum PDFs.
- **Six refinery research PDFs:** Preem LYR 2013 report, Preem HCU 2015 thesis, Swedish refinery 2020 paper, refinery fouling 2020 paper, Rijeka 2025 paper and Suez ADU 2023 paper.
- **One ancillary laboratory ZIP:** TUM continuous-distillation mini-plant data. This is not a refinery dataset and must remain separately labelled.

The binary inventory and exact hashes are in `datasets/raw-public-binaries/ACQUISITION-MANIFEST.csv`.

## Last acquisition run: three items did not download

| Source file | Result | Interpretation |
|---|---|---|
| Taylor & Francis 2022 dynamic-fouling PDF | HTTP 403 | Publisher endpoint blocked the automated download. |
| Imperial 2020 REF-X PhD thesis PDF | HTTP 522 | Repository/CDN transfer failed. The published measurement-scope evidence is documented separately, but the thesis PDF itself is not archived. |
| EU28 industrial process/waste-heat XLSX (Mendeley) | HTTP 401 | The public dataset page confirms the 81.4 KB XLSX and CC BY 4.0 licence, but the API download endpoint used by the runner requires OAuth authorization. The XLSX was not in GitHub after that first failed attempt; a later retry recovered and verified the original workbook at `datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx` (83,341 bytes; SHA-256 `c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e`). |

The EU28 workbook is a multi-sector industrial process/waste-heat dataset. Its refinery subset is based on distillation reboiler/condenser heat aggregates, not complete hot/cold process-stream records. The original XLSX bytes are archived at `datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx` with the publisher-reported SHA-256.

## Important EPA source files still missing

The EPA's current public landing page explicitly lists a non-CBI Component 3 spreadsheet and separate Component 4 summary spreadsheets for FCC, delayed coker, catalytic reformer, hydrogen plant, sulfur recovery, cooling water, fuel gas and wastewater. Their corresponding docket memo PDFs are archived, but the spreadsheet attachments themselves were not downloaded. An OMB.report candidate called `Component 3 Table 3` (record 23802001; original XLS link `https://omb.report/icr/201102-2060-003/doc/original/23802001.xls`) has been identified. Its content could not be retrieved or inspected, so it remains a candidate attachment rather than a verified copy of EPA's final five-tab workbook.

The two largest Component 2 Access databases (569.78 MB and 220.07 MB) are also not in the repository because they exceed the 99 MB single-file threshold configured for this Git archive. Their official EPA source URLs remain in the binary index. These files should be stored in a suitable large-file/object-storage location if needed, rather than split or altered without a documented reason.

## The essential refinery operating datasets are still access-gated

The following primary datasets are not available as openly downloadable machine-readable files in the cited sources. They have not been fabricated or reconstructed from plots:

1. **Preem LYR:** the full `Pinch Analysis at LYR-Data` workbook, with all unit worksheets, process-stream tags and calculation backgrounds. The archived Preem report and 2015 HCU appendix transcription are only partial substitutes.
2. **Rijeka refinery:** the actual 61,170-row, six-channel, five-minute operating/fouling series. The paper's published summaries and exchanger metadata are archived; the chronological raw data require a corresponding-author response.
3. **Swedish refinery:** the complete 212 stream rows (122 hot, 90 cold) and their process-unit mapping. Published site-level summaries are archived, not the row-level workbook.
4. **REF-X refinery preheat train:** the 1,240-day historian export (five flow and seventeen temperature channels). The literature establishes the scope and preprocessing, but the actual daily raw data are not supplied as a public downloadable file.
5. **Suez ADU:** detailed supplementary Table S1. The article reports the plant data as confidential; plant-owner permission is required.
6. **Complete stream thermophysical properties:** no single source provides complete pressure, composition, phase, Cp(T), enthalpy, density, viscosity and conductivity for all target refinery streams. The repository's field-level coverage matrix records source-reported, derived, partial and missing fields.

Draft requests are stored in `requests/`, but **no emails have been sent and no third-party access has been granted**. The connected tools available in this session do not include an email-sending action, so no messages are represented as sent.

## Existing analysis and quality-control material

The repository already contains the normalized stream table, source crosswalks, property-coverage matrix, independent stream energy-balance audit, data dictionaries, EPA aggregate transcriptions and validation scripts. These are useful research inputs, but they do not fill the missing historian rows or confidential full stream tables. Derived heat-capacity-flow values remain labelled as derived; reported measurements and estimates are not silently mixed.

## Additional source now archived: Nynas refinery stream transcription

Gunnarsson and Magnusson (2011), Chalmers University of Technology, *Pinch analysis of Nynas refinery — an energy efficiency study*, Table 5, printed page 22, has been transcribed into `datasets/Nynas-refinery-2011/`. The folder contains 22 published distillation-section stream rows (15 hot, 7 cold) and a separate derived `mCpΔT` duty-reconciliation CSV. Source values are preserved. The QA file flags a Cold/temperature-direction conflict in stream 9 and >5% relative duty differences in rows 10C, 11A, 11B and 11C. This is a published table transcription, not a raw historian export or a full-refinery workbook; reuse rights for the thesis table must be checked before redistribution.

## Preem / Swedish source relationship

The 2020 Swedish 212-stream paper cites the 2013 Preem LYR report as reference 44. The source lineage may be shared. Until a stream-ID, unit and date crosswalk is obtained, the 2020 and 2013 descriptions are not counted as two independent refinery datasets. The CIT/Preem full workbook is the first-priority request; a separate 212-row request is now focused on provenance clarification.

## Completion decision

**Public binary archiving: 23 original binary objects verified (22 under `raw-public-binaries`, plus EU28 XLSX under `recovered-public`).**  
**Public refinery stream sources: Nynas 22-row table transcription added, in addition to prior cases.**  
**Overall primary refinery-data collection: not complete.**

The next genuine completion milestone is not another transcription: it is receipt of the Preem, Rijeka, Swedish and REF-X source files from their data owners/authors, plus an approved non-confidential Suez extract if obtainable. Once delivered, each file can be preserved with its original metadata, licence, hash and quality flags and then integrated into the normalized tables.


## Latest acquisition addendum — 15 December 2026

The Nynas Table 5 transcription and its source-table duty-reconciliation screen are committed. The screen explicitly excludes the condensation intervals (5B, 10B and 11B) and stream 8's source-derived CP from independent sensible-heat checks. The EU28 workbook has also been recovered after the earlier HTTP 401 attempt; see the corrected counts above. The Preem/Swedish provenance link has been added to the register and to the request drafts.

The remaining essential operational gaps are unchanged: full Preem/CIT workbook, chronological Rijeka data, REF-X historian measurements, and Suez detailed stream table still require delivery/permission from the relevant authors, CIT or refinery owner. The 2020 Swedish 212-stream publication may share the Preem source; do not treat it as a separate data acquisition until confirmed. The EPA companion spreadsheets are publicly identified by EPA but were not retrieved through the blocked docket attachment endpoints. No email requests were sent.


## Addendum: Zawiya CDU 2026 published stream-table version

A second published version of the Zawiya Unit 10 atmospheric-distillation stream set has been added from Ali et al. (2026), Table 1, pages 157–158:
- 9 rows: 6 hot and 3 cold;
- temperatures, heat-capacity flow rates and enthalpy-change magnitudes transcribed;
- all nine source-table CP·|ΔT| checks pass at printed precision;
- C-1 and C-2 residuals of 0.006 and 0.008 kW match the authors' explanation of CP rounding.

The paper identifies this as the same CDU studied by Rahouma et al. (2022), and reports a 374.4 kW difference in hot-utility target from that earlier version. This has been preserved as a second published data version, not counted as an independent refinery or independent operating campaign. The canonical table is now 199 rows from 17 selected source files. The source folder explicitly identifies the lack of historian data, row-level measurement flags and full exchanger design/economic details.

Repository path: `datasets/Zawiya-refinery-CDU-2026/`.


## Additional public stream records now archived

Two further source tables have been added to the repository:

1. **Zawiya CDU (2026):** 9 streams, 6 hot and 3 cold, with source temperatures, CP and enthalpy changes. All nine source-table arithmetic checks pass. This is a second published version of the same Unit 10 CDU studied by Rahouma et al. (2022), not a new independent refinery.
2. **Shiraz Oil Refinery (2016):** 7 streams and 6 existing exchanger records. The authors state that Q was calculated from operating temperatures and flow data; the seven duties are marked source-derived and excluded from independent duty-validation counts.

The canonical table has therefore expanded from 190 to **206 rows across 18 selected source files**. Raw published tables, network/exchanger schedule data, and provenance-aware QA outputs are stored separately.


## Added Kaduna refinery VDU source

Eight PFD-derived streams (four hot, four cold) from the 2021 Kaduna Refinery and Petrochemical Company VDU paper have been archived and normalized. Source units were converted to kW and kW/K, with original values retained. Because the paper defines Q from CP and endpoint temperatures, these eight duties are marked formula-derived and are excluded from independent duty-validation counts.

The canonical table now contains **223 stream/segment records from 20 selected source files**. This expands the published refinery case coverage but does not close the access-gated historian-data gaps.


## Additional EPA Component 3 acquisition lead

The OMB.report ICR listing identifies an original XLS attachment named “Component 3 Table 3” (record 23802001; uploaded March 2011). Its record and direct original-file URL are now recorded in the acquisition report and EPA request draft. The OMB mirror describes the file as a spreadsheet, but its contents were not accessible from the current environment; therefore it is not counted among downloaded files and is not assumed to be the five-tab final dataset until EPA confirms or the file is inspected. The official EPA page continues to identify the public non-CBI Component 3 spreadsheet and Component 4 unit summary spreadsheets.


## Current repository and validation snapshot — 15 December 2026

The latest verified GitHub canonical table contains **223 stream/segment records from 20 selected source datasets**. This is a count of rows and source datasets, not 20 independent refinery sites. It includes published table transcriptions, data versions and exchanger-side segments; measured, source-derived and model-derived fields remain separately labelled.

The latest GitHub Actions normalization/profile run [49615442546](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49615442546) and non-destructive QA screening run [49615442465](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49615442465) both completed successfully. The normalized audit files were fetched again after the runs; the canonical stream table contains 223 data rows, the row-level duty audit contains 180 records and the dataset-level summary contains 19 rows.

Additional public refinery cases now represented in the source files include:
- Nynas 2011: 22 published distillation-section segments with phase-change and source-derived CP exclusions.
- Shiraz 2016: 7 published process streams and 6 existing exchanger records; source Q values are formula-derived.
- Kaduna VDU 2021: 8 PFD-based streams; source Q values are formula-derived.
- Zawiya CDU: original 2022 table and 2024/2026 publication lineage, with C-1/C-2 duty inconsistencies retained as source-version differences.
- Azzawiya ARC 2026: 6 exchanger matches represented as 12 hot/cold exchanger-side segments; crude-side CP is reported and individual hot-side CPs/duties are derived.

Binary archive count: 22 original files under `raw-public-binaries/` plus the original EU28 XLSX under `recovered-public/` = **23 binary objects**. The EU28 XLSX is 83,341 bytes and its verified SHA-256 is `c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e`.

The primary raw-data gaps have **not** been closed: Preem/CIT full stream workbook, Rijeka chronological measurements, REF-X daily historian series, Suez confidential stream supplement, EPA Component 3/4 spreadsheet binaries and the large Component 2 Access databases remain outstanding. The 212-stream Swedish case must first be crosswalked against the Preem source. No author/owner emails were sent.
