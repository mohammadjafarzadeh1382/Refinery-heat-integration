# Crude refinery preheat-train HEN — 6 hot / 1 cold literature case

**Dataset class:** published literature-derived HEN case  
**Disposition:** literature reproduction / path-combination / HRAT regression only  
**Disposition boundary:** NOT RAW HISTORIAN; not a new independent refinery dataset and not a fouling validation record.

## Primary 2022 publication

Osman, A.; Mirghani, M.S. (2022), “Energy Savings in the Heat Exchanger Network of an Oil Refinery Pre-Heat Train Unit Using a Path’s Combination at Different HRAT Values,” *Processes*, 10(12), Article 2541.
- DOI: https://doi.org/10.3390/pr10122541
- Article: https://www.mdpi.com/2227-9717/10/12/2541
- Published: 29 November 2022.
- Article licence: CC BY 4.0.

The article's Methodology identifies the example as a common existing HEN adopted from reference [20], rather than newly collected plant data. It further says the same case and the same Table 1/Table 2 inputs had previously been studied by Ibrahim [21].

## Source lineage

**Panjeshahi and Tahouni (2008)** — reference [20] in the 2022 article:
- “Pressure drop optimisation in debottlenecking of heat exchanger networks,” *Energy*, 33(6), 942–951.
- DOI: https://doi.org/10.1016/j.energy.2007.09.013.
- The 2008 paper's base/pre-throughput-increase stream and exchanger tables match the fluid names, flow/property basis, areas and baseline heat-transfer coefficients used by the 2022 case. The exchanger IDs differ and are crosswalked by fluid name in processed/source-lineage-crosswalk.csv.
- The 2008 paper also studies a later 20% throughput-increase debottlenecking configuration. That later flow set is not mixed with the 2022 base case.
- The 2008 paper itself cites Panjeshahi's 1992 UMIST thesis and a 1990 Polley/Panjeshahi/Jegede paper when describing the crude preheat train. Those are deeper lineage leads; their binaries and licences were not obtained here, so the earliest source of the plant case is not considered fully traced.

**Ibrahim (2013)** — reference [21] in the 2022 article:
- M.A.M. Ibrahim, *Energy Optimization and Retrofit of Heat Exchanger Networks Case Study: Preheat-Train of the Crude Distillation Unit*, University of Gezira, 2013.
- The 2022 authors identify this as a same-case predecessor using the same Tables 1 and 2. The thesis file and its licence were not independently obtained in this audit.

This lineage means the dataset must not be counted as a separate independent refinery or a newly measured site. See SOURCE-REVIEW.md and validation/source-discrepancies.csv.

## Base network from 2022 Figure 1 and Tables 1–2

The existing network has six hot streams, one cold crude stream, six process-process exchangers (E1–E6), one heater (H) and five coolers (C1–C5). The base HRAT is 35 °C.

| Hot fluid | 2022 match | Hot inlet → process-exchanger outlet (°C) | CP (kW/K) | Process duty (kW) | Downstream cooler duty (kW) | Final cooler outlet (°C) |
|---|---|---:|---:|---:|---:|---:|
| Kerosene | E6 / C1 | 180 → 79.6 | 59.8 | 6,000 | 2,970 | 30 |
| LGO | E3 / C2 | 270 → 138.88 | 114.4 | 15,000 | 11,312 | 40 |
| HGO | E4 / C3 | 350 → 128.11 | 33.8 | 7,500 | 3,316 | 30 |
| ATB | E1 / C4 | 380 → 228.90 | 145.6 | 22,000 | 26,048 | 50 |
| Naphtha | E5 / C5 | 150 → 115.04 | 657.8 | 23,000 | 9,890 | 100 |
| BPA | E2 | 290 → 190 | 384.8 | 38,480 | — | — |

The temperatures in the “process-exchanger outlet” column are the stream temperatures after process heat exchange and before the cooler. The cooler outlet temperatures are separate values. Both stages are preserved separately in processed/streams.csv.

Cold crude: 20 → 390 °C, CP=520 kW/K, process-exchanger recovery=111,980 kW, heater duty=80,418 kW.

Base totals:
- Six process exchangers: 111,980 kW.
- Five coolers: 53,536 kW.
- Heater plus coolers: 133,954 kW.
- Six exchanger areas: 6,960 m².

## Derived crude-feed stages

The seven crude heating segments in processed/crude-feed-heating-segments.csv follow the sequence E6 → E5 → E4 → E3 → E2 → E1 → H. Their outlet endpoints are reconstructed from cumulative Q/CP using crude CP=520 kW/K; they are not separately published stream rows.

The overall crude load calculated from 520 × (390−20) is 192,400 kW. The sum of published process recovery plus heater is 192,398 kW, a −2 kW residual (−0.00104%) due displayed precision.

## 2008 operating/property basis and HTC crosswalk

The base stream flow rates and fluid properties in processed/panjeshahi-2008-stream-operating-basis.csv are from Panjeshahi and Tahouni (2008) Table 2, not new 2022 measurements. Flow × Cp / 1000 reproduces the six hot-stream CP values and the cold crude CP reported by 2022 Figure 1.

