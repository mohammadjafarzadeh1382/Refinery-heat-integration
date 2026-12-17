# Malaysia refinery 2007 — 996-day plant dataset and adaptive fouling-prediction audit

**Audit date:** 2026-12-17  
**Primary source:** Radhakrishnan, V. R., Ramasamy, M., Zabiri, H., Do Thanh, V., Tahir, N. M., Mukhtar, H., Hamdi, M. R., & Ramli, N. (2007). “Heat exchanger fouling model and preventive maintenance scheduling tool.” *Applied Thermal Engineering*, 27(17–18), 2791–2802. DOI: https://doi.org/10.1016/j.applthermaleng.2007.02.009.  
**Accessible full text:** https://citeseerx.ist.psu.edu/document?doi=731b67c75bd8588504404f42696a77f8692d2374&repid=rep1&type=pdf  
**Alternative full-text rendering:** https://www.academia.edu/7018363/Heat_exchanger_fouling_model_and_preventive_maintenance_scheduling_tool

## 1. Executive conclusion

This is a genuine industrial refinery time-series case, not a laboratory or synthetic benchmark.

- The crude preheat train (CPT) has 11 exchangers with 66.5 MW total rating.
- One principal heat-recovery exchanger was selected for the model.
- The principal Data Set A contains **996 daily-average observations and 44 variables**, recorded from **20 May 2002 to 16 February 2005**.
- The 44 variables comprise 42 candidate predictor variables and two predicted outlet-temperature variables.
- PCA identified 63 outliers, leaving **933 observations** for model development.
- The study separately tests model drift on Data Set B from **17 February to 9 June 2005**; its exact row count is not reported.
- The base neural network predicts shell-side and tube-side outlet temperatures, while thermal efficiency is calculated from the heat-transfer coefficient relative to the clean value. It is not a direct measured deposit-mass or deposit-thickness target.
- The model's randomly assigned 50%/40%/10% training/validation/test split is not a leakage-safe chronological forecast evaluation.
- The later out-of-period performance deterioration is important: the paper links a severe error change to a confirmed change in CDU operation, and its retraining procedure materially improves prediction.

The paper is therefore a high-value independent industrial case for data cleaning, multivariate feature selection, cleaning-event interpretation and model drift. It does not provide an openly downloadable raw CSV or an explicit redistribution licence.

## 2. Plant and exchanger boundary

The study is based on one Malaysian refinery crude preheat train:

| Asset characteristic | Reported value |
|---|---|
| Number of exchangers in full CPT | 11 |
| Total CPT heat-transfer rating | 66.5 MW |
| Exchangers modeled in detail | One principal exchanger |
| Heat duty of selected exchanger | 2,650 kW |
| Heat-transfer area | 186 m² |
| Design clean overall U | 293 W/(m² K) |
| Design fouled overall U | 217 W/(m² K) |
| Shell passes | 1 |
| Tube passes | 6, counterflow |
| Number of tubes | 548 |
| Tube outside diameter | 19.05 mm |
| Tube pitch | 25.4 mm, square |
| Shell-side fluid | Crude oil |
| Tube-side fluid | Low-sulfur waxy residue (LSWR) |
| Shell-side design temperature difference | 9.2 °C |
| Tube-side design temperature difference | 42 °C |

The refinery is identified only as a refinery in Malaysia in the accessible paper; the refinery name and exchanger equipment tag are not disclosed. The one-exchanger dataset must not be conflated with the separate 26-exchanger Polish CDU family or the Tehran 2012 case.

## 3. Data acquisition and full 44-variable inventory

### 3.1 Main Data Set A

The source states that data were collected on a fixed daily-average basis from 20 May 2002 (the turnaround/cleaning date) through 16 February 2005. The reported matrix has **996 observations × 44 variables**.

The article classifies the data as 42 candidate predictors and two predicates/outputs. The inventory below follows the paper's variable names and units.

