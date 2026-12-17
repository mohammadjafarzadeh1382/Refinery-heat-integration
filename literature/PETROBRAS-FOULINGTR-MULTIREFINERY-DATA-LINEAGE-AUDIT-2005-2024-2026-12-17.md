# Petrobras FoulingTR — Brazilian refinery data, multiple site applications and publication lineage (2005–2024)

**Audit date:** 2026-12-17  
**Purpose:** Reconcile the 2007 FoulingTR system paper, two 2011 publications, and the 2024 18-year deployment review. Separate distinct refinery cases, reused software, individual exchanger series and model outputs so publications are not miscounted as independent datasets.

## 1. Executive conclusion

The reviewed sources document a real-time refinery preheat-train monitoring system developed at Petrobras CENPES and integrated with:
- PI System process historian data (temperatures, flow rates and pressures);
- Petrobras Petrox steady-state process simulation;
- HTRI Xist heat-exchanger rating;
- calculation of clean and operating heat-transfer performance and derived fouling resistance;
- parameter estimation and dynamic fouling models through HEATMODEL/FoulingTR.

The source lineage reveals **several related but distinct evidence levels**:

1. **2007 system deployment paper:** FoulingTR was being implemented at the largest Petrobras refinery (reported total throughput 360,000 bpd) in a 25-exchanger preheat train. It is a software/plant-implementation paper, not a row-level dataset release.
2. **2011 parameter-estimation paper:** one exchanger downstream of the desalter at a 360,000-bpd refinery is analyzed, with two separated operating periods: 378 points over 604 days for parameter estimation and 77 points over 245 days for prediction. The plant throughput, team and FoulingTR lineage make it a high-confidence candidate for the same large-refinery deployment described in 2007, but no exchanger-tag crosswalk is published. Count these as one likely plant/software family unless the authors confirm otherwise.
3. **2011 environmental/economic paper:** three other anonymized Brazilian refinery preheat trains are analyzed, with total refinery throughputs 190,000, 105,000 and 308,000 bpd and time-series horizons of 2,076, 1,250 and 1,574 days, respectively. It reports aggregate clean-vs-dirty heat-load comparisons, not individual exchanger row-level historian files. The paper says FoulingTR was installed in four Brazilian refineries. The plant labels and mapping to the 360,000-bpd 2007/2011 case are not published; do not merge these three cases with the 360,000-bpd dataset or count a fourth site without a clear identity crosswalk.
4. **2024 18-year Petrobras review:** reports that FoulingTR had been used for 18 years and implemented on more than 20 distillation units. This is evidence of system deployment and operational maturity, not 20 independently available or separately sampled datasets. The review cites the 2007 paper and describes the same FoulingTR lineage.

The strongest explicitly quantified single-exchanger record in this source family is the 2011 HEATMODEL case: **455 reported time-series points** (378 estimation + 77 prediction) over two separate periods and one exchanger. The paper does not disclose the sampling cadence or timestamp-level raw export. The 2011 multi-refinery environmental study adds three long-duration plant/trains but does not state observation counts or sample cadence.

**Disposition:** high-value real industrial evidence and a data-access lead; not a public downloadable benchmark. Treat the 2007 and 2011 single-HX publications as a likely shared 360,000-bpd FoulingTR family, the three 2011 environmental refinery series as separate anonymized cases pending site mapping, and the 2024 review as a deployment summary, not a new dataset.

## 2. Source lineage

### 2.1 Liporace & Oliveira (2007): FoulingTR implementation

**Citation:** Liporace, F. S., & Oliveira, S. G. (2007). “Real Time Fouling Diagnosis and Heat Exchanger Performance.” *Heat Transfer Engineering*, 28(3), 193–201. DOI: https://doi.org/10.1080/01457630601064595.  
**Publisher page:** https://www.tandfonline.com/doi/full/10.1080/01457630601064595

The article describes an online exchanger-performance system based on rigorous simulation to estimate operational and clean overall heat-transfer coefficients. A real-time comparison is used to assess the current exchanger and preheat-train performance. The source identifies the largest Petrobras refinery as a **360,000-bpd** site and states that FoulingTR was being implemented on a **25-exchanger crude preheat train**.

The paper's important modeling distinction is that clean-condition simulation explicitly considers crude vaporization after the desalter and changes in crude/product composition as the CDU operating run changes. This is more rigorous than comparing an operating U directly to a single fixed design U.

The 2007 source is primarily a system/implementation description; it does not provide the raw historian CSV, exact sampling interval, row count, tag list or cleaning work-order chronology for the 25 exchangers.

### 2.2 Costa et al. (2011a): parameter estimation on one exchanger

