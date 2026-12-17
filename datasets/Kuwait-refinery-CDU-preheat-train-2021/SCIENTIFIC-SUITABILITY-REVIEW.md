# Kuwait refinery CDU HEN / crude preheat train — scientific suitability review

**Review date:** 17 December 2026  
**Primary source:** Alhajri, I. H., Gadalla, M. A., Abdelaziz, O. Y., and Ashour, F. H. (2021), “Retrofit of heat exchanger networks by graphical Pinch Analysis – A case study of a crude oil refinery in Kuwait,” *Case Studies in Thermal Engineering*, 26, 101030.  
**DOI:** https://doi.org/10.1016/j.csite.2021.101030  
**Article:** https://www.sciencedirect.com/science/article/pii/S2214157X21001933  
**Licence:** Creative Commons Attribution 4.0 (CC BY 4.0).  
**Disposition:** ACCEPTED AS A HIGH-VALUE PUBLISHED CDU HEN / RETROFIT CASE WITH EXCHANGER MATCHES, PROCESS TEMPERATURES, HEAT LOADS, CRUDE ASSAY AND RETROFIT ECONOMICS. NOT RAW HISTORIAN; NOT A TIME-SERIES FOULING DATASET.

## 1. Source scope and context

The article presents a real crude distillation unit (CDU) preheat-train case in a Kuwaiti refinery. It reports Kuwaiti crude with API gravity 32 and gives about 170,000 bbl/day as the current processing capacity in the preheat-train description. The article earlier states that the atmospheric unit is estimated to process more than 400,000 bbl/day. The two capacity statements have different wording and no explicit reconciliation; neither is promoted in this repository as a validated throughput field. The article's primary evidence for this dataset is the CDU network structure, stream temperatures and enthalpy changes, existing exchanger details, utility targets and retrofit alternatives.

The article states that eight process hot streams exchange heat with one crude-oil feed stream. The crude is split into two parallel branches/trains. The feed path is represented in Table A3 by four sequential stages: HEN1, HEN2, HEN3 after flash separation, and the fired furnace. These four table rows are **not four independent simultaneous cold streams**. The described process heats crude in HEN1 to 128°C, sends it through a desalter, heats it in HEN2 to 226°C, separates flash vapours in a flash drum, heats the remaining liquid in HEN3 to 265°C and then fires it to 365°C. The article gives a 7.5 wt% vapour fraction at the flash drum.

## 2. Dataset inventory

The canonical folder contains the following structured source transcriptions:

| File | Coverage | Use |
|---|---|---|
| processed/streams.csv | 8 hot process streams + 4 crude-feed stages; Table A3 | Stream temperature intervals and enthalpy; derived interval-average CP |
| processed/exchanger-matches.csv | 19 existing exchangers; Table A2 | Exchanger matches, terminal temperatures, heat loads, areas and train labels |
| processed/crude-assay-tbp.csv | 16 liquid-volume / true-boiling-point pairs; Appendix Table A1 | Crude boiling-range context; original °F retained and °C derived |
| processed/energy-targets.csv | 4 ΔTmin values; Table 1 | Hot/cold utility targets and potential savings |
| processed/retrofit-results.csv | Current case and two retrofit scenarios | Furnace duty, savings, investment and payback summaries |
| processed/limited-retrofit-area-cost.csv | 9 Table 3 entries | Limited-retrofit area changes and row costs |
| processed/extensive-retrofit-area-cost.csv | 15 Table 4 entries | Extensive-retrofit area changes and row costs; repeated equipment rows preserved |

The source reports 19 exchanger equipment records in addition to the air/water coolers and fired heater. The Table A2 rows are transcribed in their original order. Train 1 has 10 listed rows and Train 2 has 9. Two records with suffix c are retained as separate train records where the paper lists them.

## 3. Stream and derived-CP provenance

Table A3 publishes supply temperature, target temperature and enthalpy change in MW, but it does not publish an independent CP column. The paper describes its graphical method as accounting for variable heat-capacity flow using CP = ΔH/ΔT. Accordingly, the repository's CP field is an **interval-average derived quantity**:

`CP_{avg} = |ΔH| / |T_{target} - T_{supply}|`

