# Session log — Rijeka fouling-study lineage review

**Date:** 2026-12-17  
**Scope:** Review of the 2022 Heat Transfer Engineering paper and cross-check against the 2025 Sensors full text.

## Research completed
- Located the publisher record for Ujević Andrijić, Bolf, Rimac & Brzović (2022), DOI 10.1080/01457632.2021.2016149.
- Confirmed from the publisher abstract that the study uses continuous refinery historian temperatures and flow rates, and compares semi-empirical NTU, neural-network and dynamic NFIR models for shell-and-tube exchanger fouling detection.
- Confirmed the article acknowledges INA/MOL—Refinery Rijeka.
- Reopened the full 2025 Sensors paper and extracted the exchanger geometry, six process channels, sample cadence/count, selected operating cycle, crude categories, lab assays, missing-data handling, clean-initiation assumption, model setup and derived fouling indicator.
- Identified direct methodological linkage: the 2025 article cites the 2022 study as its NTU-method source.
- Kept uncertainty explicit: the 2022 publisher full text was inaccessible, so exact tag, sample count, time span, NFIR configuration and row-level overlap are not asserted.

## Repository changes
- Created `literature/DEEP-REVIEW-RIJEKA-2022-2025-LINEAGE-2026-12-17.md`.
- Updated `literature/FOULING-LITERATURE-REVIEW-MATRIX-2026-12-17.md` with FOU-11 and a Rijeka evidence-family section.
- Updated `literature/README.md` with the new review link.
- Updated `research-management/CURRENT-STATUS.md` with findings and open acquisition tasks.

## Evidence interpretation
The 2022, 2024-online/2025-issue and 2025 Sensors papers are treated as one potentially overlapping Rijeka evidence family. They are not counted as three independent industrial datasets. Exact row-level reuse remains unresolved.

## Open actions
1. Obtain the permitted full text of the 2022 paper.
2. Obtain and inspect the Petroleum Science and Technology paper.
3. Compare exchanger tags, cleaning dates, historian export windows and data dictionaries.
4. Request anonymized historian data, crude-batch assay mapping and cleaning/overhaul events from the authors.
5. Keep the 61,170-row Rijeka raw data as unavailable until a source file is actually acquired and checksum-verified.