| No. | Variable | Meaning | Unit |
|---:|---|---|---|
| 1 | ti | Tube-side inlet temperature | °C |
| 2 | Ti | Shell-side inlet temperature | °C |
| 3 | Vs | Shell-side flow rate | m³/h |
| 4 | IVc | Integrated/cumulative shell-side flow | m³/h as reported |
| 5 | VPROD | Tube-side flow rate | m³/h |
| 6 | IVt | Integrated/cumulative tube-side flow | m³/h as reported |
| 7 | IND | Peak efficiency restored after cleaning/turnaround | % |
| 8 | CA | Fraction of crude A in blend | % |
| 9 | CB | Fraction of crude B in blend | % |
| 10 | CC | Fraction of crude C in blend | % |
| 11 | COA | Fraction of condensate A in blend | % |
| 12 | COB | Fraction of condensate B in blend | % |
| 13 | q | Specific gravity at 15 °C | — |
| 14 | Sed | Basic sediment and water | vol % |
| 15 | H2O | Water content | vol % |
| 16 | P | Reid vapor pressure | kPa |
| 17 | TAN | Total acid number | mg KOH/g |
| 18 | Fl | Flash point | °C |
| 19 | Pp | Pour point | °C |
| 20 | S | Total sulfur | wt % |
| 21 | Sl | Salt content | lb/1,000 bbl |
| 22 | N2 | Nitrogen content | ppm |
| 23 | Ash | Ash content | wt % |
| 24 | Wax | Wax content | wt % |
| 25 | μ | Kinematic viscosity at 70 °C | cSt |
| 26 | CF | Characterization factor | — |
| 27 | Cal | Gross calorific value | MJ/kg |
| 28 | Hg | Mercury | ppb |
| 29 | Asp | Asphaltene | wt % |
| 30 | Na | Sodium | ppm |
| 31 | Fe | Iron | ppm |
| 32 | K | Potassium | ppm |
| 33 | Cu | Copper | ppm |
| 34 | Pb | Lead | ppm |
| 35 | Ni | Nickel | ppm |
| 36 | Va | Vanadium | ppm |
| 37 | Ar | Arsenic | ppm |
| 38 | Drop | Asphaltene drop-out | mg/L |
| 39 | Aro | Aromatics | wt % |
| 40 | PN | Saturates (as labelled in source) | wt % |
| 41 | ISO | Iso-octane | mg/L |
| 42 | Fils | Filterable solids | mg/L |
| 43 | To | Shell-side outlet temperature | °C |
| 44 | to | Tube-side outlet temperature | °C |

**Unit caveat:** the source labels the integrated-flow variables IVc and IVt with m³/h, even though “integrated” suggests a cumulative volume. Preserve the source unit in the raw schema and flag it for author clarification; do not silently change it to m³. Likewise, the paper uses non-standard variable capitalization and symbols; retain the raw alias and add a normalized field name separately in a future data dictionary.

### 3.2 Data Set B and the drift test

The neural-network model based on Data Set A was separately evaluated on a later period from **17 February 2005 to 9 June 2005**. The accessible article does not state the exact number of daily-average records in Data Set B.

The paper divides B into:
- B1: 19 February 2005 to 9 April 2005;
- B2: 10 April 2005 to 9 June 2005.

This later-period evidence is valuable because the initial model's performance deteriorates substantially after a process change. The data are not a second refinery or an independent physical asset; they are later observations from the same exchanger/process case.

## 4. Cleaning, fouling history and events

The article contains unusually useful maintenance-history evidence:

1. **20 May 2002 turnaround / mechanical cleaning:** the exchanger begins the historical series at its clean design overall heat-transfer coefficient.
2. **By June 2003:** heat-transfer efficiency had fallen to about 20%.
3. **Hot-melting cleaning:** hot diesel and cleaning chemicals were circulated for several hours. The cleaning did not restore the clean state; maximum recovery reached only around 60%, because only shell-side deposits were treated and some shell-side deposit remained while tube-side fouling persisted.
4. **Following hot-melting:** performance deteriorated again; efficiency reached about 20% within roughly six months.
5. **Further hot-melting operations:** the maximum restored efficiency declined over subsequent events and was approximately 45% by February 2005; the exchanger was then taken out of service for another turnaround.
6. **Later process drift:** during Data Set B, prediction errors rose sharply from 10 April 2005. The refinery confirmed a change in CDU operation.

This history demonstrates why a post-cleaning observation must not automatically be labelled “fully clean.” The peak post-cleaning performance is itself a useful state variable, and cleaning method, side treated and residual deposit matter.

### 4.1 Thermal-efficiency label

The study defines heat-transfer efficiency as:

efficiency = U_dirty / U_clean

