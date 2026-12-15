# Follow-up acquisition plan — 15 December 2026

This register records what can and cannot be acquired without fabricating source data or bypassing access controls. It supersedes any implication that the eight requested items can all be downloaded anonymously.

## Acquisition status by requested item

| # | Target | What the public source actually provides | Remaining action / blocker | Safe completion condition |
|---:|---|---|---|---|
| 1 | Preem LYR full `Pinch Analysis at LYR-Data` workbook | The 2013 report confirms that the workbook contains a separate worksheet for each refinery unit and calculation/background material for each stream. It explicitly states that CIT Industriell Energi administers the file. | Request a research-use copy or permissioned export from CIT/Preem. The published PDF is not the workbook. | Original XLS/XLSX or authorized complete CSV export, with worksheet names, formulas, source notes and reuse terms. |
| 2 | Rijeka 61,170-row historian series | The 2025 paper describes six variables sampled every five minutes and publishes descriptive statistics, but its data-availability statement says the data are available on request from the corresponding authors. | Send a formal request to the corresponding authors and seek refinery/INA-MOL authorization if required. | Original time-indexed six-channel export, timestamp/timezone, units, quality flags, preprocessing log and permission to use. |
| 3 | Swedish 212 stream records | The 2020 paper confirms 122 hot + 90 cold streams and site-level totals. It does not publish a machine-readable 212-row table or supplementary workbook in the article. | Request the stream list and unit mapping from the authors/CIT and refinery data owner. | Complete 212-row stream table with temperatures, duties, stream IDs, units, unit mapping, source date and permitted reuse. |
| 4 | REF-X 1,240-day raw historian | The 2022 paper/thesis describes plant measurements as daily averages over 1,240 days and gives model/validation discussion. The raw row-level series is not supplied in the public article. | Request original daily historian export from authors/data owner. The thesis PDF is now discoverable at CORE, but downloading the thesis does not itself supply the historian table. | Original 1,240 timestamps × all reported measured channels, channel dictionary, units, missingness and provenance. Do not label modelled/soft-sensed pressure as measured. |
| 5 | Suez ADU Table S1 | The 2023 Suez-region article is public, but its data-availability statement says the data used are confidential. A separate public Table S1 has not been verified; the earlier assumption that an S1 supplement is available should not be treated as established. | Ask the authors/data owner whether any non-confidential stream-level subset or authorized supplement can be shared. The article's confidentiality statement is a real access constraint. | Original supplementary file or author-approved extract, with reuse conditions. Do not reproduce an unpublished confidential plant table. |
| 6 | EPA Component 3 and Component 4 Excel files | EPA's official page confirms a public non-CBI Component 3 spreadsheet and separate Component 4 summary spreadsheets for FCC, delayed coker, catalytic reformer, hydrogen plant, sulfur recovery, cooling water, fuel gas and wastewater. The existing archive has the docket memorandum PDFs, not all spreadsheet attachments. | Retrieve the attachment files from the EPA docket. If the regulations.gov attachment endpoint is blocked, request the files from the EPA contact listed on the official page. | Original XLS/XLSX files, preserved unmodified, with docket ID, attachment ID, size and SHA-256. Exclude CBI versions. |
| 7 | EPA Component 2 large ACCDBs | EPA publicly lists the 569.78 MB all-pollutant ACCDB and 220.07 MB HAP-only ACCDB. They exceed the repository's 99 MB Git object threshold. | Download from EPA and store as release assets or external object storage; do not commit them as ordinary Git blobs. A release upload workflow must be tested before marking complete. | Verified original bytes and SHA-256, with a durable download URL and manifest entry. Existing ZIP is not a byte-equivalent replacement for the ACCDB. |
| 8 | Full stream thermophysical properties | No single open source identified provides complete measured pressure, composition, phase, Cp(T), enthalpy, density, viscosity and conductivity for every target refinery stream. Published sources provide partial, stream-specific subsets. | Obtain stream assays/property packages from each refinery/data owner. For missing values, derive using a named thermodynamic model only when composition and state are available, and store as derived with uncertainty. | Per-stream property provenance, method/model, reference state, units, phase, T/P range, uncertainty and measured/derived flag. |

## Verified public sources

- EPA official refinery ICR page: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector
  - Confirms Components 1–4, public non-CBI files, separate Component 4 spreadsheets, and that CBI data are not public.
  - EPA contact: Brenda Shine, shine.brenda@epa.gov, +1 919-541-3608.
- Preem LYR 2013 report: https://publications.lib.chalmers.se/records/fulltext/193621/193621.pdf
  - The report says the full data workbook is administered by CIT Industriell Energi.
- Swedish 212-stream paper: https://www.mdpi.com/1996-1073/13/4/958
  - Confirms 90 cold + 122 hot streams; article does not provide the full row-level table.
- Rijeka 61,170-row paper: https://www.mdpi.com/1424-8220/25/16/4936
  - Data availability: available on request from corresponding authors.
- REF-X dynamic preheat train paper: https://www.tandfonline.com/doi/full/10.1080/01457632.2021.1963537
  - Reports plant measurements as daily averages over 1,240 days.
- REF-X thesis PDF (CORE): https://files.core.ac.uk/download/511316852.pdf
- Suez ADU 2023 UCL record: https://discovery.ucl.ac.uk/id/eprint/10180304/
  - Main article PDF currently archived; separately downloadable S1 not yet verified.

## Contact and authorization status

- No external email has been sent.
- Draft requests for Preem/CIT, Rijeka, Swedish refinery, REF-X, Suez and EPA were committed at `requests/permissioned-data-requests.md`; these are drafts only and have not been transmitted.
- An automated public-EPA recovery workflow and signature-checking script were committed at `.github/workflows/recover-public-epa.yml` and `scripts/recover_public_epa.py`. GitHub Actions runs were queued at the time of this update; no recovered file is counted until the workflow report and hashes confirm it.
- No author, CIT, refinery, INA/MOL, Suez plant owner or EPA has granted new access in this workflow.
- Existing drafts under `requests/` are drafts only.
- EPA's public non-CBI files may be archived under their stated public terms; CBI material must not be requested for public release or added to this repository.
- No data rows may be inferred from plots or descriptive statistics and then represented as original plant measurements.

## Storage design for oversized EPA binaries

Ordinary Git blobs are not suitable for the 569.78 MB and 220.07 MB ACCDB files. The preferred GitHub-native option is a versioned GitHub Release asset uploaded by a GitHub Actions runner after verifying the source hash. The repository should retain only the manifest, source URL, release asset URL, byte count, SHA-256, EPA docket provenance and retrieval script. This workflow has not yet been implemented or run successfully, so these two files remain outstanding.

## Completion definition

The eight items are complete only when:
1. Each requested source file is actually acquired or a documented source-owner refusal/unavailability decision is recorded.
2. Every acquired file is preserved in original form, hashed, attributed and stored at a durable location.
3. All derived/transcribed data are clearly distinguished from original observations.
4. The property matrix is updated with measured, reported, derived and missing flags.
5. The final validation scripts pass against the actual received files.

**Current overall status: NOT COMPLETE.** Public source discovery and partial archiving are substantial, but author/owner-gated raw data and some EPA spreadsheet/large-binary downloads remain unresolved.
