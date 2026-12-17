# OpenHENS benchmark archive

## Upstream source
- Repository: https://github.com/waikato-ahuora-smart-energy-systems/OpenHENS
- Source directory: https://github.com/waikato-ahuora-smart-energy-systems/OpenHENS/tree/main/examples/cases
- Upstream revision inspected: `5081babe185e2b9c415970de7d269849ac02300b`
- Paper: Keegan Keysers Hall, Andreja Nemet, Zdravko Kravanja, and Timothy Gordon Walmsley, “OpenHENS: An open-source tool for heat exchanger network synthesis,” *Computers & Chemical Engineering*, 205 (2026), Article 109429. DOI: [10.1016/j.compchemeng.2025.109429](https://doi.org/10.1016/j.compchemeng.2025.109429)
- The paper reports testing OpenHENS on 13 benchmark problems. The public examples directory currently contains 18 CSV case files and one XLSX practice workbook; these counts describe files in the repository, not the paper's 13-problem experimental set.

## Files
- `raw/*.csv`: 18 source CSV files, copied without content edits.
- `raw/Pinch Practice Problem.xlsx`: original practice workbook, copied as a binary file.
- `case-manifest.csv`: stream counts, delimiters and basic unit metadata inferred from raw files.
- `processed/canonical-process-streams.csv`: derived convenience view of 213 process streams; source row numbers and extra source columns are retained. Q is derived as FCP×|ΔT| and is not a publisher-reported field.
- `processed/case-profile.csv`: per-case stream counts and derived hot/cold process loads.
- `processed/file-integrity.csv`: byte counts and SHA-256 hashes for the 18 CSVs and XLSX workbook.
- `processed/QA-REPORT.md`, `processed/qa-flags.csv`, and `processed/profile-summary.json`: reproducible archive QA.
- `LICENSE-MIT.txt`: the MIT license included in the upstream repository.

## Data characteristics
- Across the 18 CSV files there are 213 process-stream records: 123 hot and 90 cold.
- Individual cases range from 4 to 39 process streams.
- Temperature is recorded in K; heat-capacity flow in kW/K; heat-transfer coefficient in kW/m2-K. Stream-cost column is labelled $/kW-y in the source files.
- CSV delimiters are mixed (comma and semicolon). Each file starts with three header/units rows; parse the stream data using the `Designation` field, retaining only `Hot` and `Cold` records.

## How to use
Use the original files as immutable inputs. Read delimiter and stream counts from `case-manifest.csv`. Do not assume every file is a refinery case: some are generic or from food/dairy/spray-drying processes. They are primarily for algorithmic verification and sensitivity testing; cite the original benchmark papers identified by filenames and the OpenHENS paper.

## Provenance and licensing
The MIT license is preserved from the upstream software repository. It is included to preserve the upstream repository's licensing notice; it should not be read as a new independent license grant over the primary literature data represented by the benchmark cases. Cite the case's original publication where possible and check the publisher's reuse terms for any separate redistribution or publication.


## Independent archive QA — 17 December 2026
- Upstream HEAD checked against the pinned revision: 5081babe185e2b9c415970de7d269849ac02300b (7 July 2026).
- CI: [49949351813](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49949351813) — SUCCESS.
- Verified 18 CSV cases / 213 process streams (123 hot, 90 cold), 16 semicolon-delimited and 2 comma-delimited files, plus one XLSX practice workbook.
- All manifest stream counts and simple temperature-direction/domain checks pass; zero QA flags.
- The Walmsley milk-evaporator file reuses Number values across differently described streams. Composite identity uses designation, number, subsystem and description; the original Number field is not rewritten.
- This remains a mixed-sector benchmark archive, not 18 refineries. The milk-evaporator and spray-dryer cases are food-process examples; other cases require source-by-source sector classification.
- The upstream MIT licence is not a blanket data licence for third-party literature datasets.
