# Polish CDU 26-exchanger network — cross-publication lineage reconciliation (2011–2025)

**Review date:** 2026-12-17  
**Scope:** Reconcile the 2011 Warsaw University of Technology publication, the 2018 five-year monitoring paper, the 2021/2023 measurement-aided fouling studies, the 2022 cleaning-schedule paper, and the 2025 metaheuristic study. The purpose is to avoid counting repeated publications or model configurations as independent plant datasets.

## Executive conclusion

The 2011, 2018, 2021 and 2023 publications form a **high-confidence common Polish CDU/HEN asset-family lineage**. The linkage is supported by a distinctive combination of details, not merely by the same research group:

- crude throughput reported as 220 kg/s in the 2011 and 2018 records and again in the 2021/2023 studies;
- a 26-unit shell-and-tube HEN with floating heads in the 2011 network description and the 2021/2023 case;
- identical exchanger identifiers E-05, E-09 and E-25 in the 2011 network schematic and the three exchangers selected for the 2018 monitoring analysis;
- the 2018 paper explicitly uses five years of operating records from the CDU HEN, while the 2021/2023 publications use three years of operating records for the 26-unit network.

This establishes a strong connection at the **plant/network-family level**. It does **not** establish that the exact three-year record used in 2021/2023 is a strict subset of the 2018 five-year record: the 2021/2023 paper does not disclose calendar start/end dates, and the 2018 paper’s five-year coverage concerns three named exchangers rather than a publicly released complete 26-exchanger table. The precise raw-row overlap is therefore unresolved.

The 2021 and 2023 articles are one underlying three-year, 26-exchanger historian-data family, not two independent datasets. The 2018 paper is additional coverage from the same strongly linked network family, not evidence of a separate refinery. The 2011 publication is an earlier description of the same network and industrial-data methodology, not proof of a separately acquired dataset.

The 2022 26-exchanger scheduling paper presents a modeled one-year case using assumed economic inputs and estimated fluid properties; it does not document a new historian export. The five 2025 case studies are numerical model configurations and must not be counted as five new refinery datasets.

## 1. Network anchor: Markowski and Trafczynski (2011)

**Original title:** “Diagnozowanie wpływu osadów na strumień regenerowanego ciepła w sieci wymienników.”  
**Authors:** Mariusz Markowski and Marian Trafczyński.  
**Publication record:** 2011, in *Inżynieria Mechaniczna — Innowacje dla Przedsiębiorstw*, pp. 105–120.  
**Repository record:** https://repo.pw.edu.pl/info/article/WUT291647/  
**Full text:** https://repo.pw.edu.pl/docstore/download/WUT291646/PDT2011_Markowski_Trafczynski.pdf  
**Working English rendering of title:** “Diagnosing the effect of deposits on heat recovery in a heat-exchanger network.” This is a descriptive translation, not a publisher-supplied English title.

### 1.1 Physical-network fingerprint

The publication describes an industrial crude-distillation heat-recovery network with:

- crude throughput: 220 kg/s;
- approximate network heat-transfer capacity: 150 MW;
- 26 shell-and-tube heat exchangers;
- floating-head construction;
- a process arrangement from stored crude through pretreatment/desalting and pre-distillation toward the process furnace;
- equipment labels E-01 through E-26, including E-05, E-09 and E-25.

These details match the distinctive equipment and throughput fingerprint reported in the 2018 monitoring article and the later 2021/2023 studies. The 2011 source is therefore an important early anchor for the same likely industrial network family.

### 1.2 What the 2011 source does and does not provide

The text describes acquisition of historical process measurements from the plant instrumentation/control system. The required process data include stream temperatures and mass flow rates, chemical composition/properties, and exchanger geometry. It also describes dynamic-model analysis to select averaging periods, steady-state data reconciliation and gross-error/missing-data treatment before calculating fouling effects.

The publication illustrates network-level model consequences over an approximately 2.5-year operating-time axis. That modeled horizon must not be mistaken for a confirmed row-level historian export or a separately documented 2.5-year dataset. No downloadable raw CSV, full tag dictionary, sampling cadence, timestamped maintenance log or redistribution licence was identified in the repository record inspected.

## 2. Five-year monitoring evidence: Trafczynski et al. (2018)

**Citation:** Trafczynski, M., Markowski, M., & Urbaniec, K. (2018). “Monitoring of Important Variables Affecting the Formation of Fouling in Crude Oil Heat Exchangers.” *Chemical Engineering Transactions*, 70, 1921–1926. DOI: https://doi.org/10.3303/CET1870321.  
**Full text:** https://www.aidic.it/cet/18/70/321.pdf

### 2.1 Direct asset match to the 2011 network

