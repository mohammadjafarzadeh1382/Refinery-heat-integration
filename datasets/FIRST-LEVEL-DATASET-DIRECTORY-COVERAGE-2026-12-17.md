# Full dataset-folder and QA-document audit — 2026-12-17

**Repository:** Japharzadeh/Refinery-heat-integration  
**Branch:** main  
**Tree baseline before this audit's documentation additions:** 090384054dff6f9571a2f598fa11e2ff014da777  
**Audit scope:** all first-level directories under datasets/, every QA-named document in the tree, README presence, validators, review artifacts, data provenance and folder role.  
**Audit type:** repository-wide structural/documentary review; not a claim that every source value was independently recalculated or every binary re-hashed.

## 1. Current inventory and coverage

- First-level directories: **47**
- Tracked files under datasets/: **1,106** total; **1,090** are inside the 47 first-level directories and **16** are files directly at the datasets/ root (the CSV matrix sums folder contents only).
- Root README present: **47/47**
- QA-named artifacts: **62** across **46** first-level folders.
- Folders with at least one validation script: **23**
- Folders with an explicit source/scientific review artifact: **15**
- The remaining first-level folder without a separate QA artifact is industrial-case-studies, a container whose two child case folders have their own README and are qualitative/non-tabular examples.

The full machine-readable inventory is in FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv. The master dataset register represents 42 of the 47 first-level directories; the five unrepresented paths are administrative/derived support containers: independent-historian-validation, normalized, open-industrial-historian, raw-public-binaries and recovered-public. They are intentionally tracked in the folder-coverage matrix rather than counted as separate source datasets. It records file count/bytes, README, QA, validator and review paths separately. Folder count is not dataset count: aliases, containers, staging layers, multi-source collections and related publication versions must not be double-counted.

## 2. First-level folder matrix

| Folder | Files | Root README | QA artifacts | Validators | Role |
|---|---:|---|---:|---:|---|
| 10SP1 | 9 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Aramco-Yanbu-VDU-B1001-2022 | 9 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Azzawiya-refinery-CDU-exergy-2026 | 17 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Canadian-FCC-refinery-2012 | 22 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Crude-preheat-train-6H1C-literature-case | 24 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| EPA-2011-Refinery-ICR | 36 | Yes | 1 | 4 | SOURCE_OR_BENCHMARK_FOLDER |
| EU28-Industrial-Waste-Heat | 2 | Yes | 1 | 0 | NAVIGATION_ALIAS |
| EU28-industrial-waste-heat-2020 | 14 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| INA-MOL-Rijeka-2025 | 6 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| IndustryHeat-EU-2026 | 82 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Japan-four-refineries-2022 | 4 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Kaduna-refinery-VDU-pinch-2021 | 11 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Kuwait-refinery-CDU-preheat-train-2021 | 21 | Yes | 1 | 2 | SOURCE_OR_BENCHMARK_FOLDER |
| Nynas-refinery-2011 | 8 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Oilfield-treatment-stabilization-2026 | 14 | Yes | 2 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| OpenHENS-benchmarks | 29 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| PINCHCO-Benchmarks | 74 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| PINCHCO-Case-23-Bandar-Imam | 8 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| PINCHCO-Case-24-Crude-Fractionation | 8 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| PINCHCO-literature-problems-2018 | 38 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| PINCHCO-small-network-benchmarks-2018 | 43 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| Polish-CDU-26-exchanger-fouling-2018 | 4 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Preem-LYR-2013 | 8 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Preem-LYR-HCU-2015-transcription | 5 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Refinery-Fouling-Time-Series | 2 | Yes | 1 | 0 | NAVIGATION_ALIAS |
| Shiraz-refinery-distillation-2016 | 8 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| Suez-refinery-ADU-2023 | 7 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| Swedish-Refinery-212-Streams | 2 | Yes | 1 | 0 | NAVIGATION_ALIAS |
| Swedish-refinery-2020 | 9 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| Zawia-refinery-2026 | 6 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| Zawiya-refinery-CDU-2022-Rahouma | 5 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| Zawiya-refinery-CDU-2026 | 4 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| continuous-distillation-miniplant-2025 | 36 | Yes | 1 | 1 | SOURCE_OR_BENCHMARK_FOLDER |
| independent-historian-validation | 16 | Yes | 1 | 1 | SUPPORT_CONTAINER |
| industrial-case-studies | 3 | Yes | 0 | 0 | SUPPORT_CONTAINER |
| industrial-refinery-fouling | 47 | Yes | 7 | 7 | MULTI_CASE_EVIDENCE_PARENT |
| min-matches-benchmarks | 141 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| normalized | 17 | Yes | 1 | 1 | DERIVED_HARMONIZATION_LAYER |
| open-data-2022-plus | 184 | Yes | 10 | 0 | MULTI_SOURCE_COLLECTION |
| open-industrial-historian | 3 | Yes | 1 | 0 | SUPPORT_CONTAINER |
| processed | 34 | Yes | 1 | 0 | SUPPORT_CONTAINER |
| raw-public-binaries | 25 | Yes | 1 | 0 | SUPPORT_CONTAINER |
| recovered-public | 5 | Yes | 1 | 0 | SUPPORT_CONTAINER |
| refinery-fouling-2025 | 9 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| refinery-preheat-train-2020 | 5 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| refinery-preheat-train-dynamic-model-2022 | 6 | Yes | 1 | 0 | SOURCE_OR_BENCHMARK_FOLDER |
| synthetic-refinery-data | 20 | Yes | 1 | 0 | SUPPORT_CONTAINER |

