# Japan — four-refinery industrial fouling data audit (Kansha et al., 2022)

**Audit date:** 2026-12-17  
**Primary source:** Kansha, Y., Horikoshi, S., Kiyomoto, H., Kato, S., & Mei, X. (2022). “Fouling Management in Crude Oil Heat Exchangers using Plant Data.” *Chemical Engineering Transactions*, 94, 937–942. DOI: https://doi.org/10.3303/CET2294156.  
**Full text:** https://www.cetjournal.it/cet/22/94/156.pdf

## 1. Executive conclusion

This paper reports actual online operating data obtained from **four Japanese oil companies** and **four refinery plants identified as A, B, C and D**. It evaluates shell-and-tube crude-oil heat exchangers, focusing on the final/high-temperature exchangers immediately before the furnace in each refinery's crude-distillation HEN.

The publication's Table 1 enumerates **31 data sets / operating records in aggregate**:
- Refinery A: 14
- Refinery B: 12
- Refinery C: 3
- Refinery D: 2

These 31 values are the paper's counts of data sets, not row counts, not counts of individual exchangers, and not an openly released raw-time-series count. The source does not publish per-series timestamp ranges, sampling intervals, row counts, tag names, complete asset IDs or raw data files. Therefore the exact meaning of a "data set" is understood as a separate operating/cleaning record or cycle in the authors' analysis, but the article does not provide the row-level manifest needed to prove that all 31 are complete, non-overlapping historian series.

The work proposes a simple linear relation between thermal fouling resistance and cumulative processed crude volume since cleaning, then predicts the volume at which a fouling-resistance threshold will be reached. It explicitly notes that the four refineries have different processes and crude feeds, so one common fouling model cannot be used unchanged for all four sites.

This is strong multi-refinery industrial evidence, but it does not provide enough raw data and metadata for independent model reproduction.

## 2. Source verification and industrial provenance

The article identifies four data-contributing companies:
1. Cosmo Oil Co., Ltd.
2. ENEOS Corporation
3. Idemitsu Kosan Co., Ltd.
4. Taiyo Oil Company, Limited.

The paper identifies four refinery plants in Japan as A, B, C and D. All targeted exchangers are shell-and-tube type. The article does not reveal the actual refinery names or specific exchanger tags, and it does not provide a one-to-one mapping between anonymized refinery labels and company names. Do not infer this mapping.

The authors state that the analysis targets the last heat exchanger in each crude-oil distillation heat-exchanger network, immediately before the furnace, because crude-oil fouling is normally more severe at higher temperatures. This is a deliberately selected high-temperature subset, not a census of every exchanger in each refinery.

## 3. Dataset inventory — Table 1

| Anonymized refinery | Reported number of data sets | Reported negative-correlation magnitude range between U and cumulative processed flow | Maximum crude-oil temperature |
|---|---:|---:|---:|
| A | 14 | 0.776–0.953 | 565 K |
| B | 12 | 0.692–0.950 | 562 K |
| C | 3 | 0.723–0.848 | 533 K |
| D | 2 | 0.856–0.903 | 515 K |
| **Total** | **31** | — | — |

The source table heading says “negative value of correlation coefficients,” while values are printed as positive magnitudes; the interpretation in the text is a negative relationship between overall heat-transfer coefficient U and cumulative processed flow since the previous cleaning. Preserve the paper's magnitudes and indicate the negative sign in the normalized data dictionary.

The source does not state for the 31 data sets:
- exact start/end timestamps;
- time sampling or aggregation interval;
- number of observations per series;
- exact number of cleaning cycles versus distinct process trains;
- whether any records overlap;
- per-series missing data or quality flags;
- source historian tags or instrument details.

Consequently, 31 is the number of source-reported cases/series in Table 1, not a verified count of 31 independent files or 31 statistically independent plants.

## 4. Measurements and derived quantities

The paper names actual refinery HEN data such as:
- exchanger inlet and outlet temperatures;
- flow rates;
- total processed crude volume since the previous cleaning;
- overall heat-transfer coefficient U, calculated from process duty, heat-transfer area and log-mean temperature difference;
- fouling resistance Rf derived from U and a clean reference coefficient.

