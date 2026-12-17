# Dataset register and repository coverage audit

**Audit date:** 2026-12-17  
**Repository:** Japharzadeh/Refinery-heat-integration  
**Branch:** main  
**Canonical register:** research-management/MASTER-DATASET-REGISTER.csv

## 1. Coverage result

- Valid dataset/source-family records in the master register: **46**.
- Blank register rows: **0**.
- Duplicate dataset IDs: **0**.
- Registered folder paths checked against the Git tree: **54 paths; 0 missing**.
- Top-level directories under datasets/: **47**.
- Top-level directories represented by one or more master-register folder paths: **42**.
- Remaining five top-level directories are repository-support/administrative structures, not omitted dataset folders:
  - independent-historian-validation
  - normalized
  - open-industrial-historian
  - raw-public-binaries
  - recovered-public

The 46 records are dataset, benchmark, industrial-case or source-family entries. They are **not** 46 independent refineries, 46 raw datasets, or 46 independent campaigns. Related publications, source versions, benchmark collections and aliases are grouped or cross-referenced to prevent double counting.

## 2. Review-status breakdown

| Register status class | Count |
|---|---:|
| CLOSED for the explicitly stated evidence/QA scope | 41 |
| ACCEPTED for the explicitly stated scope | 1 |
| SOURCE_REVIEW_COMPLETE (additional technical/physical checks remain) | 1 |
| METADATA_REVIEWED; binary not acquired; row-level QA blocked | 1 |
| REGISTERED_AS_EVIDENCE_FAMILY; raw not acquired | 1 |
| STAGING_ONLY; not model-ready | 1 |
| **Total** | **46** |

**43/46 records (93.5%)** have a closed/accepted/source-review-complete evidence status. The remaining three are:
- TUM continuous-distillation mini-plant: metadata reviewed, but the original Zenodo binary is not in the repository and row-level QA is blocked.
- Algiers refinery fouling family: registered as an evidence family; raw data have not been acquired and validation is not complete.
- Repository-wide source-cell staging: staging only; not model-ready and requires source-specific adapters.

A CLOSED status means only that the documented scope (for example, published-table transcription, provenance, source arithmetic or evidence-ledger QA) is closed. It does **not** mean raw historian acquisition, independent industrial validation, model reproduction or publication readiness is complete.

## 3. Raw time-series availability

| Register field value | Count | Interpretation |
|---|---:|---|
| NO | 39 | No raw time series is present in the repository for that record |
| YES | 1 | Full experimental time-series record present; this is the Mokrá cement-plant fouling test-rig dataset, not a refinery |
| YES — three selected test days only | 1 | DLR CoBra demonstrator; selected 1-Hz test days, not a full long-term refinery historian |
| NO_LOCAL_ARCHIVE; REMOTE_ZENODO_AVAILABLE | 1 | TUM mini-plant data available remotely but binary not locally archived |
| NO_STEADY_STATE_TEST_MATRIX_NOT_TIME_SERIES | 1 | Heat-pump steady-state test matrix |
| NO_STEADY_STATE_TEST_POINTS_NOT_TIME_SERIES | 1 | Supercritical-CO2 steady-state test points |
| MIXED; no universal time-series cohort | 1 | Multi-source staging record |
| NO_SYNTHETIC_NOT_MEASURED | 1 | OIL-019 is synthetic, not measured plant data |
| **Total** | **46** | |

### Critical conclusion

**No complete, raw, row-level refinery Historian time series is currently archived in the repository.**

The most valuable refinery time-series sources remain request-only, confidential or unavailable as public binaries:
- INA/MOL Rijeka 2025: article reports 61,170 five-minute observations; raw file not publicly downloaded.
- Brazilian Soares et al. 2025: article reports 57,225 records across 25 exchangers; raw CSV confidential/not acquired.
- Polish CDU 2018: selected exchanger fouling trends and figures, but no raw Historian export.
- REF-X / Imperial: 1,240-day and 1,174-day daily-average plant histories described in papers; row-level raw files not acquired.
- Preem and US deposit-aging case: published summaries, derived profiles and cleaning dates; no raw Historian.
- Petrobras FoulingTR: 18-year programme and 20+ units described, but no unit-level time series published.
- TOTAL Normandy/Grandpuits: SmartPM monitoring described, but plant rows and tags withheld.
- Swedish refinery: 212 stream count and aggregate energy tables, not a 212-row machine-readable file.
- Preem LYR full-site inventory: underlying workbook remains administered by CIT and has not been obtained.

