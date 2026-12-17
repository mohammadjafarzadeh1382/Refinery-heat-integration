# 26-exchanger refinery HEN — dataset lineage and reproducibility audit

**Audit date:** 2026-12-17  
**Scope:** Resolve whether the 2021 and 2023 studies describe independent refinery datasets; trace earlier records from the same research group; separate plant measurements from inferred fouling indicators and simulated schedules.

## 1. Confirmed primary studies

### A. Trafczynski et al. (2021)

M. Trafczynski, M. Markowski, K. Urbaniec, P. Trzcinski, S. Alabrudzinski & W. Suchecki, *Estimation of thermal effects of fouling growth for application in the scheduling of heat exchangers cleaning*, Applied Thermal Engineering, 2021, article 116103. DOI: https://doi.org/10.1016/j.applthermaleng.2020.116103.

The publisher record states:
- a real-life crude-distillation-unit heat-exchanger network;
- 26 shell-and-tube, multi-pass, floating-head exchangers;
- CDU crude throughput of 220 kg/s;
- historical measurement data from three years of continuous network operation;
- three methods to infer fouling thermal resistance from measured operating parameters;
- hypothetical cleaning schedules and simulated attainable energy/economic savings.

The measured channels are not direct fouling-resistance sensors. Fouling thermal resistance is estimated from process measurements and calculated overall heat-transfer coefficients. Thus the raw measured inputs, calculated U values, inferred Rf histories and simulated cleaning outcomes are four different evidence layers.

### B. Trafczynski, Markowski & Urbaniec (2023)

M. Trafczynski, M. Markowski & K. Urbaniec, *Energy saving and pollution reduction through optimal scheduling of cleaning actions in a heat exchanger network*, Renewable and Sustainable Energy Reviews 173 (2023), 113072. DOI: https://doi.org/10.1016/j.rser.2022.113072.

The publisher's introduction explicitly states that:
- its fouling-monitoring method is the same least-squares method as reference [42] in the article;
- reference [42] is the authors' previous measurement-aided monitoring study;
- that previous study used the database of operating parameters recorded over three years;
- the 2023 paper uses the same measurement-aided method and tests the optimization on real-life measurement data from a 26-unit HEN recorded during a three-year production period.

Reference [42] is the 2021 Applied Thermal Engineering study listed above. The evidence therefore supports treating the 2021 and 2023 papers as the **same underlying three-year, 26-exchanger dataset family**, not as two independent industrial datasets. The 2023 article adds a new cleaning-schedule optimization analysis; it does not establish a second independent historian acquisition.

The 2023 case description further identifies:
- a CDU-connected 26-unit network;
- crude throughput of 220 kg/s;
- shell-and-tube, multi-pass, floating-head exchangers;
- crude heating from ambient temperature to approximately 370 °C using heat recovered from hot distillation products and pump-around streams.

### C. Trafczynski, Markowski & Urbaniec (2018)

M. Trafczynski, M. Markowski & K. Urbaniec, *Monitoring of Important Variables Affecting the Formation of Fouling in Crude Oil Heat Exchangers*, Chemical Engineering Transactions 70 (2018), 1921–1926. DOI: https://doi.org/10.3303/CET1870321.

The publisher abstract reports process-data records acquired during five years of operation of a heat-exchanger network coupled to a CDU. The study considers flow velocities on shell and tube sides, tube-wall temperatures and shear rates, and estimates their influence on fouling growth.

**Lineage status (updated 2026-12-17):** Cross-check against Markowski & Trafczynski (2011) identifies the same distinctive 220 kg/s CDU, 26-unit floating-head shell-and-tube network and the exact equipment tags E05, E09 and E25. The 2018 five-year data are therefore high-confidence evidence from the same physical network family as the 2011 anchor. The exact calendar intersection and raw-row overlap with the later three-year 2021/2023 archive remain unresolved because the latter papers do not expose exact dates or a full tag crosswalk. See Section 10 and `POLISH-CDU-26-EXCHANGER-LINEAGE-RECONCILIATION-2011-2025-2026-12-17.md`.

## 2. Dataset family and independence determination