**Citation:** Costa, A. L. H., Tavares, V. B. G., Borges, J. L., Queiroz, E. M., Pessoa, F. L. P., Liporace, F. S., & Oliveira, S. G. (2011). “Parameter Estimation of Fouling Models in Crude Preheat Trains.” *Proceedings of the International Conference on Heat Exchanger Fouling and Cleaning 2011* (peer-reviewed), pp. 39–45.  
**PDF:** https://heatexchanger-fouling.com/wp-content/uploads/2021/09/6_Costa_Modeling_F.pdf

The paper says HEATMODEL is a plugin of Petrobras FoulingTR. FoulingTR acquires live operational data—flow rates, pressures and temperatures—from crude preheat trains through the OSIsoft PI System. It uses Petrox, the Petrobras steady-state process simulator, and Xist from HTRI for exchanger calculations. It was reported as installed in four Brazilian refineries at that time.

The investigated plant:
- total refinery throughput: **360,000 bpd**;
- two crude-distillation units;
- the larger CDU: **200,000 bpd**;
- preheat train: five branches (three upstream of desalter, two downstream);
- detailed time series: **one exchanger downstream of the desalter**;
- crude basis: Campos crude, API 19.6, asphaltenes 2.9 wt%.

The exchanger design table reports two tube passes, 1,520 tubes, tube outer diameter 19.05 mm and inner diameter 14.85 mm. The reported crude properties are density 819 kg/m³, heat capacity 2,378 J/kg K, dynamic viscosity 1.27×10⁻³ Pa·s and thermal conductivity 0.10 W/m K.

#### 2.2.1 Time-series inventory

| Purpose | Calendar interval reported | Duration | Number of points |
|---|---|---:|---:|
| Parameter estimation | April 2005–December 2006, before a unit shutdown | 604 days | 378 |
| Prediction/evaluation | December 2008–August 2009, after another unit shutdown | 245 days | 77 |
| **Total published point count** | Two non-contiguous periods | **849 days of included periods** | **455** |

The 2006–2008 gap between the two intervals is not part of the stated estimation/prediction durations. The article does not state the sampling cadence; 378/604 and 77/245 should not be converted into a presumed regular interval because data appear to be filtered/feasible operating points. The figure is a time series but the raw timestamps and row-level observations are not provided.

#### 2.2.2 Inputs and derived target

The FoulingTR pipeline uses real-time mass flow rates, pressures and temperatures from PI System; stream composition and physical properties are also required for the process/exchanger simulations.

The paper distinguishes:
- (R_f^{meas}): fouling resistance determined through process data and exchanger performance calculations;
- (R_f^{calc}): fouling resistance calculated by integrating the candidate fouling-rate model.

Thus “measured fouling resistance” is an engineering estimate derived from the plant process data, not a direct instrument measurement of deposit mass or thickness.

The parameter-estimation task minimizes:

[
min sum_i (R_{f,i}^{calc}-R_{f,i}^{meas})^2
]

The dynamic fouling-rate model is integrated with a forward-Euler method. The study compares Ebert–Panchal and variants, including modified Ebert–Panchal, Polley and Nasr–Givi forms. It uses a hybrid Genetic Algorithm followed by Simplex/Nelder–Mead refinement to address multiple local optima and sensitivity to initial parameter guesses.

#### 2.2.3 Reported model quality

The authors report average relative errors for parameter estimation and compare Simplex versus GA-based approaches. Simplex with default literature parameters performs poorly for some models (for example 53.7% for original Ebert–Panchal and 35.8% for Polley), whereas the hybrid GA finds low-error parameter sets across three runs. The selected modified Ebert–Panchal model has a reported average relative error around 7.1% in the GA runs, and the paper shows a close fit of modeled and process-derived Rf over the estimation series.

The paper's average relative error is a parameter-estimation fit metric. It is not a conventional independent forecast MAE/RMSE; the separate 77-point post-shutdown prediction series is the more relevant evaluation period. No cross-refinery or leave-one-exchanger-out validation is reported.

### 2.3 Costa et al. (2011b): three Brazilian refinery preheat trains

**Citation:** Costa, A. L. H., Tavares, V. B. G., Queiroz, E. M., Pessoa, F. L. P., Liporace, F. S., Oliveira, S. G., & Borges, J. L. (2011). “Analysis of the Environmental and Economic Impact of Fouling in Crude Preheat Trains for Petroleum Distillation.” *Proceedings of the International Conference on Heat Exchanger Fouling and Cleaning 2011* (peer-reviewed), pp. 47–49.  
**PDF:** https://heatexchanger-fouling.com/wp-content/uploads/2021/09/7_Costa_Environmental-and-Economic-Impact-of-Fouling_F.pdf