The dirty coefficient is calculated using the measured operating log-mean temperature difference and thermal data. This is a derived thermal-performance indicator, not an instrumented fouling resistance or deposit assay. The study also uses efficiency-related information (IND) among predictors, so a reproduction must explicitly check whether target-derived quantities are included in features.

The source's main prediction outputs are tube-side and shell-side outlet temperatures. Fouling is inferred from predicted/observed performance reduction and maintenance history, not supervised against an independent Rf sensor.

## 5. Data preparation and feature-selection method

- The original raw matrix is reported as 996 × 44.
- The variables include operational temperatures and flow rates, integrated/cumulative flow, post-cleaning peak efficiency, blend fractions and crude/condensate properties.
- The authors identify 63 outliers using PCA / Hotelling's T² at 95% confidence, leaving 933 observations for model development.
- PCA is used for detecting outliers and reducing dimensions; PLS is additionally used to examine variable relevance and collinearity.
- Some crude properties are dropped because of correlation/redundancy or insufficient data. The paper explicitly notes insufficient data for filterable solids and asphaltene drop-out during the studied period.
- A normalized min–max transformation is applied.
- The article says that operational signals, flows and peak efficiency are influential and identifies condensate B as an important blend variable.

A future reproduction must retain the 63 excluded observations in an immutable raw layer and create a separate analysis flag; the paper's removal decision must not erase the raw rows.

## 6. Neural-network method and reported results

### 6.1 Initial network

The initial feed-forward ANN has three layers:
- input layer: 25 neurons/selected predictors;
- hidden layer: 15 neurons;
- output layer: 2 outlet temperatures.

The transfer functions are linear at input, log-sigmoid in the hidden layer, and linear at output. The study reports testing different architectures by trial and error.

The model development uses a random allocation of:
- 50% training data;
- 40% validation data;
- 10% test data.

The paper calls this a random process to avoid bias. For time-series forecasting, this is a critical weakness: random splitting can mix nearby timestamps from the same operating trajectory across train/test and overstate future prediction ability. This result should not be treated as a strict out-of-time generalization score.

### 6.2 In-sample-period prediction metrics

| Metric | Tube outlet | Shell outlet |
|---|---:|---:|
| Actual mean | 151.76 °C | 115.62 °C |
| Predicted mean | 153.82 °C | 116.28 °C |
| Actual standard deviation | 13.875 °C | 6.358 °C |
| Predicted standard deviation | 13.649 °C | 6.182 °C |
| RMSE | 2.7030 °C (1.83%) | 1.0652 °C (0.93%) |
| Correlation coefficient | 0.9806 | 0.9858 |
| Correct directional change | 93.55% | 92.47% |

The abstract rounds the correlations to about 0.98 and CDC to greater than 92%. These are outlet-temperature prediction results on the study's split, not a direct fouling-resistance forecast metric.

### 6.3 Out-of-period regime change

The authors report:
- Data Set A: tube RMSE 2.7 °C; shell RMSE 1.06 °C.
- Data Set B: tube RMSE 22.9 °C; shell RMSE 2.9 °C.
- Recurrent model on B: 10.07 °C tube; 2.82 °C shell.
- B1 (19 February–9 April): 2.96 °C tube; 1.56 °C shell.
- B2 (10 April–9 June): 10.97 °C tube; 3.42 °C shell.
- After retraining using truncated A+B data: 3.02 °C tube; 1.12 °C shell; R² 0.95 and 0.98; CDC 85% and 82%.

An ANOVA comparison found that only 6 of 25 predictors remained statistically consistent between B1 and B2; 19 did not. The refinery confirmed a change in CDU operation. This supports a robust research design with drift alarms and retraining criteria, but the original random train/validation/test split still does not replace an untouched future-time test.

## 7. Methodological strengths and limitations

### Strengths

- Industrial data from an operating refinery, not a laboratory rig.
- Daily-average data over approximately 996 days and multiple cleaning/degradation episodes.
- Broad process context: temperatures, flow, crude blending and chemical/physical crude properties.
- One explicitly identified exchanger within an 11-unit CPT.
- A documented maintenance history showing incomplete cleaning resets and residual fouling.
- A separate later data period that exposes model drift and a confirmed CDU process change.
- A retraining strategy that improves performance after regime change.

### Limitations and unresolved items