| Record | Reported scope | Relation to other records | Dataset count treatment |
|---|---|---|---|
| 2018 CET | Five years, two operating windows, E05/E09/E25 | High-confidence same physical Polish CDU network family as 2011; exact row/date overlap with 2021/2023 remains unresolved | Additional measurement period from the same network family; not a separate refinery family |
| 2021 Applied Thermal Engineering | Three years; real CDU HEN; 26 exchangers; 220 kg/s | Primary detailed measurement-aided fouling-resistance estimation study | One industrial dataset family |
| 2023 Renewable & Sustainable Energy Reviews | Three years; same 26-unit HEN; explicitly reuses 2021 study's least-squares monitoring method/data basis | Direct continuation / optimization extension of the 2021 evidence | Same dataset family; not a new independent dataset |

**Confirmed minimum:** one three-year, 26-exchanger industrial measurement dataset family used in both 2021 and 2023 publications.

**Additional measurement evidence:** the 2018 five-year E05/E09/E25 records from the same high-confidence network family; whether the periods overlap the later three-year archive remains unresolved.

## 3. What is measured, inferred and simulated?

| Layer | Examples | Evidence label |
|---|---|---|
| Raw plant measurements | Temperatures, flow rates and other operating parameters used by the authors | Measured historian/process data (exact full tag dictionary not publicly confirmed) |
| Calculated process quantities | Overall heat-transfer coefficients, interval averages and heat duties | Derived/calculated |
| Fouling state | Thermal fouling resistance trajectories obtained by measurement-aided methods, including least-squares estimation | Inferred state, not a direct sensor measurement |
| Cleaning scenarios | Assumed or optimized dates/frequencies of online cleaning | Hypothetical/retrospective decision scenario |
| Energy and emissions benefits | HEN performance and avoided-cost estimates under cleaning scenarios | Model-derived counterfactual, not observed realized savings |

The 2023 article's objective is the avoided operating cost associated with a proposed cleaning schedule. Its results are retrospective optimization based on historical process data and simulated network performance. They are not a prospective controlled field trial of an automatically deployed schedule.

## 4. Data acquisition and reproducibility status

| Item | Status |
|---|---|
| Published existence of three-year industrial operating records | Confirmed |
| Number of exchangers and CDU context | Confirmed: 26 exchangers, 220 kg/s |
| Measurement-to-fouling estimation methodology | Published and described at method level |
| Full raw historian CSV / row-level records | Not located in the inspected public publisher records |
| Complete tag dictionary, units, sampling frequency and quality flags | Not confirmed |
| Exact timestamps and operating/maintenance event log | Not confirmed |
| 2018 network identity relative to 2011 anchor | High-confidence match based on throughput, exchanger construction and exact E05/E09/E25 tags |\n| Exact calendar / row-level overlap of the 2018 records with the 2021/2023 three-year archive | Unresolved; later archive dates and row-level crosswalk not published |
| Raw-data reuse/redistribution licence | Not established |
| Independent reproduction of 26 exchanger Rf trajectories | Not possible from publisher abstract/metadata alone |

The 2021 and 2023 publisher pages do not provide a confirmed public download of the underlying historian records. A paper's detailed methods and figures are not equivalent to access to its raw CSV.

## 5. Additional related cleaning-scheduling studies (not new measured datasets)

### Huda et al. (2020) — unit cleanability

Huda, H., Handogo, R., Biyanto, T. R., Wu, W. & Adi, V. S. K. (2020). *Oil Refinery Heat Exchanger Network Cleaning Scheduling Strategy with Unit Cleanability Consideration*. ASEAN Journal of Chemical Engineering 20(1), 31–48. DOI: https://doi.org/10.22146/ajche.51880.

The study considers 11 operating refinery heat exchangers and investigates cleaning thresholds based on overall heat-transfer coefficient, the number of units available for cleaning per day, and the extra heating demand while an exchanger is offline. It is relevant to practical maintenance-capacity constraints. The abstract and publisher record do not establish an openly released raw historian dataset; do not add it to the raw industrial dataset count without a full-text provenance audit.

### De Cesaro et al. (2025) — tube- and shell-side fouling

