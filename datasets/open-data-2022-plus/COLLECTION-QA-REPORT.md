# Open thermal and process datasets (2022+) — collection acquisition QA

**Review date:** 17 December 2026  
**Scope:** collection-level acquisition, manifest integrity, file inventory and licensing metadata only. Individual scientific suitability and data-content audits remain separate.

## 1. Collection inventory

The collection contains six Zenodo records, 26 archived files and 47,515,365 bytes in total. The manifest has 26 unique local paths, and the raw directory tree contains exactly the same 26 files across the six expected record-ID directories.

| Zenodo record | Publication / data year | Files | Bytes | Manifest license | Broad use |
|---|---:|---:|---:|---|---|
| 18755474 | 2026 / collected 2024–2025 | 8 | 2,357,710 | CC BY 4.0 | Particle-contaminated waste-heat exchanger fouling experiments |
| 14258572 | 2024 | 1 | 46,133 | CC BY-NC 4.0 | Variable-capacity heat-pump experiments |
| 6405324 | 2022 | 1 | 348,855 | CC BY 4.0 | Supercritical CO2 tri-partite gas-cooler experiments |
| 14059681 | 2024 | 7 | 1,043,319 | CC BY 4.0 | Global oil-refinery plant-level decarbonization pathways and process-unit emissions |
| 15862451 | 2025 | 3 | 40,817,557 | CC BY 4.0 | DLR CoBra high-temperature heat-pump demonstrator; selected test archives |
| 23158813 | 2026 deposit / 2023 base year | 6 | 2,901,791 | CC BY 4.0 | IndustryForge European plant-level energy demand, production and CO2 dataset |

The 2026 publication/deposit year must not be confused with the base year of the IndustryForge data (2023). The CoBra record contains only the three selected representative ZIP files, not a full mirror of its larger Zenodo record.

## 2. File integrity verification

The acquisition workflow was strengthened because the previous downloader computed SHA-256 and stored Zenodo's checksum but did not compare the two. The previous status label therefore overstated the check performed.

The revised downloader now:
- verifies the checksum algorithm and digest supplied by Zenodo (MD5 for the current records);
- redownloads a same-size local file if its source checksum does not match;
- computes SHA-256 for repository integrity tracking;
- marks a file source-checksum-verified only after the Zenodo checksum matches.

A separate validator checks:
- manifest path uniqueness;
- existence of all archived files;
- byte-size agreement;
- SHA-256 agreement;
- Zenodo source-checksum agreement;
- truthful verification status labels.

**Verified result:** GitHub Actions run 50011691100 — SUCCESS. The manifest validator reports:
- 36/36 files present;
- 8 unique Zenodo records;
- 81,688,728 bytes;
- 0 acquisition issues;
- 0 SHA-256 or Zenodo source-checksum failures.

The previous acquisition run 50011612120 also completed successfully, but the definitive run with the revised acquisition workflow and separate manifest validator is 50011691100.

## 3. License separation

- Five records are marked CC BY 4.0 in the manifest.
- Record 14258572 is CC BY-NC 4.0 and must remain restricted to non-commercial use under its license.
- Do not apply a single collection-wide license to all files.
- Keep source DOI, record ID, file checksum, license and data-domain label attached to each file.

## 4. Scientific-domain separation

These sources are heterogeneous and must not be merged into one artificial refinery dataset:

- 18755474: direct experimental fouling / pressure-drop / temperature evidence from a particle-contaminated waste-heat test device; not refinery historian data.
- 14258572: heat-pump experiments; useful for thermodynamic and measurement-pipeline testing, not refinery HEN validation.
- 6405324: supercritical CO2 gas-cooler experiments; heat-exchanger thermal/hydraulic benchmark, not refinery service.
- 14059681 (v3) and 18142145 (v11): refinery plant/process-unit emissions and decarbonization context under shared concept DOI 10.5281/zenodo.11200961; associated model archive 18142127. Landing pages separately display 10.5281/zenodo.11200978 as a related-work identifier, not the concept DOI. Not process-stream or exchanger-level data.
- 15862451: high-frequency heat-pump demonstrator measurements; useful for dynamic thermal methods, not refinery validation.
- 23158813: European industrial plant-level energy and emissions context; not stream-level HEN data. Its deposited README and data dictionary refer to different version directories and plant-row counts, requiring a version-specific audit before using refinery subsets.

## 5. Reproducibility

- Acquisition: `scripts/acquire_open_thermal_datasets.py`
- Manifest validation: `scripts/validate_open_data_manifest.py`
- Workflow: `.github/workflows/acquire-open-thermal-data.yml`
- Manifest: `ACQUISITION-MANIFEST.csv`
- Issues: `ACQUISITION-ISSUES.csv`
- Machine validation: `VALIDATION-REPORT.json`

## 6. Next per-dataset review

The collection-level acquisition gate is closed. Source reviews and structural/time QA are complete for 18755474, 14258572, 6405324, refinery decarbonization v3/v11 and DLR CoBra 15862451. CoBra's 20250218 document mismatch, BFB003 circuit mapping and energy-balance validation remain open. Continue with 23158813 (IndustryForge). Do not treat collection-level checksum validation as scientific validation.