The paper states that FoulingTR was installed for online monitoring in four Brazilian refineries. Its case analysis uses **three anonymized Brazilian refinery crude preheat trains**:

| Article label | Reported refinery throughput | Time-series horizon | Row count/cadence |
|---|---:|---:|---|
| Refinery 1 / A | 190,000 bpd | 2,076 days | Not reported |
| Refinery 2 / B | 105,000 bpd | 1,250 days | Not reported |
| Refinery 3 / C | 308,000 bpd | 1,574 days | Not reported |

The article wording uses numeric labels (1, 2, 3) in the throughput paragraph and letter labels (A, B, C) for the corresponding time-series durations. It is reasonable to pair the rows by order, but the mapping is not supported by an explicit separate crosswalk table; retain the association as reported-order mapping rather than confirmed plant identity.

The data collected contain the total heat load of each preheat train under clean and dirty conditions. FoulingTR's clean condition is simulated with Petrox plus HTRI Xist; dirty performance is evaluated from measured mass flow rates and temperatures. The reported average reduction in absorbed energy versus clean condition is 10.5%, 16.2% and 6.9% across the three refinery cases.

The article does not provide:
- number of exchangers in each of the three trains;
- per-exchanger time series or row counts;
- timestamp-level start/end dates;
- sample cadence or aggregation rules;
- exact PI tag identifiers;
- cleaning work orders or detailed cleaning method;
- raw data exports.

The values are plant-level/whole-train operational evidence and cannot be treated as 3, 5 or 25 individual exchanger-level datasets. Nor should a plotted day axis be converted into a row count.

The 190,000/105,000/308,000 bpd cases are not explicitly matched to the 360,000-bpd refinery described in the Liporace 2007 and Costa 2011a papers. They may represent other FoulingTR installations, but refinery names and cross-paper site mapping are anonymized. Do not merge them with the 360,000-bpd case or assert four additional independent sites without confirmation.

### 2.4 Petrobras 2024: “FoulingTR — An 18y review”

**Citation:** Assis, B. C. G., Costa, L. P. L., Campos, A. B., Oliveira, S. G., & Liporace, F. S. (2024). “FoulingTR – An 18y review of Petrobras’ real time preheat train efficiency monitoring and cleaning.” *Proceedings of the III Brazilian Congress on Process Systems Engineering*, keynote abstract, p. 7 in the proceedings.  
**Proceedings PDF:** https://repositorio.usp.br/directbitstream/3aa83f07-1c33-4c70-8aff-961cd2943575/Proceedings_of_PSE-BR_2024.pdf

The abstract states that Petrobras had evaluated distillation preheat trains for 18 years using FoulingTR, with real-time flow and temperature data and a rigorous real-time digital twin of the preheat train and its exchangers. Reported KPIs include:
- global preheat-train efficiency over time;
- each exchanger's efficiency;
- operational and clean overall heat-transfer coefficients;
- fouling factor Rf;
- potential energy recovery if a specific exchanger is removed for cleaning and returned to service.

The abstract says the system had been implemented on **more than 20 distillation units** and evolved to incorporate dynamic Rf modeling to improve equipment-cleaning selection. This is an important industrial deployment history, but the abstract does not provide per-unit row counts, raw time series, plant labels or a data catalogue. “More than 20 distillation units” is a software deployment footprint; it is not evidence that more than 20 independent public datasets exist.

The 2024 abstract cites the 2007 Liporace & Oliveira paper. It therefore belongs to the same FoulingTR development/application lineage and must not be counted as a new independent data release.

## 3. Reconciled lineage table

| Publication | Site/process scope | Published data scale | Distinctness and counting |
|---|---|---|---|
| Liporace & Oliveira (2007) | Largest Petrobras refinery, 360,000 bpd; 25-HX PHT implementation | No row count/cadence | One system/deployment family; likely same large-refinery program as the 2011 360,000-bpd HEATMODEL case |
| Costa et al. (2011a), HEATMODEL | 360,000-bpd refinery, 200,000-bpd CDU; one post-desalter exchanger | 378 + 77 = 455 points, 604 + 245 operating days | One quantified single-HX time-series family; likely overlaps 2007 implementation at the plant/program level |
| Costa et al. (2011b), environmental | Three anonymized Brazilian refinery trains (190k, 105k, 308k bpd) | Horizons 2,076 / 1,250 / 1,574 days; no row counts | Three separate anonymized train cases within one paper; cross-paper identity vs the 360k site unresolved |
| Assis et al. (2024), 18-year review | Petrobras-wide FoulingTR use; >20 distillation units | No data count or raw rows | Deployment review, not a dataset release; same FoulingTR platform lineage |