De Cesaro, J. P. V., Ravagnani, M. A. S. S., Mele, F. D. & Costa, C. B. B. (2025). *Cleaning Schedule Optimization of Heat Exchangers with Fouling on Tube and Shell Sides: A Metaheuristic Approach*. Energies 18(1), 71. DOI: https://doi.org/10.3390/en18010071.

The article develops an integer particle-swarm optimization approach and considers fouling on both tube and shell sides plus tube-side ageing. It evaluates five HEN case studies over a one-year modeled horizon, with ten-day intervals, specified physical/economic assumptions and supplementary files S1/S2. This is a valuable modeling/optimization reference, but its five cases are model case studies, not five newly acquired refinery historian datasets. The article's Data Availability Statement points to programming logic and case-study variable values, with further information available from the authors.

### Markowski et al. (2022) — non-random schedule optimization

Markowski, M., Trzcinski, P. & Markowska, D. (2022). *The Non-Random Method of Cleaning Schedule Optimization for Heat Exchangers in a HEN*. Chemical Engineering Transactions 94, 1243–1248. DOI: https://doi.org/10.3303/CET2294207.

The study reports a 26-exchanger CDU network processing 800 t/h and compares a non-random sensitivity-based scheduling method with Monte Carlo. The case reports USD 2.33 million/year versus USD 2.19 million/year in savings and 36 versus 49 cleaning interventions. The reported case has the same 26-unit scale as the Trafczynski network, but the accessible abstract does not establish identical asset identity, source historian or data period. Do not merge or count it as the same raw dataset without full-text provenance confirmation.

## 6. Research implications

1. Dataset counts must be based on independent plant assets and measurement periods, not publication counts.
2. The 2021 and 2023 papers count as one dataset family with two analytical contributions.
3. The 2018 record is now linked with high confidence to the same Polish CDU physical network family; only its exact period/row overlap with the 2021/2023 archive remains unresolved. The 2022 Markowski case remains model-based, with exact asset identity unconfirmed.
4. Fouling resistance labels should be tagged as inferred from process measurements, not directly measured.
5. Cleaning dates in optimization studies must be separated into historical observed maintenance events, assumed hypothetical actions and algorithmically optimized recommendations.
6. Energy/emissions savings must be reported as simulated counterfactual estimates unless actual post-implementation measurements are supplied.
7. Raw data acquisition requests should seek the exact historian tags, units, sampling interval, timestamp range, missingness flags, asset mapping, cleaning history and permission conditions.

## 7. Recommended author-data request

Request from the corresponding authors of the 2021/2023 papers:

- raw or appropriately anonymized three-year measurement table for all 26 exchangers;
- exact start/end dates and time resolution;
- tag/variable dictionary, units and exchanger-to-tag mapping;
- raw quality flags, missing-value handling and sensor calibration/replacement history;
- exact algorithm and interval aggregation settings used to estimate U and Rf;
- the three measurement-aided Rf estimation methods and any scripts/workbooks;
- observed maintenance and cleaning dates, scope and method, if available;
- confirmation of the exact calendar intersection and raw-row overlap between the 2018 E05/E09/E25 two-window records and the 2021/2023 three-year all-26 archive;
- written data-use, citation and redistribution conditions.

No author contact has been sent by this audit. No raw plant data are claimed to have been downloaded.

## 8. Sources

- 2021 Applied Thermal Engineering publisher record: https://doi.org/10.1016/j.applthermaleng.2020.116103
- 2023 Renewable and Sustainable Energy Reviews publisher record: https://doi.org/10.1016/j.rser.2022.113072
- 2018 Chemical Engineering Transactions publisher record: https://doi.org/10.3303/CET1870321
- 2020 ASEAN Journal of Chemical Engineering article: https://doi.org/10.22146/ajche.51880
- 2022 Chemical Engineering Transactions article: https://doi.org/10.3303/CET2294207
- 2025 Energies article: https://doi.org/10.3390/en18010071

## 9. Audit conclusion

**2011, 2018, 2021 and 2023 belong to one high-confidence Polish CDU physical-network family.** The 2021 and 2023 papers use one confirmed shared three-year, 26-exchanger dataset family; the 2018 paper adds five years of E05/E09/E25 operating records from the same network family, but its exact row/date overlap with the later archive is unresolved. The 2022 and 2025 cases are model-based and are not new raw historian datasets. The raw 26-exchanger and 2018 historian files and reuse permission remain unacquired/unconfirmed.


