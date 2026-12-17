# Brazil and Petrobras refinery-fouling evidence — comprehensive closeout and calculation audit

**Audit date:** 2026-12-17  
**Scope:** Soares et al. (2025), Apio et al. (2023), Petrobras FoulingTR lineage (2007–2024), the 2011 Petrobras-associated hydraulic branch study, and the 2011 three-refinery economic/environmental study.  
**Disposition:** public-source audit and reproducible arithmetic checks completed for the accessible evidence. No raw Historian export or confidential CSV was acquired; no model was rerun.

## 1. Executive findings

1. **Brazil Soares 2025:** the article reports one anonymized southeastern-Brazil refinery, 25 exchangers, seven branches and 57,225 records across 2014-09-01–2021-07-25. The raw CSV is not publicly available. The model metrics are arithmetically consistent to rounding (RMSE approximately equals square root of MSE), but they do not establish temporal prediction, cross-exchanger generalization or external validation.
2. **Brazil Apio 2023:** a distinct actual CDU preheat-train case using constrained extended Kalman filtering and smoothing to estimate missing measurements and fouling resistance. Public source material does not identify the refinery, equipment count, observation count, dates, cadence or raw data. Do not borrow Soares's 25-exchanger/57,225-record details.
3. **Petrobras 2011 single-HX FoulingTR case:** 378 estimation points over 604 days and 77 post-shutdown prediction points over 245 days, one exchanger, with a reported 8.9% average relative prediction error. These are source-reported points, not a released 455-row file. Rf is FoulingTR-derived from process measurements and simulation/rating tools, not a direct Rf sensor.
4. **Petrobras-associated 2011 hydraulic branch case:** a newly rechecked primary source describes one Brazilian refinery branch with seven exchangers (HE-1A to HE-7A), two pressure indicators at branch extremities, flow and pressure-drop time-series data from February 2007 to March 2008, and model-estimated effective fouling thickness. Reported thickness spans 0.12–0.54 mm. A reported first-exchanger Rf range of 0.000248–0.001118 m²·K/W assumes deposit conductivity 0.5 W/(m·K). This is a separate published case boundary; its exact identity/row overlap with the FoulingTR 2011 single-HX case is not proven.
5. **Petrobras-associated 2011 three-refinery study:** three anonymized refinery preheat trains are compared using clean-versus-dirty total heat-load data. Reported time horizons are 2,076, 1,250 and 1,574 days, with mean absorbed-energy reductions of 10.5%, 16.2% and 6.9%. No row counts, cadence or raw series are released. These are aggregate plant-level cases, not exchanger-level time-series datasets.
6. **Petrobras lineage:** the 2007 25-exchanger monitoring description, 2011 single-HX case, 2009 network case, 2013 35-exchanger cleaning model and 2024 18-year/20+ unit programme form a related industrial evidence family but not one homogeneous dataset. The 25-versus-35 exchanger boundary and cross-publication tag/row overlap remain unresolved.
7. No source in this group supplies a complete licensed raw historian export suitable for independent cross-refinery validation.

## 2. Brazil — Soares et al. (2025): 25-exchanger dataset and metric audit

**Source:** Soares et al., *Journal of Bioengineering, Technologies and Health* 8(4), 363–369 (2025), DOI 10.34178/jbth.v8i4.523.

### 2.1 Reported data boundary

- One anonymized refinery in southeastern Brazil.
- 25 shell-and-tube exchangers in seven branches (A–G).
- Article-reported period: 2014-09-01 through 2021-07-25 (2,520 calendar days inclusive).
- Article-reported 57,225 records in CSV; source flowchart mentions FTR source files.
- Variables include hot/cold inlet/outlet temperatures, hot/cold flow rates, operational overall heat-transfer coefficients and target Rf.
- The raw CSV is described as confidential and is not included in the public article download.

The arithmetic aggregate 57,225 / 2,520 = 22.708 records/day is **not a sampling cadence**. Row grain, per-exchanger allocation and timestamp regularity are not disclosed; no frequency is inferred.

### 2.2 Metric arithmetic

| Model | MSE | sqrt(MSE), recalculated | Published RMSE | Difference (published − recalculated) | MAE | R² |
|---|---:|---:|---:|---:|---:|---:|
| DNN | 0.01835 | 0.135462 | 0.13549 | +0.0000278 | 0.10743 | 0.30490 |
| LSTM | 0.01863 | 0.136492 | 0.13649 | −0.0000018 | 0.10895 | 0.29458 |
| Hybrid | 0.01856 | 0.136235 | 0.13624 | +0.0000049 | 0.10663 | 0.29720 |