### Correct count language

Use the following wording in reports:
- “One explicitly quantified single-exchanger Petrobras time-series case in the 2011 HEATMODEL publication (455 points over two non-contiguous periods).”
- “Three additional anonymized refinery-train cases reported in a separate 2011 environmental-impact publication, with multi-year day horizons but no row counts.”
- “The 2007 and 2024 publications describe the same FoulingTR development/deployment lineage and should not be counted as separate raw datasets.”
- “The 2011 parameter-estimation case is a likely same-site continuation/application of the 2007 360,000-bpd/25-HX deployment, but the exact exchanger tag and raw-record overlap are not established.”
- “The 2024 claim of more than 20 distillation units is a software deployment count, not a count of public or independent row-level datasets.”

## 4. Data and method quality assessment

### Strengths
- Genuine industrial operations data, with a named corporate owner and a clear process-history system.
- Real-time flows, pressures and temperatures from PI System rather than synthetic signals.
- Clean-condition digital-twin simulation accounts for crude vaporization and changing crude/product compositions.
- Dirty-vs-clean comparison produces an operating-condition-aware fouling-resistance estimate.
- One 2011 case publishes two evaluation periods and exact point counts.
- One 2011 multi-refinery study gives multi-year time horizons and plant-level clean/dirty heat-load impact.
- The 2024 review shows industrial deployment across more than 20 distillation units.

### Limitations and cautions
- No raw PI historian export, tag dictionary or complete data-quality flags are provided.
- The 455-point case lacks sampling cadence and exact timestamps.
- The three other refinery cases lack row counts and cadence.
- (R_f^{meas}) is calculated from thermal/process data and simulator outputs; it is not a direct deposit-thickness/mass measurement.
- The clean baseline is simulator-dependent and must account for stream composition, vaporization and operating state.
- The 2011 paper's parameter-estimation fit must not be mistaken for an out-of-time forecast metric.
- The post-shutdown 77-point set is an out-of-period prediction check but does not establish cross-exchanger or cross-refinery generalization.
- No raw cleaning/maintenance event table or independent inspection/deposit samples are supplied.
- The anonymous site labels prevent definitive cross-paper asset-level deduplication.

## 5. Reproducibility / acquisition requirements

An authorized request to Petrobras/CENPES should seek:

1. Timestamped and anonymized PI System extracts for the 25-HX train and the one-HX HEATMODEL case.
2. Timestamped per-exchanger shell/tube inlet/outlet temperatures, flow rates, pressures, pressure drops (if available), and process-quality flags.
3. Exact asset tag crosswalk from the 2007, 2011 and current FoulingTR nomenclature.
4. Clean/reference simulation inputs, Petrox version, Xist/HTRI version, exchanger geometry and design revisions.
5. The precise equations for (U_d), (U_c), (R_f^{meas}), crude vaporization and composition updates.
6. Exact timestamp coverage, polling cadence, row counts, time zone and aggregation/filtering rules for the 455-point time series.
7. For the three anonymized refinery cases: exchanger counts, train topology, source tag dictionary, row count and time granularity.
8. Cleaning and maintenance work orders: dates, exchanger IDs, cleaning method, side treated, downtime and post-cleaning condition.
9. HEATMODEL parameter sets, optimization settings, scripts and exact definition of the reported error metrics.
10. Written academic-use, derivative-publication and redistribution permissions.

No author or Petrobras representative has been contacted by this audit. No raw PI/FoulingTR record has been downloaded or committed.

## 6. Sources

- Liporace & Oliveira (2007), publisher record and DOI: https://doi.org/10.1080/01457630601064595
- Costa et al. (2011a), HEATMODEL parameter-estimation PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/6_Costa_Modeling_F.pdf
- Costa et al. (2011b), environmental/economic impact PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/7_Costa_Environmental-and-Economic-Impact-of-Fouling_F.pdf
- Assis et al. (2024), PSE-BR proceedings PDF: https://repositorio.usp.br/directbitstream/3aa83f07-1c33-4c70-8aff-961cd2943575/Proceedings_of_PSE-BR_2024.pdf

## 7. Audit status

**Completed:** review of the publisher 2007 record; full-text review of both 2011 proceedings papers; 2024 proceedings review; site/asset scope reconciliation; exact 455-point case extraction; 3-refinery series durations/capacities; clean/dirty data lineage; system-deployment versus dataset-count distinction.

**Open:** raw historian acquisition, exact 455 timestamps and cadence, asset-tag identity across 2007/2011, row-level counts/cadence for the three refinery cases, mapping of anonymized site labels, cleaning work orders, and data-use permissions.