## 10. Addendum — 2011 network anchor and five-year 2018 asset cross-check (2026-12-17)

A further source-level comparison materially sharpens the 2018 lineage assessment. Markowski and Trafczynski (2011), in the Warsaw University of Technology publication *Diagnozowanie wpływu osadów na strumień regenerowanego ciepła w sieci wymienników* (pp. 105–120), describes an industrial CDU network with 220 kg/s crude throughput, approximately 150 MW heat recovery, 26 shell-and-tube floating-head exchangers, and equipment tags including E-05, E-09 and E-25. Repository record: https://repo.pw.edu.pl/info/article/WUT291647/ ; full text: https://repo.pw.edu.pl/docstore/download/WUT291646/PDT2011_Markowski_Trafczynski.pdf.

The 2018 full text identifies a Polish CDU case with the same 220 kg/s nominal throughput and straight-tube floating-head shell-and-tube exchangers, and names E25, E09 and E05 as the monitored equipment. It reports five years of operating records in two windows:
- 2006-08-15 to 2009-05-07;
- 2009-06-10 to 2011-10-04;
with cleaning between the two periods.

The exact same three exchanger tags in the 2011 network schematic and the 2018 monitored set, together with the distinctive 220 kg/s duty and floating-head configuration, provide **high-confidence evidence that the 2011 and 2018 sources refer to the same Polish CDU network family**. This changes the earlier conservative wording in Section 1C: the 2018 source is no longer merely a same-group / same-topic record with unconfirmed asset identity. Network-family linkage is strong. The exact raw-row overlap between the 2018 three-exchanger, two-window record and the 2021/2023 three-year, all-26-exchanger archive nevertheless remains unresolved because the later papers do not publish their exact calendar boundaries or tag-level crosswalk.

Accordingly:
- 2011 is an early physical-network and data-method description, not a separately established raw historian release.
- 2018 provides five years of real operating evidence for E05/E09/E25 within the same high-confidence network family, in two windows separated by cleaning.
- 2021 and 2023 are one shared three-year, 26-exchanger historian-data family.
- The relationship between the 2018 two-window subset and the 2021/2023 three-year archive is **same network family; possible overlap or complementary period; exact row-level relation unresolved**. Do not count it as a different refinery, and do not claim identical observations.

The 2022 Markowski et al. 26-exchanger cleaning-schedule paper reports 800 t/h crude feed (approximately 222.2 kg/s), Ural crude, estimated properties from ASTM D86, a modeled one-year period and explicit economic assumptions. It does not disclose a new raw historian export or confirm the same asset tags. Classify it as a model-based scheduling case with possible network-template relation, not as a newly acquired independent historian dataset.

The 2025 de Cesaro et al. paper considers five modeled HEN configurations. Its supplementary-data statement describes S1 as programming logic and S2 as case-study variable values. These materials are useful for reproducing the optimization setup but do not constitute five new refinery historian datasets.

### Revised determination

The strongest defensible conclusion is one high-confidence Polish CDU physical-network family represented across the 2011/2018/2021/2023 sources; one confirmed shared three-year 26-exchanger measurement dataset family reused by the 2021 and 2023 papers; and a five-year E05/E09/E25 operational record in 2018 from the same network family whose row-level overlap with the later three-year archive is unknown. The 2022 and 2025 cleaning-schedule papers add model/optimization evidence, not independently confirmed raw industrial datasets.

### Additional source-level references

- Markowski & Trafczynski (2011), Warsaw University of Technology repository record and full text: https://repo.pw.edu.pl/info/article/WUT291647/ ; https://repo.pw.edu.pl/docstore/download/WUT291646/PDT2011_Markowski_Trafczynski.pdf
- Trafczynski et al. (2018), full text and DOI: https://www.aidic.it/cet/18/70/321.pdf ; https://doi.org/10.3303/CET1870321
- Markowski et al. (2022), full text: https://www.cetjournal.it/cet/22/94/207.pdf