The article does not provide a comprehensive signal-by-signal feature dictionary, exact tag mapping, all units for raw historian tags, pressure-drop variables, crude assay columns, sensor accuracy or calibration status. The explicitly identified cumulative processed-flow quantity is Psum, in m³, accumulated since the previous cleaning.

### 4.1 Overall heat-transfer coefficient

The paper calculates:

U = Q / (A × ΔTlm)

where:
- Q is heat-transfer rate (W);
- A is heat-transfer area (m²);
- ΔTlm is log-mean temperature difference (K).

Thus U is a derived thermal quantity, not a direct sensor channel.

### 4.2 Fouling-resistance construction

The conventional resistance increment is:

Rf = 1/U − 1/U0

where U0 is the cleaned overall heat-transfer coefficient during the induction period.

The authors note that induction periods are difficult to identify because they vary with cleaning method and crude properties. They therefore introduce a modified working approximation:

Rf ≈ 1/U

This removes the need to identify U0 for the linear processed-volume model, but it changes the physical interpretation and baseline. This approximation must not be silently merged with the conventional positive fouling-resistance definition used by other papers.

The study's Rf is calculated from thermal measurements and exchanger design information. It is not a direct sensor measurement of deposit mass, deposit thickness or a separately measured fouling resistance.

## 5. Proposed linear model and online cleaning-timing procedure

The authors observe that U generally decreases as total processed flow since cleaning increases. For the developing fouling period, the proposed empirical model is:

Rf = a × Psum + b

where:
- Psum is cumulative processed crude volume since cleaning (m³);
- a is the regression slope;
- b is the intercept.

A cleaning threshold Rf,max is set. The cumulative processed volume at which the model reaches this threshold is estimated as:

Psum,max = (Rf,max − b) / a

The online workflow is:
1. Obtain current plant data, calculate Rf and cumulative processed volume Psum.
2. Fit a from the historical data. Set b according to one of two options.
3. Set the cleaning threshold Rf,max.
4. Estimate Psum,max, the predicted cumulative volume before cleaning is needed.
5. Update with new online data and repeat.

### 5.1 Two intercept options

**Option 1 — fixed clean baseline**
- Set b = 1/U0.
- This is consistent with the conventional definition when U0 is known and stable.
- The authors warn that a long/uncertain induction period can make the initial Rf/U0 estimate an outlier and shift the predicted cleaning date later than the actual event.

**Option 2 — adaptive minimum**
- Update b as the minimum observed Rf value in the data sequence.
- This attempts to reduce sensitivity to the uncertain induction-period length and the initial clean baseline.
- This improved cleaning timing in most of the seven tested threshold-crossing cases from refinery A, but it can still fail when Rf suddenly decreases during operation.

Option 2 is not a physical redefinition of a truly clean exchanger; it is an empirical baseline update. It should therefore be treated as an adaptive reference that can be affected by changing operating conditions, sensor faults or non-monotonic Rf estimates.

## 6. Cleaning threshold and validation results

For the case study, the authors set:

Rf,max = 0.01 m² h K kcal⁻¹

which they convert to approximately 8.6 m² s K kJ⁻¹ (equivalent to about 8.6 × 10⁻³ m² K W⁻¹).

Validation is performed only on refinery A's 14 data sets. Of those, seven data sets have Rf exceeding the selected threshold and are included in the cleaning-timing error distribution.

### 6.1 Table 2 — error distribution over seven selected data sets

| Model option | Number within ±5% | Number in ±10% bin | Number in ±20% bin | Number in ±30% bin | Other |
|---|---:|---:|---:|---:|---:|
| Option 1 | 2 | 1 | 0 | 3 | 1 |
| Option 2 | 3 | 3 | 0 | 1 | 0 |

The article's prose says:
- Option 1: three predictions had less than ±10% error; the other four had errors larger than ±20%.
- Option 2: six predictions had less than ±10% error; one case had error larger than ±20%.

This is consistent with Table 2 when the ±5 and ±10 bins are combined. Do not interpret each column as an additional independent case; the counts in each row sum to seven.

### 6.2 Known failure case

The authors describe one record in which Rf initially increases with processed flow but then suddenly decreases during processing. This non-monotonic event causes a large cleaning-time prediction error for Option 2; Option 1 also has a large error in that data set.