The 2022 Table 1 shell-side h values are retained in original kW/(m² K) units and converted to W/(m² K) in the crosswalk. The 2008 baseline Table 4 values are kept alongside them. HGO and ATB show small differences (−0.9 and −0.3 W/(m² K)); BPA shows a material +59.6 W/(m² K) difference. The crude tube-side coefficient matches at 343 W/(m² K). No coefficient is silently replaced or averaged.

## Utility paths and combined path options

The 2022 Table 3 gives eleven individual utility paths A–K. Table 4 combines them into five options:
1. D + E
2. A + B + C
3. A + B + J + K
4. A + B + C + D + E
5. A + F + B + C + D + E

Option 5 is a six-path combination; all six paths are retained in processed/combined-path-options.csv.

## HRAT appendices and validation

The published appendices contain:
- Tables A1–A5: 80 process-exchanger heat-duty rows across five options and sixteen HRAT points (Existing, 2–30 °C in 2 °C increments).
- Tables A6–A10: 80 utility heat-duty rows across the same options and HRAT points.

Files:
- processed/process-exchanger-hrat-results.csv
- processed/utility-hrat-results.csv
- validation/process-hrat-total-reconciliation.csv
- validation/utility-hrat-total-reconciliation.csv
- validation/energy-balance-check.csv
- validation/source-discrepancies.csv

The row-sum checks flag source discrepancies rather than rewriting the tables. In particular:
- Option 4 process totals have +4 kW residuals at HRAT 10, 12 and 14 °C.
- Option 5 at HRAT 12 °C has component sum 114,855 kW versus printed total 114,955 kW (−100 kW residual).
- Option 1 utility total at HRAT 2 °C differs by −2 kW.
- Options 2 and 4 have negative cooler C1 duties at HRAT 2, 4, 6 and 8 °C. The paper treats these values as unphysical/unfeasible and limits interpretation of these options to HRAT ≥10 °C.
- Table A5 HRAT 28 prints the E3 value as “17501” without a thousands separator; the stored integer is 17,501 kW.

## Economic summary and precision

The reported optimal HRAT values for Options 1–5 are 8, 14, 10, 14 and 10 °C. Table 5 and figures report area targets and approximate total costs. The paper identifies Option 3 as preferred over Option 5: both have similar/identical savings, while Option 3 uses USD 341,000 capital and has a reported 0.87-year payback, compared with USD 522,000 capital for Option 5. Option 1 has the highest savings but is excluded by the authors as a preferred energy-saving option because HRAT=8 °C is a weak temperature driving force. Options 2 and 4 have payback greater than two years.

Figure-read cost, saving and investment values are stored as approximate values and are marked as such in processed/optimization-results-summary.csv. Table 2 labels utility prices as USD/kW while the article uses annual cost values; the time-basis ambiguity is recorded in validation/source-discrepancies.csv and is not silently resolved.

## Repository layout

- processed/streams.csv — seven base stream/service rows and post-cooler outlet distinction.
- processed/crude-feed-heating-segments.csv — seven reconstructed crude-feed segments and cumulative endpoint check.
- processed/utilities.csv and processed/case-results.csv — base utility and case summary.
- processed/panjeshahi-2008-stream-operating-basis.csv — the earlier source's flow/property basis.
- processed/source-lineage-crosswalk.csv — numeric stream/exchanger crosswalk and HTC comparison.
- processed/utility-paths.csv and processed/combined-path-options.csv — Tables 3 and 4.
- processed/process-exchanger-hrat-results.csv and processed/utility-hrat-results.csv — appendix tables A1–A10.
- processed/optimization-results-summary.csv — optimum HRAT and economic summary with precision labels.
- SOURCE-REVIEW.md, QA-REPORT.md, DATA-DERIVATION.txt, DATA-AVAILABILITY.txt and LICENSE-AND-ATTRIBUTION.txt — source, QA, provenance and rights.
- validate_crude_preheat.py and .github/workflows/validate-crude-preheat-6h1c.yml — deterministic QA and path-triggered CI.

## Scientific-use boundary

This is a literature-based network, not an operator-supplied historian data export. It has no time-series data, tag-level measurements, fouling resistance, cleaning records, pressure-drop history or validated long-term plant performance. Use it for literature-case reproduction, energy-balance regression, utility-path combination and HRAT algorithm testing only. Do not count it as a new independent refinery and do not use it as direct fouling validation evidence.


## Verified CI execution
GitHub Actions validation completed successfully: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49879451515. Tested commit: 38e6a8a8d8d1ca73f9e45cad3622ec64328291bd. Archived QA log: https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49879451515/artifacts/17037643252 (artifact ID 17037643252). The run validates transcription and internal reproducibility for the base network, lineage crosswalk, paths and HRAT appendices. It does not establish raw Historian availability, an independently identified refinery, or fouling validation; documented REVIEW discrepancies remain open as source caveats.
