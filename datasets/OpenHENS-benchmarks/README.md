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