The only complete local raw time-series dataset flagged YES in the register is from a cement-plant waste-heat exchanger test rig, not a petroleum refinery. The DLR three-day test data and TUM remote mini-plant source are useful supplementary/experimental sources but do not close the independent refinery-Historian validation gap.

## 4. Folder alias and source-version crosswalk

The following folders must not be counted as independent datasets:
- EU28-Industrial-Waste-Heat → canonical EU28-industrial-waste-heat-2020.
- Refinery-Fouling-Time-Series and refinery-fouling-2025 → INA/MOL Rijeka 2025 source family.
- Swedish-Refinery-212-Streams → Swedish-refinery-2020 source family.
- refinery-preheat-train-2020 and refinery-preheat-train-dynamic-model-2022 → REF-X/Imperial hot-end network family; related 2019 E04 study shares the E04/E02AB/E05AB context, exact row overlap unverified.
- Zawiya-refinery-CDU-2022-Rahouma and Zawiya-refinery-CDU-2026 → two published versions of the same Zawiya CDU stream-data family; preserve the 2022 C1/C2 source discrepancies.
- 2019 HECF proceedings and 2022 journal version for TOTAL Normandy/Grandpuits → same two-site publication family, not separate independent cases.
- 2017 HECF proceedings and 2019/2020 journal version for Preem/US deposit aging → same two-case publication family.
- 2019 and 2022 REF-X E04/5-HX studies and the 2020 closed-loop scheduling paper → same hot-end refinery network family; do not double count as separate plants.
- 2022/2023 Japanese four-refinery fouling papers and 2023 IEEE paper → related publication family; exact site/row overlap remains unverified.
- 2023 Apio Brazilian constrained-EKF case and 2025 Soares Brazilian 25-exchanger study remain separately registered; common country/sector does not prove common plant or raw-data overlap.

## 5. Registry entries added during the coverage reconciliation

The master register was expanded from 32 to 46 valid records by adding:
1. OpenHENS benchmark archive.
2. PINCHCO 20-case benchmark collection.
3. PINCHCO Case 23 Bandar Imam.
4. PINCHCO literature-problem collection.
5. PINCHCO small-network benchmark collection.
6. Preem LYR full-site 2013 inventory lead.
7. Preem LYR HCU 2015 thesis transcription.
8. Shiraz refinery distillation 2016.
9. Suez ADU 2023 aggregate industrial case.
10. Swedish refinery 2020 / 212-stream family.
11. Zawia catalytic reforming 2026.
12. Zawiya CDU 2022/2026 published stream-table versions.
13. OIL-019 synthetic refinery sample.
14. PINCHCO industrial case notes 11 and 12.

The REF-X record was also cross-linked to the 2020 *Processes* article (DOI 10.3390/pr8121623) and its existing 2020/2022 folders. These records are source-family registrations, not claims that missing raw data have been obtained.

## 6. Next project-critical actions

1. Obtain at least one permitted, timestamped refinery Historian export with tag dictionary, units, quality flags and cleaning-event log.
2. Prioritize author requests for Rijeka, Brazil 2025, Preem LYR workbook and REF-X daily averages.
3. Resolve the 3 incomplete registry states (TUM binary, Algiers raw data, source-cell staging).
4. Continue row-level provenance and independent energy-balance reconciliation; do not treat published/derived fouling resistance as a direct sensor channel.
5. Maintain strict separation of measured, published-summary, figure-derived, calculated, model-generated and synthetic values.

**Overall status:** repository inventory and evidence registry are now reconciled at 46 records. Published-source QA is largely complete; the main scientific bottleneck is still access to independent raw refinery Historian data.


## 7. Automated repository checks

- Master-register integrity CI: run 50086364038 — SUCCESS. It confirms 46 unique records, 54 registered folder paths, and zero missing paths.
- Repository inventory CI: run 50086355871 — SUCCESS. It confirms 1,062 files, 210 directories, 511,536,369 tracked bytes, three exact duplicate groups, and exact representation of all 47 first-level dataset directories in the directory-coverage CSV.
- Master-register repeat CI: run 50086355788 — SUCCESS.
- The five directories not represented by master dataset records are intentional support structures, and are explicitly classified in the report above.
