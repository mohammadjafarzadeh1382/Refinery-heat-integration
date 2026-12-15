# Final data-acquisition result — 15 December 2026

Repository: https://github.com/Japharzadeh/Refinery-heat-integration  
Branch: `main`  
Latest acquisition workflow: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49498241712  
Verified acquisition commit: `950439c1af6f7e3290f384800a723b37b2af60de`

## What is actually archived

The GitHub tree was independently checked after the workflow completed successfully:

- **22 original binary files** are present under `datasets/raw-public-binaries/`.
- Total original binary size: **163,089,034 bytes**.
- The latest manifest contains **25 acquisition attempts: 22 downloaded, 3 failed**.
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
| EU28 industrial process/waste-heat XLSX (Mendeley) | HTTP 401 | The public dataset page confirms the 81.4 KB XLSX and CC BY 4.0 licence, but the API download endpoint used by the runner requires OAuth authorization. The XLSX is **not** in GitHub; only the previously committed preview transcription remains. |

The EU28 workbook is a multi-sector heat-pump/waste-heat dataset. Its refinery data are based on distillation reboiler/condenser heat aggregates, not complete hot/cold process-stream records. The dataset metadata and download failure are recorded; no substitute or fabricated workbook was added.

## Important EPA source files still missing

The EPA's current public landing page explicitly lists a non-CBI Component 3 spreadsheet and separate Component 4 summary spreadsheets for FCC, delayed coker, catalytic reformer, hydrogen plant, sulfur recovery, cooling water, fuel gas and wastewater. Their corresponding docket memo PDFs are archived, but the spreadsheet attachments themselves were not downloaded in this run.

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

## Completion decision

**Public, permitted binary archiving: substantially completed and verified (22 files).**  
**Overall primary refinery-data collection: not complete.**

The next genuine completion milestone is not another transcription: it is receipt of the Preem, Rijeka, Swedish and REF-X source files from their data owners/authors, plus an approved non-confidential Suez extract if obtainable. Once delivered, each file can be preserved with its original metadata, licence, hash and quality flags and then integrated into the normalized tables.
