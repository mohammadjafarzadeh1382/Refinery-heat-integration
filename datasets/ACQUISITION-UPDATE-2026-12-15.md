# Acquisition update — 15 December 2026

Repository: https://github.com/Japharzadeh/Refinery-heat-integration

## What was newly added in this update

### EPA Component 3
The official EPA 30 March 2012 memo was revisited. The nine facility-level examples already in the repository were checked against the paired rows in Tables IV-1A and IV-1B. Three new machine-readable transcriptions were added from published aggregate tables:

| File | Source table | Records | Meaning |
|---|---:|---:|---|
| `processed/component3-sector-aggregates-table-v1.csv` | V-1 | 16 | Equal-weight facility-average mean, median, minimum and maximum |
| `processed/component3-sector-throughput-weighted-aggregates-table-v2.csv` | V-2 | 16 | Throughput-weighted feed-analyte values and sectorwide throughput estimates |
| `processed/component3-sector-facility-count-ranges-table-v3.csv` | V-3 | 24 | Facility counts in published analyte ranges |

The extraction guide is `COMPONENT-3-PUBLIC-AGGREGATES.md`. A Python validator checks row counts, field widths, unique facility IDs, range arithmetic and Table V-3 group totals.

**Scope warning:** these are feed-chemistry / physical-property and sector-summary data. They are not hot/cold process-stream tables, Cp(T), stream enthalpy, exchanger duties or historian time series. EPA's memo states that data QA was not yet final and that some facilities submitted CBI; no CBI-specific rows have been included.

### Rijeka refinery fouling study
Added:
- `refinery-fouling-2025/processed/time-series-variable-dictionary.csv`: six reported variable codes, units, side/role, sample count and five-minute interval.
- `refinery-fouling-2025/RAW-DATA-REQUEST-SPECIFICATION.md`: requested raw and preprocessed files, required historian/sensor/event metadata, and validation rules.

Existing process-summary, crude-property and exchanger-geometry CSVs remain published summaries/metadata. They do not reconstruct the 61,170-row time series.

### Repository indexing and status
Updated the root README, the EPA Component 3 extraction notes, the Rijeka dataset README, the source binary index, the download status and the eight-item acquisition status.

## Items still not obtained

| Dataset / file | Remaining blocker |
|---|---|
| Full Preem LYR 2013 workbook, all unit worksheets and calculation backgrounds | CIT / Preem administrator permission and source workbook delivery |
| Rijeka 61,170 timestamped observations and original historian/preprocessed files | Corresponding-author response and reuse permission |
| Swedish refinery 212 stream-level records and unit/area crosswalk | Author/refinery data-owner delivery |
| Full stream thermophysical properties (pressure, composition, phase, Cp(T), enthalpy, flow basis) | Source-specific process data; public summaries do not provide these fields comprehensively |
| Daily 1,240-day refinery fouling historian series | Author and refinery-owner access; no row-level public download identified |
| Suez ADU Table S1 detailed stream records | Plant-owner permission; the paper reports confidentiality |
| Full original EPA Component 1–4 ACCDB/XLSX/ZIP files and facility source submissions | Files are publicly indexed by EPA / docket, but the binary transfer to the repository working environment failed; the docket source records and binary index remain the acquisition route |
| Original PDF/XLSX/CSV/ZIP primary-source binaries across all cases | Binary downloads could not be transferred into this session's GitHub working path |

## External-contact status
The request drafts under `requests/` are still drafts. No emails were sent and no third-party data was delivered or granted. No confidential or CBI data were reconstructed, inferred or included.

## Reproducibility / intake rules
When third-party data arrives:
1. Preserve every original binary unchanged and record provider, date, licence, byte size and SHA-256.
2. Keep raw, cleaned, imputed, reconciled, derived and simulated datasets separate.
3. Require original units, timestamps/timezone, historian tags, quality flags and a data dictionary.
4. Validate row counts, time cadence, sensor gaps, units and independent energy balances before normalization.
5. Add records to the canonical stream table only when their original source, unit basis and measured/derived status are clear.

## Bottom line
The repository now contains additional checked public EPA aggregate data and a more precise Rijeka intake specification. The full requested acquisition is **not complete**: the largest missing items are private/permission-gated refinery source datasets and source binaries that could not be transferred in this environment.