The reported RMSE values agree with √MSE to the precision expected from rounded MSE values. All reported MAE values are below RMSE, which is not contradictory.

Metric-specific ordering is not the same as a single universal ranking:
- DNN has the lowest reported MSE and RMSE and the highest R².
- Hybrid has the lowest reported MAE.
- LSTM is not best on these four displayed metrics.

The prose inconsistency that calls DNN the most robust/stable but elsewhere describes Hybrid as better should therefore be resolved by naming the metric, not by asserting one model is best in every respect.

These metrics are reported in scaled/model space; the article does not provide enough inverse-scaling detail and raw target units to translate them into a physical Rf error. The R² values around 0.29–0.30 are modest and do not support strong predictive-validation claims.

### 2.3 Reproducibility and leakage audit

- Scaling is described before the 80/20 split. Whether scaler parameters were fitted on all records or training records only is not stated. This is a conditional leakage risk, not proof that test data entered scaler fitting.
- A chronological split and date boundaries are not demonstrated.
- LSTM/hybrid model summaries display a sequence dimension of one; no multi-step window/stride/horizon construction is documented.
- Rf is the target while operational U variables are predictors. If Rf is calculated from U, target circularity is possible; the exact equation and field lineage are absent, so algebraic leakage is not proven.
- Rf≤0 and inconsistent rows were removed without published counts/row IDs or a reproducible physical rule.
- The sharp Rf change near observation index 2,000 is not tied to a timestamp or maintenance record; it cannot be labelled a cleaning event.

**Disposition:** industrial evidence and a data-access lead only. Raw-data acquisition, target provenance, split/sequence reconstruction and leakage-safe temporal/exchanger holdouts remain open.

## 3. Brazil — Apio et al. (2023): constrained EKF case

**Source:** Apio et al., *Chemical Engineering Communications* 210(12), 2229–2248 (2023), DOI 10.1080/00986445.2023.2202316.

The publisher record identifies a real crude-distillation-unit preheat-train case. The paper applies a constrained extended Kalman filter with smoothing to estimate unavailable process measurements and fouling resistance in the presence of missing temperatures/flows and incomplete oil-property knowledge.

The publisher record does not establish:
- refinery identity or operator;
- exchanger count, tags, geometry or network topology;
- observation count, dates, timestamps, cadence or timezone;
- raw Historian export or public data repository;
- cleaning work orders or row-level validation split.

The acknowledgement of ANP and Petrobras funding does **not** prove that the plant was Petrobras-owned or that this case shares tags/data with the Petrobras FoulingTR publications.

**Disposition:** industrial soft-sensor/missing-measurement methodology evidence, separate from Soares 2025 and separate from the Petrobras FoulingTR lineage unless a source-level crosswalk is obtained. Any future data package must preserve original measured values, missingness masks, EKF estimates and smoothed values as distinct layers.

## 4. Petrobras FoulingTR and legacy evidence

### 4.1 2007 deployment description
Liporace and Oliveira (2007) describe FoulingTR deployment at a 360,000 bpd refinery and a 25-exchanger preheat train. The publication is a system/implementation description, not a public raw dataset.

### 4.2 2011 single-exchanger thermal FoulingTR case
Costa et al. (2011) report:
- one exchanger downstream of the desalter in a 200,000 bpd CDU at a refinery with 360,000 bpd nameplate throughput;
- five branches in the train;
- estimation period: 378 points over 604 days (April 2005–December 2006);
- post-shutdown prediction period: 77 points over 245 days (December 2008–August 2009);
- model parameters not refitted for the second period;
- source-reported average relative prediction error: 8.9%.

Total published points: 378 + 77 = **455**. The periods are separated by a major gap and shutdown. Dividing point count by stated duration does not establish a regular sampling interval. The raw 455 observations, timestamps and cadence are not publicly supplied.

FoulingTR receives process flow, pressure and temperature signals through PI System and uses Petrox process simulation and HTRI Xist exchanger rating. Rf is therefore a calculated/tool-derived state, not a direct sensor measurement. The 8.9% is source-reported and was not independently reproduced; it is same-exchanger post-shutdown temporal evidence, not cross-refinery validation.

### 4.3 2011 hydraulic branch study — newly included in this closeout

**Source:** Tavares et al., “Hydraulic Investigation of Fouling in a Crude Preheat Train,” Proceedings of COBEM 2011 (ABCM proceedings PDF; no DOI identified in the accessible record).