It must not be described as a directly measured or independently reported mass-flow heat-capacity product. The source Table A3 temperatures and enthalpies remain unchanged.

A re-audit found two errors in previously stored derived fields:

| Stream | Previously stored CP (MW/K) | Corrected CP (MW/K) | Relative difference from prior value |
|---|---:|---:|---:|
| H8 — Light gas oil | 0.12810 | 0.12795 | 0.115819% |
| C1-HEN1 — Crude feed | 0.57921 | 0.58020 | 0.170290% |

All other previous values agree with the recalculation at the stored five-decimal precision. The previous values and the old-to-new arithmetic are preserved in validation/derived-cp-reconciliation.csv. Corrected canonical values are in processed/streams.csv.

## 4. Independent structural and arithmetic checks

The reproducible validation scripts check:
- 12 Table A3 rows, their order, side, stage, source values and provenance;
- all 19 Table A2 exchanger identifiers, areas, terminal temperatures, loads and train assignments;
- all four Table 1 ΔTmin / hot utility / cold utility / savings rows;
- all three retrofit summary rows;
- all 16 Appendix Table A1 crude assay points and °F-to-°C conversion;
- the derived CP recalculation and the old-to-new correction audit;
- the detailed area/cost entries in Tables 3 and 4.

The eight hot process streams in Table A3 sum to 236.23 MW. The crude preheat requirement in HEN1-HEN3 is 160.61 MW (58.60+75.07+26.94), excluding the fired furnace. Section 3.1 reports total current cooling duty of 75.50 MW. The aggregate reconciliation 236.23−160.61−75.50 leaves 0.12 MW (0.0508% of the hot sum). This is a near-closure arithmetic check across published aggregate boundaries, subject to source rounding; it is not independent measurement or uncertainty validation.

The 19 Table A2 exchanger heat loads sum to 158.61 MW and the listed exchanger areas sum to 8,446 m². The Table A2 sum is 2.00 MW lower than the Table A3 HEN1-HEN3 crude preheat demand (160.61 MW). This cross-table difference remains unresolved; do not correct either source table to force closure. The four crude-feed rows including furnace sum to 253.67 MW and should not be directly compared with the recovered hot-process heat without separating the external furnace duty.

## 5. Pinch-crossing bottlenecks and cooler inventory

Table 2 identifies six pinch-related bottlenecks: E1 (5.45 MW, all across pinch), E2 (6.34 MW, almost all), E3 (1.81 MW, part), C1 air cooler (3.24 MW, part), C2 air cooler (21.27 MW, part) and E0 (19.27 MW, part). Table 2 explicitly names E0; the parallel E0c record remains in Table A2 but is not added as a second Table 2 bottleneck.

Section 3.1 reports two water coolers and four air coolers with total cooling duty 75.50 MW. Individual Table 2 duties are known for C1 and C2 only (24.51 MW combined). The remaining C3-C6 cooling duty is preserved as an unallocated 50.99 MW aggregate residual; no individual C3-C6 values are assigned.

## 6. Energy targets

The paper reports the following targets:

| ΔTmin (°C) | Hot utility target (MW) | Cold utility target (MW) | Potential hot-utility savings |
|---:|---:|---:|---:|
| 12.5 | 68.07 | 50.66 | 26.8% |
| 20 | 75.41 | 58.00 | 19.0% |
| 25 | 78.98 | 61.57 | 15.1% |
| 30 | 81.87 | 64.45 | 12.0% |

At the existing ΔTmin of 12.5°C, the paper gives hot and cold pinch temperatures of 135.8°C and 123.3°C. The baseline fired-heater duty is 93 MW and total cooling duties are 75.5 MW.

## 7. Retrofit scenarios

### Limited-modification case

The paper relocates exchanger E1 between E4 and E6 and installs one new exchanger in Train 1. The new exchanger recovers part of the C2 cooler load (6.15 MW) to heat crude leaving E3 from 102°C to the cold pinch at 123.3°C. The modified network raises the crude temperature before the furnace to 272°C in Train 1; the balanced temperature between two trains is reported as 269°C. Furnace duty falls from 93 to 89 MW (4 MW saving). Annual operating-cost savings are USD 783,360, total capital is USD 443,763 and payback is 0.57 years. The new exchanger area is 1,236 m² and its stated capital cost is USD 261,383.