The 2018 paper states that the real-life equipment consists of straight-tube, floating-head shell-and-tube exchangers installed before the CDU desalting unit, with the CDU rated at 220 kg/s crude throughput. It identifies three monitored pre-heaters by their plant tags: **E25, E09 and E05**. The paper points to a process-flow diagram in Markowski et al. (2013b).

Those exact equipment labels occur in the 2011 paper’s 26-exchanger network schematic. Combined with the same 220 kg/s throughput, CDU service, shell-and-tube/floating-head design and research-group continuity, this is strong evidence that the 2018 study monitors three specific exchangers from the 26-exchanger network family described in 2011. The plant is anonymized in the accessible paper; an explicit refinery name or equipment master-data crosswalk is not published.

### 2.2 Time coverage and operational events

The 2018 article reports five years of records, split into two production windows:

| Window | Reported dates | Interpretation |
|---|---|---|
| First | 2006-08-15 to 2009-05-07 | First monitored production period |
| Second | 2009-06-10 to 2011-10-04 | Second monitored production period |
| Between windows | After 2009-05-07 and before 2009-06-10 | The selected exchangers were cleaned |

These are two operating windows separated by cleaning, not one uninterrupted five-year series. The paper does not provide the source row count, sampling interval, per-tag completeness, exact data-quality flags or a timestamped cleaning work order.

### 2.3 Inputs and derived variables

The paper describes required process inputs as mass flow, temperature and chemical-composition parameters for the relevant streams, together with exchanger geometry. The records are preprocessed by gross-error filtering, time averaging sufficient for steady-state heat-exchanger models and data reconciliation.

The following quantities must be classified separately:

| Quantity | Evidence class | Notes |
|---|---|---|
| Stream mass flow, inlet/outlet temperatures and composition/property inputs | Plant measurements or plant-supplied process data | Exact tag names, cadence and complete units dictionary are not released |
| Exchanger geometry | Design/asset data | Not a time-series measurement |
| Heat duty and heat-transfer coefficients | Calculated | Derived from process measurements and thermal models |
| Fouling resistance Rf | Inferred/derived state | Calculated from clean and fouled heat-transfer resistance; not a direct sensor channel |
| Tube-wall temperature | Calculated | Derived using bulk temperatures, heat-transfer coefficients and effective mean temperature difference |
| Tube- and shell-side velocity | Calculated | Derived from mass velocity and density |
| Tube- and shell-side wall shear stress | Calculated | Derived from velocity, density and friction factors |

The article defines the clean and dirty overall coefficients, then calculates fouling resistance as:

Rf = 1/Uf − 1/Uc

where Uc is the clean overall heat-transfer coefficient and Uf is the overall coefficient inferred from measured heat load and temperature driving force. The derived wall temperature, velocity and shear-stress trends should therefore not be treated as direct instrumentation channels unless separately confirmed.

### 2.4 Reproducibility limits

The paper presents plots for E25, E09 and E05 and gives the five-year date windows, but does not publish the raw row-level records. The figures are not a substitute for the original historian data. Digitizing plots would produce approximate figure-derived values, not raw measurements, and such values must never be labelled as the original plant dataset.

## 3. Three-year, 26-exchanger study family: Trafczynski et al. (2021, 2023)

### 3.1 2021 measurement-aided fouling study

**Citation:** Trafczynski, M., Markowski, M., Urbaniec, K., Trzcinski, P., Alabrudzinski, S., & Suchecki, W. (2021). “Estimation of thermal effects of fouling growth for application in the scheduling of heat exchangers cleaning.” *Applied Thermal Engineering*, article 116103. DOI: https://doi.org/10.1016/j.applthermaleng.2020.116103.

The publisher record identifies a real-life CDU HEN with 26 shell-and-tube, multi-pass, floating-head exchangers, crude throughput of 220 kg/s and three years of continuous historical operating measurements. The study compares three measurement-aided approaches to estimating fouling thermal resistance and uses the estimates to simulate the consequences of hypothetical cleaning schedules.

### 3.2 2023 scheduling extension

**Citation:** Trafczynski, M., Markowski, M., & Urbaniec, K. (2023). “Energy saving and pollution reduction through optimal scheduling of cleaning actions in a heat exchanger network.” *Renewable and Sustainable Energy Reviews*, 173, 113072. DOI: https://doi.org/10.1016/j.rser.2022.113072.

The 2023 publisher text explicitly says that the previous study [42] used the same three-year operation-parameter database and compared the least-squares measurement-aided fouling-monitoring method with alternatives. It then says the present 2023 work uses that same preferred method and real-life measurement data from the 26-unit HEN recorded during a three-year production period.