The paper describes a Brazilian refinery branch and explicitly thanks Petrobras for industrial data access and research support. It is not safe to assert that this is the same exchanger/tag cohort as the other 2011 paper.

Source-reported boundary:
- branch includes HE-1A through HE-7A (seven exchangers) and eight connected pipe segments;
- only two pressure indicators are installed at the branch extremities, so the fitted fouling thickness is an **effective/lumped branch parameter**, not a separately observed deposit thickness for each exchanger;
- flow and pressure-drop time-series plots cover February 2007–March 2008;
- fitted effective fouling thickness ranges from 0.12 to 0.54 mm;
- the first-exchanger Rf is reported as 0.000248–0.001118 m²·K/W using an assumed deposit conductivity of 0.5 W/(m·K);
- no row count, raw timestamp sequence, exact cadence, tag dictionary or downloadable operational series is provided.

#### 4.3.1 Dimensional/arithmetic reconstruction

For a cylindrical deposit layer, the paper's relation can be written:

[
R_f=rac{D_i}{2k_f}lnleft(rac{D_i}{D_i-2delta_f}ight)
]

Using the tabulated HE-1A inner diameter (D_i=0.01485;m), assumed (k_f=0.5;W/(m,K)), and rounded thickness endpoints:

| δf | Recalculated Rf | Published approximate endpoint | Relative difference |
|---:|---:|---:|---:|
| 0.12 mm | 0.00024196 m²·K/W | 0.000248 | −2.44% |
| 0.54 mm | 0.00112129 m²·K/W | 0.001118 | +0.29% |

The endpoint differences are small and consistent with rounded thickness values, plotted endpoints and/or an incompletely specified mapping between the branch-effective thickness curve and the first-exchanger Rf curve. This is an approximate dimensional cross-check, **not an exact pointwise reproduction**. The assumed conductivity is not a measured material property in this study.

### 4.4 2011 three-refinery environmental/economic study

**Source:** Costa et al., “Analysis of the Environmental and Economic Impact of Fouling in Crude Preheat Trains for Petroleum Distillation,” HEFC 2011 proceedings.

The paper reports three anonymized refinery preheat trains:
- refinery 1: 190,000 bpd; 2,076-day horizon;
- refinery 2: 105,000 bpd; 1,250-day horizon;
- refinery 3: 308,000 bpd; 1,574-day horizon.

Reported mean absorbed-energy reductions versus clean condition are 10.5%, 16.2% and 6.9%, respectively. Figure-derived approximate costs are 0.083, 0.115 and 0.042 US$/bbl; figure-derived emissions are approximately 0.86, 1.28 and 0.47 kg CO₂/bbl. These graph values are **digitized/visually transcribed estimates**, not exact table values.

The study states that FoulingTR was installed in four Brazilian refineries, and thanks Petrobras for access to industrial data. It does not disclose row counts, cadence, raw files, exchanger-level records or an explicit site crosswalk to the 360,000-bpd refinery in the other FoulingTR papers. Do not treat the three horizons as row counts or merge them into the 455-point single-HX series.

### 4.5 2009/2013 network and cleaning models
- 2009 real refinery network paper: industrial network/stream-split optimization evidence; exact asset and time-series overlap not established.
- 2013 cleaning model: 35 exchangers (IDs 28–62), five branches, 105-week model horizon and 65 cleaning actions. Fouling rates and clean-at-start are model assumptions; 65 actions are optimization outputs, not historical work orders.
- 2007 deployment paper: 25 exchangers. The 25-versus-35 scope discrepancy remains unresolved.
- 2024 programme review: 18 years across more than 20 distillation units. This is portfolio-level programme scope, not a continuous public 18-year CSV.

## 5. Cross-case independence matrix

| Evidence family | Publicly stated scope | Data type | Independent row-level dataset? | Current use |
|---|---|---|---|---|
| Soares 2025 Brazil | 25 HXs, 7 branches, 57,225 records, 2014–2021 | Confidential historical CSV, source-reported | Not acquired | Method audit and acquisition lead |
| Apio 2023 Brazil | Actual CDU HEN; scope undisclosed | Measured + EKF/smoothed estimates | Not public | Soft-sensor methodology |
| Petrobras 2011 thermal | 1 HX; 378 + 77 points | FoulingTR-derived Rf from process data | No raw file | Same-HX post-shutdown temporal case |
| Petrobras 2011 hydraulic | 7-HX branch; Feb 2007–Mar 2008 | Flow/branch ΔP measurements; fitted effective thickness | No raw file | Hydraulic fouling methodology |
| Petrobras 2011 three refineries | 3 anonymized PHTs | Aggregate clean/dirty heat load and figure summaries | No raw file | Plant-level impact context |
| Petrobras 2013 network | 35 HXs, 5 branches | Network model and optimized cleanings | Not a historical time series | Cleaning optimization benchmark |
| Petrobras 2024 review | 20+ units, 18-year programme | Programme-level summary | Not one dataset | Deployment context |