## Additional EPA docket indexing
The official EPA landing page was rechecked and direct docket identifiers were captured for the linked public component documents. The new `datasets/EPA-2011-Refinery-ICR/EPA-DOCKET-ITEM-CROSSWALK.csv` records 19 artifact rows: Component 1 memo 0074, Component 2 data-quality memo 0076, Component 3 memo 0078, eight Component 4 unit reports 0079–0086, the 56.75 MB Component 1 ACCDB, Component 2 ZIP/ACCDB/HEM/map binaries, Component 3 workbook, and raw submission docket items 0064–0069. Binary status remains explicitly `not_mirrored` where no original file was deposited.

## Transfer limitations tested
Direct binary retrieval was attempted for the EPA Component 3 memorandum PDF and the Swedish refinery 2020 article PDF, but both transfers failed in this runtime. The Zenodo mini-plant ZIP is publicly listed (3.6 MB, CC BY 4.0, MD5 `9d57e894374486e130ff9885cd741f7e`) but the file transfer also failed. These files remain source-linked, not archived binaries. The mini-plant is laboratory distillation data and not a refinery data substitute.

## Additional Swedish refinery source extraction
The full MDPI article page was rechecked. The article explicitly reports 16 process units in seven areas, 122 hot and 90 cold streams (212 total), with the majority of stream temperatures and heat loads collected in 2008. It also reports four existing steam-header pressure levels: HP 40, IP 22.4, MP 11.6 and LP 4.6 bar(a); turbine admission superheat temperatures are 390 °C at HP and 300 °C at IP. Machine-readable transcriptions of the article's process-unit abbreviation legend and steam-system conditions are now stored under `datasets/Swedish-refinery-2020/processed/`. This still does not provide the 212-row stream table.

## Public binaries successfully downloaded and checked
An acquisition run obtained ten original source files totaling 144,738,852 bytes: EPA Component 1 ACCDB; three EPA Component 2 ZIPs; Preem LYR 2013 report PDF; Preem HCU 2015 thesis PDF; Swedish refinery 2020 paper PDF; Suez 2023 paper PDF; 2020 refinery fouling paper PDF; and the ancillary TUM continuous-distillation dataset ZIP. The 88.7 MB workflow artifact contains a complete SHA-256 manifest. The files are not yet marked as committed in the main repository because a concurrent documentation commit caused the binary push to be rejected as a stale-ref update. A follow-up run will retry against the latest branch head with rebase.

## Final binary acquisition result — 15 December 2026 (supersedes earlier transfer notes)

GitHub Actions run [49439917028](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49439917028) completed successfully and pushed commit `26d4b1d` to `main`. The current tree and manifest were fetched again after the push.

- **22 original binary files committed**, total `163,089,034` bytes (recomputed from all 22 `downloaded` rows in the committed manifest).
- Manifest: `datasets/raw-public-binaries/ACQUISITION-MANIFEST.csv` (24 attempts; 22 downloaded; 2 failed).
- EPA: Component 1 ACCDB; Component 2 all-pollutant ZIP, HEM input ZIP and refinery maps ZIP; all 11 docket PDFs for Components 1–4.
- Papers: Preem LYR 2013 report, Preem HCU 2015 thesis, Swedish refinery 2020 paper, refinery fouling 2020 paper, Rijeka 2025 paper and Suez ADU 2023 paper.
- Ancillary: TUM continuous distillation lab dataset ZIP (not a refinery dataset).

The two failed original-PDF downloads are the REF-X 2020 Imperial PhD thesis (HTTP 530/rate-limited across the repository/CDN routes tried) and the 2022 Taylor & Francis article PDF (HTTP 403). The publisher HTML text for the 2022 paper was verified; Table 3 exposes a CSV control but no stable direct download URL was retrieved, while Table 4 is displayed as HTML. No table transcription was committed because the article is CC BY-NC-ND 4.0.

The full Preem stream workbook, Rijeka 61,170-row data, Swedish 212-row stream table, REF-X 1,240-day historian export, Suez confidential Table S1 and complete stream thermophysical-property data remain unavailable without author/refinery-owner approval. No author requests were sent in this run.