| Issue | What source establishes | Consequence |
|---|---|---|
| Raw data | 996 × 44 matrix reported, but downloadable CSV not located | Cannot independently rerun the model |
| Data Set B count | Date interval given; exact rows not reported | Do not infer the row count |
| Cadence | Daily average | No within-day transient diagnosis from this source |
| Time split | Random 50/40/10 for A | Not leakage-safe chronological validation |
| Excluded outliers | 63 removed by PCA; 933 retained | Need raw-plus-flagged representation and inspect excluded events |
| Cleaning quality | Shell-only hot melting did not restore clean-state performance | Cleaning reset must be partial and side-specific |
| Target | Outlet temperatures and derived efficiency | No direct deposit mass/thickness or independent Rf label |
| Pressure drop | Not among the 44 reported variables | No hydraulic fouling validation from this dataset |
| Drift | Major error rise after 10 April 2005; CDU change confirmed | Retraining / regime detection is essential |
| Asset identity | Refinery and tag are anonymized | No exact linkage to other refinery network studies |
| Reuse | No redistribution licence found | Request access/permission before acquiring or republishing records |

## 8. Dataset-lineage classification

| Evidence item | Relationship | Count treatment |
|---|---|---|
| Malaysia 2007 Data Set A | One exchanger in an 11-unit CPT; 996 daily-average rows × 44 variables | One independent industrial refinery/exchanger data family |
| Malaysia 2007 Data Set B | Later period from the same exchanger/process, 17 Feb–9 Jun 2005 | Same family, not a new plant or asset |
| Radhakrishnan et al. 2007 model/recurrent model/retraining experiment | Repeated model analyses using Data Set A and later Data Set B | One data family, not separate datasets |
| Synthetic/assumed future cleaning schedule case study | Modelled operating scenarios over 200 days | Simulation/what-if evaluation, not additional historical plant observations |

## 9. Recommended use in this research

1. Use the 996-day, 44-variable case as a documented feature-schema and maintenance-history reference, not as a raw dataset currently available in the repository.
2. Reproduce the reported 63-outlier processing only after preserving all original rows and storing outlier flags.
3. Build a chronological benchmark: train before a documented cleaning/operating event, validate on a subsequent period, and reserve Data Set B/B2-like later operation as a drift challenge.
4. Distinguish partial hot-melting from mechanical cleaning / turnaround; do not force efficiency to 1 after every maintenance event.
5. Retain blend composition and crude-property metadata where time alignment and provenance are valid.
6. Include a frozen baseline and drift detector; retraining should be triggered by monitored error/regime evidence, not automatically on every new batch.
7. Do not claim pressure-drop prediction or direct deposit measurement based on this study.

## 10. Data acquisition checklist

An authorized data request should seek:
- the 996 × 44 raw Data Set A and the later Data Set B;
- exact timestamps, time zone and daily-averaging rules;
- raw tag names and units for all 44 columns;
- a correction for the reported IVc/IVt cumulative-flow units;
- the 63-row PCA outlier list and score/loadings;
- exact feature list after PCA/PLS and scaling parameters;
- the train/validation/test row identifiers and random seed;
- cleaning/turnaround work orders, including shell/tube scope and cleaning method;
- the complete Data Set B row count and source tags;
- written reuse, publication and redistribution permissions.

No author has been contacted by this audit. No raw plant CSV or Access historian export has been acquired or committed.

## 11. Sources and audit status

- Publisher DOI: https://doi.org/10.1016/j.applthermaleng.2007.02.009
- ScienceDirect article: https://www.sciencedirect.com/science/article/pii/S1359431107000798
- Full-text PDF mirror: https://citeseerx.ist.psu.edu/document?doi=731b67c75bd8588504404f42696a77f8692d2374&repid=rep1&type=pdf
- Alternative full text: https://www.academia.edu/7018363/Heat_exchanger_fouling_model_and_preventive_maintenance_scheduling_tool

**Completed:** full accessible text extraction of plant boundary, exchanger design, 996 × 44 data inventory, date range, maintenance timeline, outlier count, PCA/PLS, ANN structure, random split, table-level errors, drift test and retraining evidence.

**Open:** raw CSV, Data Set B row count, tag dictionary, original preprocessing scripts, cleaning work orders, exact cumulative-flow units and data reuse permission.