Table 3 row-cost entries sum exactly to the stated USD 443,763 total. However, the printed additional-area figures for E1 (75 m²) and E4 (743 m²) each exceed the simple subtraction of the displayed rounded new and existing areas by 1 m². The source entries remain unchanged and the two discrepancies are listed in validation/RETROFIT-COST-RECONCILIATION.md.

### Extensive-modification case

The paper considers both trains, splitting the Train 2 crude stream into the stated 40% and 10% fractions, adding New 1, New 2, E1+ and E1++, and relocating E1 between E5 and E6. New 1 and New 2 use residue heat below the pinch; the C2 cooler duty is reported to fall to 5.9 MW. The E9 outlet is raised to 275°C compared with 265°C in the current case. Fired-heater saving is 10.38 MW (11.2%), annual operating savings are USD 2,032,819, stated capital cost is USD 1,774,598, and payback is 0.87 years.

**Table 4 cost discrepancy:** the sum of the 15 printed capital-cost rows is USD 1,774,514, which is USD 84 below the USD 1,774,598 total stated in the body text. The repeated E5, E7, E8 and E9 rows are preserved exactly as printed; they are not deduplicated. No row value or headline total is silently altered.

## 8. Crude assay and supplementary material

Appendix Table A1 contains 16 pairs of liquid-volume percent and true-boiling-point temperature in °F. The source Fahrenheit values are retained in processed/crude-assay-tbp.csv and a derived Celsius column is added using (°F − 32) × 5/9. This curve supports crude assay / boiling-range context, but it is not a full compositional assay, mass-flow specification or thermodynamic property package.

The publisher page lists a separate 44 KB supplementary Word document. Its external CDN endpoint was not retrievable in this acquisition pass. No content from that unavailable supplementary file is claimed or inferred. The Appendix A1 crude assay above is directly visible in the published article and is transcribed from it.

## 9. Scientific suitability

**Suitable for:**
- CDU HEN retrofit benchmarking and literature comparison;
- heat-exchanger-network topology and exchanger-match reconstruction;
- Pinch / graphical retrofit algorithm regression;
- energy-target and utility optimisation at the stated ΔTmin values;
- constrained exchanger relocation, area/capital and payback scenario analysis;
- crude-boiling-range context from the 16-point TBP curve.

**Not suitable for:**
- raw historian model training or time-series validation;
- longitudinal fouling, coking or cleaning-event prediction;
- independent measured-CP or independent measured-duty validation;
- a closed refinery-wide energy balance without recovering and reconciling all boundaries;
- detailed exchanger hydraulic / thermal performance models requiring mass flow, fluid properties, U-values, pressure drops, geometry and uncertainty bounds.

The paper provides published plant-case data, not a raw historian dump. Exchanger duties and temperature values are literature-reported values; measurement traceability, timestamp coverage and uncertainty are not supplied in the archived tables.

## 10. Reproducibility

- Stream / target / exchanger / crude assay QA: python datasets/Kuwait-refinery-CDU-preheat-train-2021/validate_kuwait_cdu.py
- Detailed Table 3 / Table 4 area and cost reconciliation: python datasets/Kuwait-refinery-CDU-preheat-train-2021/validate_kuwait_retrofit_costs.py
- GitHub Actions workflow: .github/workflows/validate-kuwait-cdu.yml
- Generated reports: validation/QA-REPORT.md, validation/validation-summary.json and validation/RETROFIT-COST-RECONCILIATION.md.
- Source article CC BY 4.0; retain attribution to Alhajri et al. (2021) and DOI 10.1016/j.csite.2021.101030.

**Final gate:** ACCEPTED AS A HIGH-VALUE PUBLISHED KUWAIT CDU HEN / RETROFIT CASE WITH EXCHANGER MATCHES, CRUDE ASSAY, ENERGY TARGETS AND ECONOMIC SCENARIOS. DERIVED CP VALUES CORRECTED. NOT RAW HISTORIAN; NOT INDEPENDENT MEASURED-DUTY VALIDATION; NOT A LONGITUDINAL FOULING DATASET.