The source does not identify the cause of the sudden decrease. It must not be labelled as cleaning, an instrument reset or an operating change without external evidence. It is a documented failure mode requiring event metadata and sensor/operating-condition checks.

### 6.3 Validation scope

The validation does **not** show that one fitted model generalizes across all four refineries. The paper explicitly says the sites have different process configurations and crude types and that the same fouling models cannot be applied unchanged. The reported quantitative threshold-crossing validation is limited to seven eligible series from refinery A. The other refineries mainly contribute to the cross-case correlation analysis.

No external held-out refinery, forward-time benchmark, confidence interval, uncertainty analysis or comparison with an independent deposit/inspection label is reported in the article.

## 7. Data-quality, leakage and physical-validity audit

| Issue | What is established | Consequence for reuse |
|---|---|---|
| Actual industrial provenance | Four named Japanese companies supplied historical plant data | High field relevance |
| Scope | Last / hottest exchangers before furnace | Sampling is deliberately biased toward severe fouling locations |
| Case count | 31 data sets across four anonymized refineries | Not 31 row-level datasets or 31 independent sites |
| Sampling cadence | Not disclosed | Cannot reproduce temporal resolution or horizons |
| Row counts | Not disclosed | Do not invent volume of observations |
| Signal dictionary | Temperatures, flows and derived U/Psum are described generally | Exact variable schema remains unavailable |
| Baseline U0 | Difficult to define during induction period | Rf definitions differ between options and other sources |
| Outliers | IQR filtering used | Thresholds and excluded row IDs are not supplied |
| Cleaning history | Psum is measured since previous cleaning and used to predict next cleaning | Exact event timestamps, method and side scope are not provided |
| Validation | Seven threshold-crossing cases from refinery A | No cross-refinery external validation |
| Model universality | Authors say sites/processes/crudes differ | Use site-specific calibration, not one universal coefficient |
| Sudden Rf drop | Observed in a case; cause not identified | Event-aware fault and process-change analysis required |
| Pressure drop | Not established as an input or validation outcome | No independent hydraulic fouling assessment |
| Raw data access | Historical data acknowledged, but row-level files not published | Author/company permission required |

### 7.1 Specific target-leakage risks to guard against

For any future reproduction, Psum is a natural predictor for forecasting Rf, but the same cleaning-event information used to reset Psum must be available at prediction time. Do not use future cleaning dates, future processed volume, or post-cleaning measurements when estimating the current state.

If the cleaning threshold or b is estimated using the full series, the test segment will leak future information into the model. Fit the slope, intercept, thresholds and any outlier filter using training data only, then evaluate on later time blocks.

### 7.2 Unit and definition controls

The source uses Rf in m² h K kcal⁻¹ and also prints the converted value in m² s K kJ⁻¹. A normalized dataset should store:
- source value and source unit;
- normalized SI value and unit;
- the exact definition used (1/U − 1/U0 versus 1/U);
- U0 source, date and method where relevant;
- option number for the fitted intercept.

Do not mix the conventional and modified Rf definitions in a common training target without a conversion and baseline audit.

## 8. Independent-data-family classification

This paper is a separate, multi-company / multi-refinery industrial evidence family. It must not be merged with:
- the Polish 26-exchanger CDU family (Markowski/Trafczynski);
- the Tehran refinery DCS record (Kashani et al., 2012);
- the Malaysian one-exchanger dataset (Radhakrishnan et al., 2007);
- the INA/MOL Rijeka studies (Ujević Andrijić and colleagues).

The four refinery labels A–D are sites in one publication and the reported 31 cases are their within-site data sets. Without company-to-refinery mapping, timestamps and raw files, they should be treated as **four distinct refinery-site case groups in one source package**, not as 31 fully independent plant datasets.

## 9. Research use

The most useful methodological contributions are:
1. Cumulative throughput since cleaning as an operating-time surrogate, potentially more meaningful than calendar time where throughput varies.
2. A linear Rf-versus-processed-volume trend as a transparent baseline for near-term cleaning prediction.
3. Explicit handling of induction-period uncertainty and alternative baseline estimation.
4. Site-specific calibration due to process and crude differences.
5. A warning that non-monotonic changes in calculated Rf can cause cleaning-time forecast failure.