## 6. Open blockers and acquisition specifications

### Soares 2025
Request the original CSV and FTR source files under written research-use terms; checksum; row grain; per-exchanger and branch counts; timestamp/timezone/cadence; tag dictionary and native units; exact Rf equation/reference U; U provenance; removed-row IDs; cleaning/maintenance logs; scaler fit scope; split indices; sequence construction; training code and model checkpoints.

### Apio 2023
Request anonymized plant/equipment boundary, raw measured tags, original missingness mask, EKF-estimated and smoothed arrays separately, state/measurement equations, constraints, covariance matrices, initialization, smoothing window, validation protocol and data-use terms.

### Petrobras FoulingTR
Request separately:
1. the 455-point single-HX thermal case with original tags, timestamps, quality flags, Rf derivation and post-shutdown event boundary;
2. the 2007–2008 hydraulic branch export with both pressure indicators, flow tags, geometry, row-level thickness estimates and uncertainty;
3. the three-refinery aggregate clean/dirty series with site IDs mapped only under anonymization, row grain, exact KPI equations and source data;
4. 2009/2013 network files and a crosswalk explaining 25 versus 35 exchangers, post-preflash exclusion and whether any stream/equipment data were reused;
5. actual cleaning work orders separately from model-generated schedules.

No author/refinery data request is marked as sent by this audit.

## 7. Repository files and validation

- Brazil Soares source ledger: `datasets/industrial-refinery-fouling/BRAZIL-CDU/source-evidence.csv` (45 evidence rows).
- Brazil Apio ledger: `datasets/industrial-refinery-fouling/BRAZIL-CDU/APIO-2023/source-evidence.csv` (10 evidence rows).
- Petrobras source ledger: `datasets/industrial-refinery-fouling/PETROBRAS-FOULINGTR/source-evidence.csv` (extended in this audit).
- Calculation ledger: `BRAZIL-PETROBRAS-CALCULATION-RECONCILIATION-2026-12-17.csv`.
- No raw Historian file or confidential CSV has been added.

## 8. Sources

- Soares et al. (2025), DOI: https://doi.org/10.34178/jbth.v8i4.523
- Apio et al. (2023), DOI: https://doi.org/10.1080/00986445.2023.2202316
- Costa et al. (2011), “Parameter Estimation of Fouling Models in Crude Preheat Trains”: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/6_Costa_Modeling_F.pdf
- Tavares et al. (2011), “Hydraulic Investigation of Fouling in a Crude Preheat Train”: https://www.abcm.org.br/anais/cobem/2011/PDF/269401.pdf
- Costa et al. (2011), “Analysis of the Environmental and Economic Impact of Fouling in Crude Preheat Trains for Petroleum Distillation”: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/7_Costa_Environmental-and-Economic-Impact-of-Fouling_F.pdf
- Lemos et al. (2013), “A Sliding Mixed-Integer Linear Programming Approach for the Optimization of the Cleaning Schedule of Crude Preheat Trains”: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/07_Costa_F.pdf
- Assis et al. (2024), FoulingTR 18-year review, PSE-BR proceedings: https://repositorio.usp.br/directbitstream/3aa83f07-1c33-4c70-8aff-961cd2943575/Proceedings_of_PSE-BR_2024.pdf

## 9. Final disposition

**PUBLIC-SOURCE AUDIT: CLOSED FOR THE CURRENTLY IDENTIFIED BRAZIL/PETROBRAS PUBLICATION FAMILY.**  
**CALCULATION CHECKS: COMPLETED FOR PUBLISHED METRICS AND THE 2011 HYDRAULIC ENDPOINT FORMULA.**  
**RAW-DATA ACQUISITION: OPEN.**  
**INDEPENDENT CROSS-REFINERY VALIDATION: NOT AVAILABLE.**  
**AUTHOR CONFIRMATIONS: NOT RECEIVED.**

GitHub Actions runs for the Brazil, Petrobras and master-register workflows ended before any step ran (runner_id=0; steps=[]). The validator scripts were committed but their execution is pending a functioning runner; no CI PASS is claimed.

A closed public-source audit does not mean that raw-data acquisition, process-model reproduction or independent validation is complete.
