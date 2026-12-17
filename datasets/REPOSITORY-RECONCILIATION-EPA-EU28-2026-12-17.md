# Repository reconciliation audit — EPA ICR and EU28 waste-heat data

**Audit date:** 2026-12-17  
**Branch:** `main`  
**Purpose:** reconcile the latest research notes against the committed repository and remove contradictory acquisition-status statements.  
**Scope:** metadata and documentation review only. No raw measurements were newly acquired, no source values were altered, and no new dataset was created.

## 1. EPA 2011 Petroleum Refinery Information Collection Request

### Existing repository evidence verified
- Dataset folder: `datasets/EPA-2011-Refinery-ICR/`.
- Fifteen original public binaries are already archived and tracked by the acquisition manifest: one Component 1 non-CBI ACCDB, three Component 2 ZIP packages, and eleven linked docket memorandum PDFs.
- Component 1 read-only schema inventory: 209 user tables and 1,010 field definitions; no row-level facility data were exported.
- Component 3 contains partial transcriptions derived from public docket PDF tables:
  - nine selected public non-CBI facility-average examples;
  - Table V-1 sector aggregates;
  - Table V-2 throughput-weighted aggregates;
  - Table V-3 facility-count ranges.
- The Component 3 companion Excel workbook is not mirrored. The separate Component 4 companion summary spreadsheets are not mirrored.
- The two large Component 2 ACCDB files and a fully screened set of facility submissions 0064–0069 are not archived.

### Scientific disposition
EPA ICR is suitable for public refinery/facility/process-unit context, selected operating/utility context and feed-chemistry summaries. It is **not** a complete hot/cold stream table, exchanger network, raw Historian series, fouling history or independent measured heat-balance validation dataset.

Component 3 covers distillation-feed chemistry. Its BDL/DLL/ADL qualifiers and missing-value notation must remain unchanged; BDL and DLL must not be converted to zero. HHV, density and API gravity are not substitutes for Cp, enthalpy or exchanger duty. The 130 facility submissions described in the memorandum must not be interpreted as 130 fully public, unqualified records; 30 submissions were identified as CBI in the source description.

### Repository action
The existing EPA README, extraction notes, partial transcriptions, schema inventory and binary manifest were checked. No duplicate data were added. `datasets/DOWNLOAD-STATUS.md` was corrected to distinguish the already-archived PDF-derived Component 3 transcriptions from the still-missing original Component 3 workbook and Component 4 spreadsheets.

## 2. EU28 Industrial Process and Waste Heat (Mendeley Data, 2020)

### Existing repository evidence verified
- Canonical dataset folder: `datasets/EU28-industrial-waste-heat-2020/`.
- Source: Marina, Spoelstra, Zondag and Wemmers, *Industrial process and waste heat data for EU28*, Mendeley Data v1 (2020), DOI [10.17632/gyxjmvzbx8.1](https://doi.org/10.17632/gyxjmvzbx8.1).
- Original workbook: `datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx`.
- Original file size: 83,341 bytes.
- Recorded SHA-256: `c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e`.
- Processed evidence includes worksheet cell-grid exports, 213 source data rows, 62 process/product groups, sector-summary reconciliation, workbook inventory and validation outputs.
- Refinery subset: 34 rows across nine process groups.

### Scientific disposition
This is an EU28 sector-level industrial process/waste-heat compilation, not a plant-specific refinery stream table. The refinery entries represent aggregated distillation reboiler/condenser applications. The workbook does not provide complete stream-level flow/Cp/enthalpy, exchanger tags/area/U/pressure drop, HEN connectivity, operating timestamps, fouling resistance or cleaning histories. It is appropriate for macro-level heat-recovery and heat-pump context, not direct Pinch/HEN reconstruction or Historian model validation.

### Repository action
The canonical folder README, original workbook path, recorded checksum and register row were checked. No duplicate workbook or duplicate dataset entry was created. The stale statement in `datasets/DOWNLOAD-STATUS.md` claiming that the original XLSX had not been transferred was replaced with the verified archive location, checksum and scope.

## 3. Integrity and provenance rules retained
- Existing raw source files remain unchanged.
- Published PDF transcriptions remain labelled as transcriptions, not as the original workbook or raw measurements.
- Aggregated sector data, plant case-study data, raw Historian data and derived values remain separate.
- No missing facility values, time-series records, stream properties or exchanger parameters were inferred.
- Existing dataset-register rows were found for both EPA ICR and EU28; no duplicate register rows were added.

## 4. Files changed by this reconciliation
- Updated: `datasets/DOWNLOAD-STATUS.md`.
- Added: `datasets/REPOSITORY-RECONCILIATION-EPA-EU28-2026-12-17.md`.
- The master dataset register and scientific source data were not changed because their existing entries already reflected the verified status.

## 5. Remaining blockers
| Source | Still missing / unresolved |
|---|---|
| EPA Component 3 | Original companion Excel workbook |
| EPA Component 4 | Separate companion summary spreadsheets |
| EPA Component 2 | Two oversized ACCDB binaries; no repository mirror |
| EPA facility submissions | Public/non-CBI screening of docket items 0064–0069 as a set |
| EU28 Mendeley | No stream-level refinery HEN or Historian data exist in this source |

**Conclusion:** this action is a documentation reconciliation, not a new data acquisition or a closure of the raw refinery-Historian validation gap.