## 3. QA documents reviewed

All QA-named documents found in the repository tree were opened and reviewed for scope, disposition, limitations, source classification and claims of validation. The reports cover:
- Published HEN/pinch benchmarks: 10SP1, PINCHCO Cases 23/24, PINCHCO benchmark collections, OpenHENS, literature-problem and small-network collections, minimum-matches archive.
- Industrial published cases: Aramco/Yanbu, Azzawiya exergy, Canadian FCC, crude preheat 6H1C, Kaduna, Kuwait, Nynas, Shiraz, Suez, Swedish, Zawia and Zawiya versions.
- Fouling evidence families: Rijeka, Brazil/Apio, EORC/Esfahan, Petrobras, Preem/US, REF-X, TOTAL Normandy/Grandpuits and Polish CDU.
- Experimental/non-refinery datasets: TUM continuous-distillation mini-plant, CoBra, heat-pump and supercritical-CO2 experimental datasets, IndustryHeat-EU and IndustryForge.
- Multi-source and support packages: EPA ICR, normalized stream layer, raw public binaries, recovered-public staging, open industrial Historian source register, independent-Historian intake protocol, synthetic OIL-019 sample.

## 4. Newly added standardized QA documentation

The following missing or non-standardized QA dossiers were added during this audit:
- normalized/QA-REPORT.md
- Zawia-refinery-2026/QA-REPORT.md
- Zawiya-refinery-CDU-2022-Rahouma/QA-REPORT.md
- Zawiya-refinery-CDU-2026/QA-REPORT.md
- Kaduna-refinery-VDU-pinch-2021/QA-REPORT.md
- refinery-fouling-2025/QA-REPORT.md
- refinery-preheat-train-2020/QA-REPORT.md
- refinery-preheat-train-dynamic-model-2022/QA-REPORT.md
- raw-public-binaries/QA-REPORT.md
- open-industrial-historian/QA-REPORT.md
- recovered-public/QA-REPORT.md
- processed/quality-and-normalization/QA-REPORT.md
- EU28-Industrial-Waste-Heat/QA-REPORT.md (alias disposition)
- Swedish-Refinery-212-Streams/QA-REPORT.md (availability-index disposition)
- Refinery-Fouling-Time-Series/QA-REPORT.md (availability-index disposition)

README navigation was also added for the industrial-case-studies, processed, recovered-public, synthetic-refinery-data and independent-historian-validation containers.

## 5. High-priority scientific findings retained