The evidence is direct: **2021 and 2023 are two publications built on one three-year, 26-exchanger industrial measurement-data family.** The 2023 contribution is a different optimization analysis, not a second historian acquisition.

### 3.3 Relationship to the 2018 five-year records

The physical-network match is strong because:
- 2018 and 2021/2023 both identify a Polish CDU/HEN case with 220 kg/s throughput;
- 2018 names E05, E09 and E25, which are present in the 2011 26-exchanger network schematic;
- the 2011 network has 26 shell-and-tube floating-head exchangers, matching the later 26-unit case;
- the research authors and measurement-aided methodology are continuous across the publications.

What remains unproven is the exact temporal intersection between the 2018 two-window, five-year E05/E09/E25 records and the undisclosed three-year all-26-exchanger data period used in 2021/2023. The correct classification is **same high-confidence plant/network family; potentially overlapping or complementary measurement windows; exact row-level overlap unresolved**. It is not justified to count the 2018 paper as a clearly independent refinery network, nor to claim that all 2018 observations are identical to the 2021/2023 dataset.

## 4. 2022 26-exchanger cleaning-schedule case: model evidence, not a new historian

**Citation:** Markowski, M., Trzcinski, P., & Markowska, D. (2022). “The Non-Random Method of Cleaning Schedule Optimization for Heat Exchangers in a HEN.” *Chemical Engineering Transactions*, 94, 1243–1248. DOI: https://doi.org/10.3303/CET2294207.  
**Full text:** https://www.cetjournal.it/cet/22/94/207.pdf

The paper presents a CDU heat-exchanger network with 26 numbered exchangers and crude throughput of 800 t/h (approximately 222.2 kg/s). It describes Ural oil, estimates fluid properties using ASTM D86, assumes a one-year production period, and specifies economic assumptions including USD 10,000 per cleaning action, fuel-oil lower calorific value of 40,000 kJ/kg and fuel-oil price of USD 0.5/kg.

It reports a non-random sensitivity-based schedule with avoided loss of USD 2.33 million/year and 36 cleaning interventions, compared with USD 2.19 million/year and 49 interventions for the Monte Carlo schedule. These values are optimization outputs under the stated model and economic assumptions, not measured post-deployment savings.

Although its 26-unit scale and approximately 220 kg/s throughput resemble the Polish network family, the paper does not establish that its 800 t/h/Ural-oil representation uses the same physical asset, raw tag set or historian period as the 2011/2018/2021/2023 publications. The full text describes a mathematical scheduling example and assumed inputs; it does not establish a newly acquired or independently released historian dataset. Classify it as **model-based 26-exchanger scheduling evidence; possible network-template relation; no new raw historian dataset confirmed**.

## 5. 2025 five-case metaheuristic study: five configurations, not five plants

**Citation:** de Cesaro, J. P. V., Ravagnani, M. A. S. S., Mele, F. D., & Costa, C. B. B. (2025). “Cleaning Schedule Optimization of Heat Exchangers with Fouling on Tube and Shell Sides: A Metaheuristic Approach.” *Energies*, 18(1), 71. DOI: https://doi.org/10.3390/en18010071.

The study develops an integer particle-swarm optimization formulation that includes tube-side and shell-side fouling and tube-side deposit ageing. It evaluates five numerical HEN configurations over a modeled one-year horizon with ten-day operating periods and stated technical/economic assumptions. The article explains that the HEN and its parameters are modelled and that the principal heat-exchanger/model parameters are taken from Lozano-Santamaria and Macchietto (reference 34); Case Study 5 is explicitly adapted from that source and is a four-exchanger subnetwork.

The publisher identifies:
- Supplementary File S1: programming logic and implementation details;
- Supplementary File S2: the most relevant variable values for each case study;
- further information available from the authors.

These materials improve model reproducibility but are not described as raw refinery historian records. The five cases are different model configurations/benchmark arrangements, not five independently instrumented refineries or five new field datasets. Do not count them as industrial raw-data acquisitions.

## 6. Reconciled lineage table

