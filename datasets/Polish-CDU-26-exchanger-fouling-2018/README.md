# Polish CDU 26-exchanger family — 2018 five-year fouling evidence

**Dataset ID:** POLISH-CDU-26-FOULING-2018  
**Evidence type:** published industrial operating-history evidence; not raw historian data  
**Source:** Trafczynski, M., Markowski, M. & Urbaniec, K. (2018), “Monitoring of Important Variables Affecting the Formation of Fouling in Crude Oil Heat Exchangers”, *Chemical Engineering Transactions*, 70, 1921–1926. DOI: [10.3303/CET1870321](https://doi.org/10.3303/CET1870321). Full text: https://www.aidic.it/cet/18/70/321.pdf

## Scope and lineage

The paper studies three crude pre-heaters, E25, E09 and E05, in a Polish refinery CDU rated at 220 kg/s and processing Russian Export Blend Crude Oil (REBCO). The exchangers are straight-tube, floating-head shell-and-tube units located before the desalter.

Two operating windows are explicitly stated:
- 2006-08-15 through 2009-05-07
- 2009-06-10 through 2011-10-04

The selected exchangers were cleaned between the two windows. This is approximately five years of operating evidence across two campaigns, not one uninterrupted series.

The equipment tags E05, E09 and E25, throughput and construction match the high-confidence Polish CDU network family described in the 2011 network paper. The 2021 and 2023 studies use one shared three-year, 26-exchanger measurement-data family. Exact timestamp and row overlap between the 2018 selected-exchanger records and the later all-26 archive remains unknown. These publications must not be counted as separate refineries.

## Archived files

- `source-evidence.csv`: six source-evidence records (three exchangers × two operating windows). It contains only values and statements explicitly reported in the paper or visibly approximated from its figures. Every value carries an evidence class.
- `QA-REPORT.md`: source transcription and quality limitations.
- `validate_source_evidence.py`: deterministic structural and provenance checks.

## Data layers

1. Plant inputs described by the paper: mass flow, temperatures, stream composition/properties and exchanger geometry.
2. Calculated quantities: heat duty, heat-transfer coefficients, wall temperature, velocities and shear stresses.
3. Inferred fouling state: (R_f=1/U_f-1/U_c); this is a calculated state, not a direct sensor channel.
4. Cleaning interval: an observed cleaning intervention is reported between the two windows.
5. Model/decision outputs: the paper's discussion of adaptive cleaning is not an observed field trial of an optimized schedule.

## Important restrictions

- The raw row-level historian files, sample cadence, row counts, full tag dictionary, quality flags, calibration records and cleaning work orders are not published in the inspected source.
- No raw CSV or synthetic time-series rows have been created.
- Approximate figure readings are not raw measurements and must not be merged into measured time-series tables.
- The source does not provide enough stream-level data to build a complete Pinch/HEN stream table or energy balance for this dataset.
- The article does not establish an open licence for redistribution of the underlying plant data. Cite the article and obtain permission before redistributing source-derived content beyond fair scholarly quotation/analysis.

## Intended research use

Use as industrial fouling evidence for asset-level lineage, method review, qualitative fouling-feature relationships and validation-protocol design. Do not use as a row-level training or independent quantitative validation dataset until raw data and rights are obtained.

## Primary source references

- Article page: https://www.cetjournal.it/index.php/cet/article/view/CET1870321
- DOI: https://doi.org/10.3303/CET1870321
- Full text PDF: https://www.aidic.it/cet/18/70/321.pdf
- Related network anchor (2011): https://repo.pw.edu.pl/info/article/WUT291647/
- Related 2021 study: https://doi.org/10.1016/j.applthermaleng.2020.116103
- Related 2023 study: https://doi.org/10.1016/j.rser.2022.113072


## Cross-publication lineage verification (2026-12-17)

The 2018 article does not publish the complete 26-exchanger network table, but its case can be linked to the established Polish CDU network family with high confidence:

1. **2011 network anchor:** Markowski and Trafczynski, *Diagnozowanie wpływu osadów na strumień regenerowanego ciepła w sieci wymienników* (2011), Warsaw University of Technology repository, describes a CDU processing 220 kg/s of crude, a heat-recovery network of 26 shell-and-tube floating-head exchangers, and a flowsheet containing tags E-25, E-05 and E-09. Repository record: https://repo.pw.edu.pl/info/article/WUT291647/; PDF: https://repo.pw.edu.pl/docstore/download/WUT291646/PDT2011_Markowski_Trafczynski.pdf.
2. **2018 selected-exchanger evidence:** Trafczynski et al. (2018), DOI 10.3303/CET1870321, independently states 220 kg/s REBCO CDU service, identifies E25/E09/E05 as selected pre-desalter exchangers, and reports two separated operating windows with an intervening cleaning period.
3. **2021 three-year network study:** Trafczynski et al. (2021), DOI 10.1016/j.applthermaleng.2020.116103, describes a real-life 26-exchanger CDU network processing 220 kg/s and three years of historical operating measurements.
4. **2023 cleaning-optimization study:** Trafczynski et al. (2023), DOI 10.1016/j.rser.2022.113072, uses the same stated 26-unit, 220 kg/s network family and three-year operating-record basis for cleaning-schedule optimization.

**Lineage decision:** count these publications as related evidence for one Polish CDU / 26-exchanger network family, not as four independent refinery datasets. The 2018 article contributes a five-year *calendar span across two production campaigns* for three selected exchangers; it is not a continuous five-year panel. The 2021/2023 publications describe a separate three-year continuous measurement window for the 26-unit network. The exact overlap of source timestamps, rows, tags, and campaign dates between the 2018 and later three-year dataset has not been demonstrated from publicly available row-level data. Keep the records in separate evidence layers and do not concatenate them.

## Methodological boundary

The paper's reported fouling resistance is inferred from calculated dirty and clean overall heat-transfer coefficients, not measured by a dedicated sensor. Its workflow explicitly requires raw mass flow, inlet/outlet temperatures, stream composition/properties, exchanger geometry, gross-error filtering, time averaging and data reconciliation before calculating heat-transfer coefficients. The current repository extract contains only 11 attributed evidence statements/figure approximations, not those underlying inputs. It therefore cannot support an independent recalculation of Q, U, Rf, or a full energy balance.

The 2011 source also reports simplifying assumptions in its exchanger model (including negligible pressure drop and heat loss, no phase change, and temperature-dependent properties); these assumptions must not be silently imported into a future model without checking their suitability for the target case.
