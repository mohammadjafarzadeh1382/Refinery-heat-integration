# Refinery Heat Integration

A reproducible research repository for process integration and heat-exchanger network (HEN) analysis in refinery and petrochemical systems.

**Research scope:** Pinch Analysis, heat recovery, heat-exchanger network synthesis and optimization, refinery preheat trains, fouling-aware analysis, operating uncertainty, multi-utility integration, and industrial waste-heat recovery.

> **Data integrity policy:** This repository distinguishes (1) source-transcribed benchmark tables, (2) published benchmark input files, (3) published industrial engineering parameters and summary statistics, (4) macro-sector energy data, and (5) missing/raw data that are only cited but not obtained. A published case study is not automatically a raw plant historian dataset. No missing stream values or time-series records are fabricated.

## Research objectives
1. Preserve traceable sources and record provenance, version, license and extraction method.
2. Build reproducible datasets for pinch targeting, utility targeting and HEN optimization.
3. Validate stream heat balances, units and source transcription before numerical experiments.
4. Reproduce published targets and compare against established benchmarks.
5. Extend analysis to fouling, cleaning schedules, uncertain operating conditions, multi-utility systems and multi-objective optimization.
6. Keep assumptions and synthetic scenarios separate from measured or published data.

## Repository map
| Path | Purpose |
|---|---|
| `datasets/` | Benchmark cases, industrial data, manifests and provenance |
| `literature/` | Bibliography and source-paper register |
| `data-processing/` | Extraction, parsing, cleaning and validation scripts |
| `pinch-analysis/` | Composite curves, GCC, pinch and utility targeting |
| `hen-optimization/` | HEN synthesis and optimization models |
| `fouling-analysis/` | Fouling, exchanger performance and cleaning studies |
| `uncertainty-analysis/` | Scenario and robust optimization |
| `simulation/` | Process simulation models and assumptions |
| `results/` | Reproducible outputs and benchmark comparisons |
| `figures/` | Generated plots |
| `documentation/` | Data dictionary, methods and research decisions |

## Current data inventory

### A. Stream-level HEN and Pinch data
- **PINCHCO transcriptions:** 22 case directories containing 202 process-stream rows in total (after including the original Case 23 and Case 24 datasets and the additional cases). This includes Cases 6–10, Cases 13–22, Cases 25 and 26, plus Cases 23 and 24. Case 8 contains three parameterized variants of one four-stream base case. Case 15 revisits the 9SP aromatics benchmark; Case 27 repeats the Case 14 multiple-utility example and is not counted as another independent dataset. The 20 additional case folders account for 173 process-stream rows (95 hot and 78 cold) before deduplication of related versions. The original refinery/petrochemical Cases 23 and 24 add 29 rows; across all PINCHCO case folders this gives 202 source-case rows (112 hot and 90 cold) before removing the exact 4-stream repeat between Case 8 and Case 21.
- **OpenHENS:** 18 CSV benchmark files (213 process-stream records) and one XLSX practice workbook are archived in `datasets/OpenHENS-benchmarks/`. The set is useful for algorithm testing, but includes non-refinery examples such as food/dairy and spray-drying cases. Some problems overlap published benchmarks in other folders.
- **Imperial minimum-matches archive:** 51 minimum-utility-cost input cases, 54 derived minimum-number-of-matches instances, and 18 GAMS model files are stored in `datasets/min-matches-benchmarks/`. These support utility-cost and network-matching algorithm tests; derived matching instances are not new independent stream datasets, and random cases are synthetic benchmarks.

### B. Industrial fouling and exchanger engineering data
- **2020 refinery preheat-train case:** nine modeled exchanger sections with geometry, fouling/deposition/removal parameters, cleaning durations/costs and economic parameters are stored in `datasets/refinery-preheat-train-2020/`. The paper reports 1,240 days of measured operating data, but the row-level time series is not publicly provided in the paper and is not archived here.
- **2025 refinery fouling study:** published summary statistics for six variables (each based on 61,170 observations), crude-oil-property summaries and exchanger geometry are stored in `datasets/refinery-fouling-2025/`. The raw time series is available from the authors on request, not in this repository.

### C. Sector-level heat and energy context
- **EU28 Industrial Process and Waste Heat (Mendeley, 2020):** only the aggregate table visible in the public preview is stored; the original CC BY 4.0 XLSX binary has not yet been transferred. This dataset reports process/waste heat for paper, chemical, refinery and food sectors, with refinery data limited to distillation-column reboilers/condensers.
- **IndustryHeat-EU (Zenodo, 2026):** public metadata and scope are registered in `datasets/IndustryHeat-EU-2026/`; the 79.5 kB ZIP binary could not be transferred. It reports EU27/member-state industrial demand by temperature bands and subsectors, not plant-level hot/cold HEN streams.
- **Swedish refinery:** the paper reports 212 thermal streams (122 hot and 90 cold), but a complete machine-readable 212-row table has not been verified or archived.

## Important limits before writing the article
The repository is now broad enough for a substantial algorithmic validation campaign, but it does not yet contain a large, complete and independently verifiable collection of refinery historian streams. Do not equate 213 OpenHENS records, 51 MUC inputs, 54 derived MNM inputs and 202 PINCHCO source-case rows with independent industrial plants. They are different source types and may overlap.

Case 23 has an unresolved energy-balance discrepancy in cold stream C10 (~13.044% in the preliminary check); its source value remains unchanged. Case 24 matches the rounded source values in the preliminary check. Case 25 reports unusually high utility costs whose origin the source says is unclear. Case 18 utility duties are not directly listed in its stream table. Case 26 Example 1 contains isothermal/phase-change streams for which sensible-heat mCp is not directly applicable. These cases require case-specific handling.

## Reproducibility rules
- Preserve raw source files unchanged; write normalized versions to separate `processed/` folders.
- Keep blank/missing values blank; never convert them to zero without explicit evidence.
- Include units, sign conventions, source table/page and calculation lineage.
- Record original source URL, access date, license and upstream commit where available.
- Verify Q ≈ mCp·|ΔT| only for sensible-heat streams; phase-change and utility rows require separate treatment.
- Do not redistribute third-party PDFs or data beyond the source license.
- Do not commit credentials, API tokens or private plant data.

## Start here
- [Dataset acquisition status](datasets/DOWNLOAD-STATUS.md)
- [Complete data-source register](DATA-SOURCES.md)
- [PINCHCO benchmark transcriptions](datasets/PINCHCO-Benchmarks/README.md)
- [OpenHENS benchmarks](datasets/OpenHENS-benchmarks/README.md)
- [Minimum-matches benchmarks](datasets/min-matches-benchmarks/README.md)

## License
No blanket license is assigned to all third-party data in this repository. Each source retains its own license and reuse conditions. Project-authored code and documentation can be licensed separately after the repository owner chooses a license.