| Publication | Physical scope / record basis | Data type | Lineage determination | Count as independent raw refinery dataset? |
|---|---|---|---|---|
| Markowski & Trafczynski (2011) | Polish CDU; 220 kg/s; about 150 MW; 26 floating-head shell-and-tube HXs; E-01…E-26 | Industrial process-data methodology and network model | Early anchor for the likely same network | No new public raw file established |
| Trafczynski et al. (2018) | Same strong network fingerprint; E05/E09/E25; five years in two periods, 2006–2011 | Real plant records for three selected exchangers; derived Rf/wall T/velocity/shear | Same high-confidence network family; precise time overlap unresolved | No separate refinery family established |
| Trafczynski et al. (2021) | 220 kg/s CDU; 26 multi-pass floating-head HXs; three years | Real historian/process data; inferred Rf; simulated cleaning scenarios | One three-year 26-HX dataset family | Yes, one family; raw file not acquired |
| Trafczynski et al. (2023) | Same 26-HX network and same three-year measurement basis | Reuse/extension of the 2021 measurement family; optimized schedules | Same dataset as 2021, not independent | No additional dataset |
| Markowski et al. (2022) | 26-HX CDU model; 800 t/h Ural crude; assumed one-year/economic parameters | Model-based cleaning optimization | Possible shared network template; same raw records not shown | No |
| de Cesaro et al. (2025) | Five modeled HEN configurations; one-year horizon; ten-day periods | Simulation/optimization benchmark | Parameters and subnetwork cases trace to prior modeling literature | No |

## 7. Correct dataset-count interpretation

Use three separate counts in all reports:

1. **Publication count:** six publications listed above.
2. **High-confidence physical network families:** one Polish CDU/HEN family across the 2011/2018/2021/2023 evidence, with the 2022 case kept as a possible model representation of a similar or related network pending explicit asset confirmation.
3. **Independently confirmed historian-data families within these publications:** one three-year, 26-exchanger family directly reused by the 2021 and 2023 articles. The 2018 five-year records are additional measurement evidence from the same high-confidence network family, with exact overlap and independent acquisition boundaries unresolved. They should not be counted as a clearly separate refinery dataset.

This count does not mean the underlying measurement observations are all identical. It means that multiple papers cannot be converted into independent industrial samples without verifying asset identity, raw source files and date coverage.

## 8. Data acquisition and reproducibility checklist

The following information is still not publicly confirmed for the Polish CDU family:

- raw historian export or anonymized row-level files;
- complete start/end timestamps for the 2021/2023 three-year period;
- exact intersection of this period with the 2018 windows;
- sampling cadence, row counts, time-zone convention and timestamp precision;
- complete tag names and mapping of streams to E-01…E-26;
- units and engineering ranges for every tag;
- instrument accuracy, calibration, replacement and bad-quality flags;
- missing-data, gross-error filtering, reconciliation and averaging rules with exact parameters;
- exchanger geometry/design revisions and flow arrangement for all 26 units;
- crude blend assays and their time-validity intervals;
- observed cleaning and overhaul work orders, including equipment, start/end time, method and scope;
- raw-data access, citation, reuse and redistribution conditions;
- source-file checksum and immutable acquisition manifest.

### Essential author clarification

A request to the corresponding authors should ask whether the 2018 five-year E05/E09/E25 records and the 2021/2023 three-year all-26 record are derived from the same refinery and historian archive; whether the three-year archive is a subset, later period or differently filtered extract; and whether a crosswalk of asset IDs and date coverage can be provided. It should separately request the original 26-exchanger record, tag dictionary, preprocessing/reconciliation code, cleaning logs and permitted data-use terms.

No author has been contacted by this audit. No raw plant CSV has been downloaded or committed. No values have been reconstructed from plotted figures and labelled as raw observations.

## 9. Sources

- Markowski & Trafczyński (2011), repository record: https://repo.pw.edu.pl/info/article/WUT291647/
- Markowski & Trafczyński (2011), full text: https://repo.pw.edu.pl/docstore/download/WUT291646/PDT2011_Markowski_Trafczynski.pdf
- Trafczynski, Markowski & Urbaniec (2018), DOI: https://doi.org/10.3303/CET1870321
- Trafczynski et al. (2021), DOI: https://doi.org/10.1016/j.applthermaleng.2020.116103
- Trafczynski, Markowski & Urbaniec (2023), DOI: https://doi.org/10.1016/j.rser.2022.113072
- Markowski, Trzcinski & Markowska (2022), DOI: https://doi.org/10.3303/CET2294207
- de Cesaro et al. (2025), DOI: https://doi.org/10.3390/en18010071
- Lozano-Santamaria & Macchietto (2020), cited source for the 2025 case-study parameters: https://doi.org/10.3390/pr8121623

## 10. Audit status

**Completed in this pass:** primary-source review of the 2011 network publication, full-text review of the 2018 five-year record, cross-check against the 2021/2023 three-year 26-exchanger family, full-text review of the 2022 26-exchanger scheduling example, and review of the 2025 model/supplementary-data statement.

**Unresolved by public evidence:** raw historian acquisition, exact row-level overlap and date mapping, complete tag dictionary and reuse permission. These are acquisition/provenance dependencies, not gaps that can be responsibly filled by synthetic data or figure digitization.