For the independent refinery-fouling research workflow, reproduce the linear baseline before training higher-capacity ML models. Compare calendar-time, cumulative-volume and thermal/hydraulic state predictors; enforce strictly chronological testing; estimate parameters only on training history; and flag sudden Rf drops for sensor, process and maintenance review.

## 10. Author/company data request

A useful data request should ask the authors or member companies for:
- anonymized row-level data for the 31 cases;
- company-to-refinery A/B/C/D mapping, if disclosure is permitted;
- exchanger IDs and process position for each record;
- timestamp ranges, cadence, row counts and time zone;
- inlet/outlet temperature and flow tags, units, quality flags and calibrations;
- exchanger area and clean/design U0 source;
- crude blend/property mapping and process configuration per site;
- exact cleaning dates, cleaning method, side treated and post-cleaning performance;
- IQR outlier thresholds and removed-row IDs;
- exact fitted a, b and threshold values for each case;
- any records where Rf decreased unexpectedly and whether this corresponds to operating or maintenance events;
- permission to use the data for research and publish derived results.

No author or company has been contacted by this audit. No raw plant data have been downloaded or committed.

## 11. Bibliography and status

- Kansha et al. (2022), DOI: https://doi.org/10.3303/CET2294156
- Publisher full text: https://www.cetjournal.it/cet/22/94/156.pdf

**Completed:** full six-page article review; four-company/four-refinery provenance; 31-case inventory; Table 1 correlation ranges and temperatures; U and Rf equations; two intercept options; cleaning threshold; all seven-case Table 2 error counts; non-monotonic failure case; and limitations.

**Open:** raw record acquisition, exact observation counts and cadence, date ranges, tag dictionary, company/site mapping, cleaning work orders, IQR row exclusions, coefficient-level reproduction and reuse permission.


## 12. Cross-publication lineage update (2026-12-17)

A related paper by the same author group was identified:
- Mei, X.; Kiyomoto, H.; Kato, S.; Kansha, Y. (2023), “Data-Driven Soft Sensor for Crude Oil Fouling Monitoring in Heat Exchanger Networks,” *IEEE Sensors Journal*, 23(21), 26336–26346, DOI 10.1109/JSEN.2023.3317936.
- The University of Tokyo Kansha Laboratory publication list confirms the 2023 paper and its author group: https://park.itc.u-tokyo.ac.jp/ykansha/index4.htm.
- An earlier 2022 SSRN manuscript by the same group, “Data-Driven Model of Crude Oil Fouling in Heat Exchanger Networks and its Application to Cleaning Schedule Optimization,” is also publicly indexed: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4278671.

**Lineage decision:** these works belong to the same research-group / Japanese crude-oil HEN fouling research family and may share underlying industrial data or model development. Public metadata/abstracts do not establish that the 2023 paper reuses all 31 cases in the 2022 CET paper, nor do they identify matching site labels, asset tags, dates or row-level records. Keep them cross-referenced as related publications; do not count them as a second independent Japanese multi-refinery dataset or merge records until a direct dataset crosswalk is available.

## 13. Equation, units and model-use controls

The primary article explicitly distinguishes:
- conventional fouling resistance: (R_f=1/U-1/U_0);
- its modified approximation: (R_fcong1/U);
- the linear processed-volume model: (R_f=aP_{sum}+b);
- predicted threshold volume: (P_{sum,max}=(R_{f,max}-b)/a).

The article's printed threshold (0.01 mathrm{m^2,h,K,kcal^{-1}}) corresponds to approximately (8.60	imes10^{-3} mathrm{m^2,K,W^{-1}}). Keep the original value/unit and normalized SI value/unit in separate fields. A fitted intercept from Option 2 (minimum observed (R_f)) is an adaptive empirical baseline, not a directly observed clean-state (U_0).

The 2022 article says IQR screening was applied before correlation analysis, but the IQR multiplier, excluded observations and retained sample counts are not reported in a reproducible row-level form. This prevents independent reproduction of the correlation ranges from the public article alone.

**Updated acceptance:** source-evidence review remains closed; row-level acquisition, independent coefficient reproduction, IQR sensitivity, time-forward validation, cross-site generalization and reuse permission remain open.