1. **Normalized stream layer:** 223 records; reported staging screen has 207 pass, 10 review, 2 fail and 4 not testable. It is not a physically homogeneous or raw Historian dataset. PINCHCO Case 23 C10 remains a major source discrepancy (~13.0444%).
2. **Zawiya CDU lineage:** 2022, 2024 and 2026 publications concern one refinery case family, not three independent refineries. The 2022 C-1/C-2 duty conflicts remain preserved; 2024/2026 values match at published precision.
3. **Zawia catalytic reformer:** seven published streams pass arithmetic screening (maximum 0.00753%); the prose/Table 2 exchanger-count mismatch remains unresolved.
4. **Rijeka:** 61,170 rows and five-minute interval are source-reported; raw timestamps and values are not in the repository.
5. **REF-X:** 1,240 daily points and 22 channels are source-reported; raw time-series panel is not archived. The 2020 and 2022 publications are one related hot-end network family.
6. **Preem/Swedish:** 31 rows in the 2014 Part II/HCU crosswalk are a subset/lineage family; they do not replace the complete 212-stream Swedish table.
7. **Petrobras:** the 70-row source-evidence ledger is source-level evidence; raw historian and exact 25-vs-35 exchanger boundary remain unresolved.
8. **Synthetic OIL-019:** generated data only; never use as measured refinery validation.
9. **CoBra/TUM/heat-pump/CO2 experimental data:** retain their separate physical-system labels; they are not refinery historian datasets.
10. **Raw public binary archive:** manifest contains 25 attempts, 22 successful downloads and 3 failures; successful manifest byte sum is 163,089,034. This audit reconciled manifest metadata, not a fresh binary re-hash.

## 6. Standardization and acceptance rules

- QA artifact presence is not a scientific PASS. Each report's scope/disposition governs.
- Every source row must retain source file, table/page, original units, transformation, uncertainty and reuse status.
- A derived duty/CP cannot validate the quantity from which it was calculated.
- A source-reported observation count is not a local row count.
- A published steady-state table is not a time series.
- Raw, published transcription, digitized, derived, simulated, laboratory and synthetic evidence must remain separate.
- A folder with no QA report is not automatically a failed dataset; aliases and containers receive explicit non-dataset dispositions.
- No missing source values, tags, timestamps, events or properties may be inferred to make a dataset appear complete.

## 7. Remaining blockers

- No authorized raw refinery Historian cohort is available for independent cross-refinery validation.
- Author/owner data requests remain drafts unless a verifiable send receipt exists.
- Rights/redistribution terms remain unresolved for selected sources, including Preem, REF-X and source tables with restrictive licences.
- PINCHCO Case 23 C10, Zawiya 2022 C-1/C-2 and other documented source conflicts require authoritative correction or remain flagged.
- GitHub Actions execution on the latest audit commits must be verified from actual runner steps/logs; prior CI success is commit-specific.

## 8. Audit disposition

**STRUCTURAL DIRECTORY COVERAGE: COMPLETE for all 47 first-level folders.**  
**QA DOCUMENT REVIEW: COMPLETE for all 47 pre-existing QA-named artifacts; 15 standardized QA/alias reports were then added, bringing the current total to 62.**  
**STANDARDIZED QA GAP CLOSURE: COMPLETED for scientific folders and explicit alias/support dispositions.**

**MATRIX VALIDATOR SCHEMA: CORRECTED.** The CSV was rebuilt to match scripts/validate_dataset_directory_coverage.py. The independent re-check confirmed 47 unique directories, all README flags, all referenced review/QA paths, alias classification and non-negative counts. This was an independent assertion replay, not an Actions run.  
**SCIENTIFIC DATA VALIDATION AND RAW-DATA ACQUISITION: NOT COMPLETE.**

The audit does not claim independent industrial validation, raw historian acquisition, author confirmation or a fresh binary-level hash run.


## CI check for final audit tree — 2026-12-17

The push-triggered master-register workflow run `50134520351` concluded `failure`. Its only job returned `steps=[]` / `steps=null`; the validator did not execute. This is an unverified runner/workflow execution failure, not a demonstrated CSV assertion failure and not a PASS. The final audit claims are based on the recursive Git tree, file read-backs, CSV structure and the source-specific QA evidence described above. No fresh Actions validation is claimed.
