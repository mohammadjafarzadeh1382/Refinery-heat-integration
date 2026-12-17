# Petrobras legacy refinery fouling evidence-family audit (2007–2024)

**Audit date:** 2026-12-17  
**Scope:** Primary-source lineage review of Petrobras FoulingTR, the 2005–2009 single-exchanger time-series case, and the 2009–2013 multi-exchanger network/cleaning studies.  
**Disposition:** Source review completed; publication and equipment lineage partly resolved; no raw Historian export acquired; no model independently reproduced.

## 1. Executive findings

1. The Petrobras publications describe a connected industrial monitoring and modelling ecosystem, but not one homogeneous public dataset.
2. Liporace and Oliveira (2007) describe FoulingTR implementation at a 360,000 bpd refinery on a 25-exchanger preheat train.
3. Costa et al. (2011) disclose a much more specific single-exchanger case from a 360,000 bpd Brazilian refinery. The CDU selected for the study has 200,000 bpd throughput; the train has five branches (three upstream and two downstream of the desalter). One downstream exchanger is analyzed.
4. The 2011 article reports two separated time windows for that exchanger: 378 observations over 604 days for parameter estimation (April 2005–December 2006), and 77 observations over 245 days for prediction (December 2008–August 2009). The second interval follows another unit shutdown and the model parameters were not refitted. This is a valuable same-exchanger post-shutdown temporal prediction test, but it is not cross-refinery external validation.
5. The 2011 target Rf is not a direct sensor channel. It is determined from process measurements through FoulingTR's process simulation and heat-exchanger rating chain. The source says FoulingTR acquires flows, pressures and temperatures through the PI System and uses Petrox and Xist. The Rf curve is therefore a process-data-derived/tool-calculated quantity.
6. Lemos et al. (2013) describe a 35-exchanger, five-branch Brazilian refinery network, with exchangers numbered 28–62. The paper explicitly says the post-preflash section was excluded because the monitoring system was not installed there. It points to Oliveira Filho et al. (2009) for the complete flowsheet/equipment data and to Assis et al. (2012) for stream data.
7. The 2013 cleaning schedule is a model/optimization result, not a plant cleaning log. Fouling rates were assumed linear and fixed by upstream/downstream desalter group; the 105-week schedule was discretized weekly.
8. The 2009 stream-split paper confirms access to a real Petrobras refinery network, but the accessible publisher record does not disclose enough asset identifiers to prove that it is the same exact network/cohort as the 2011 one-exchanger time series or the 2013 35-exchanger model.
9. The 2024 FoulingTR keynote expands the programme description to 18 years and more than 20 distillation units. This is portfolio/programme scope, not evidence of one continuous 18-year public CSV and not proof that every historical publication uses the same asset tags or rows.
10. No raw historian file, complete row-level time series, original tag dictionary, calibration/quality flags, or actual cleaning-event log was obtained. Published point counts and figures must not be reconstructed into a purported raw series.

## 2. Source-by-source review

### 2.1 Liporace and Oliveira (2007): FoulingTR system and 25-exchanger train

**Source:** F.S. Liporace and S.G. Oliveira, “Real Time Fouling Diagnosis and Heat Exchanger Performance,” *Heat Transfer Engineering* 28(3), 193–201. DOI: https://doi.org/10.1080/01457630601064595.

The publisher abstract states that the system compares operating and clean overall heat-transfer coefficients using Petrobras' Petrox process simulator and HTRI Xist. It notes process effects such as crude vaporization after desalters and crude/product composition changes during a CDU run. The system was being implemented at the largest Petrobras refinery, described as 360,000 bpd, in a 25-heat-exchanger preheat train.

**Evidence class:** industrial monitoring-system description and refinery scope.  
**Not disclosed in the accessible abstract:** row count, date span, cadence, individual exchanger tags, time-series files, data dictionary and cleaning-event table.

### 2.2 Costa et al. (2011): single-exchanger temporal series

**Source:** A.L.H. Costa et al., “Parameter Estimation of Fouling Models in Crude Preheat Trains,” *Heat Exchanger Fouling and Cleaning – 2011*, pp. 39–46. Public proceedings PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/6_Costa_Modeling_F.pdf.

The paper states:
- Refinery capacity: 360,000 bpd.
- Two crude distillation units; selected larger CDU throughput: 200,000 bpd.
- Preheat train: five branches, three upstream and two downstream of the desalter.
- The analysis covers one exchanger downstream of the desalter.
- Crude properties reported: density 819 kg/m³; heat capacity 2,378 J/(kg·K); dynamic viscosity 1.27×10⁻³ Pa·s; thermal conductivity 0.10 W/(m·K).
- Exchanger geometry: 1,520 tubes; two tube passes; tube OD 19.05 mm; tube ID 14.85 mm.

The article's Table 2 reports:

| Segment | Calendar description | Duration | Observations | Role |
|---|---|---:|---:|---|
| Estimation | April 2005–December 2006 | 604 days | 378 | Parameter estimation |
| Prediction | December 2008–August 2009 | 245 days | 77 | Prediction without parameter refitting |

The second segment is separated from the first by a major time gap and another shutdown. The paper reports an average relative prediction error of 8.9%. This is a useful out-of-time test for the same exchanger and refinery lineage. It is not independent external validation because the refinery, exchanger and monitoring system are not independent of the training case.

**Critical target provenance:** the paper states that FoulingTR receives real-time flow, pressure and temperature signals through the OSIsoft PI System and combines Petrox process simulation with HTRI Xist exchanger rating. The Rf series is determined from process data, rather than being a direct Rf sensor measurement. The process inputs and derived Rf target must remain separate.

**Public-data boundary:** the article publishes point counts, time windows, model results and figures, but not the original 455 row-level observations, exact timestamps, cadence, tags, or complete process-variable table. Do not digitize its plotted Rf curves and label them as measured raw data.

### 2.3 Oliveira Filho et al. (2009): real refinery network stream-split case

**Source:** L.O. de Oliveira Filho et al., “Investigation of an alternative operating procedure for fouling management in refinery crude preheat trains,” *Applied Thermal Engineering* 29 (2009), 3073–3080. DOI: https://doi.org/10.1016/j.applthermaleng.2009.04.012.

The paper analyzes two literature networks and one real Brazilian refinery network. It acknowledges Petrobras access to the real network and names refinery engineers. Its focus is optimization of stream splits according to exchanger fouling status.

The accessible publisher record does not establish a timestamped historian series, exact asset tag mapping, sampling cadence, or whether the network is exactly the same asset boundary as the 2007/2011 monitoring case. Treat it as a published industrial network/optimization case, not an independent time-series dataset.

### 2.4 Lemos et al. (2013): 35-exchanger cleaning-schedule network

**Source:** J.C. Lemos et al., “A Sliding Mixed-Integer Linear Programming Approach for the Optimization of the Cleaning Schedule of Crude Preheat Trains,” *Heat Exchanger Fouling and Cleaning – 2013*, pp. 42–45. Public proceedings PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/07_Costa_F.pdf.

The paper reports:
- 35 heat exchangers, numbered 28–62.
- Five branches: three upstream and two downstream of the desalter.
- The post-preflash section is excluded because the monitoring system that supplied the simulation data was not installed there.
- The full process flowsheet and equipment data are referenced to Oliveira Filho et al. (2009).
- Stream data are stated to be based on Assis et al. (2012).
- Fouling rates are represented by fixed linear rates of 0.7×10⁻¹¹ m²K/J upstream and 1.6×10⁻¹¹ m²K/J downstream of the desalter.
- All exchangers are assumed clean at the start; the model uses weekly time steps over 105 weeks.
- The cleaning schedule reports 65 cleaning actions in the selected horizon configuration.

These are model assumptions and optimization outputs. The 65 cleaning actions are not confirmed historical maintenance events. The 35-exchanger count must not be merged with the 25-exchanger 2007 description without an asset-boundary crosswalk.

### 2.5 Gonçalves de Assis et al. (2024): 18-year FoulingTR programme review

**Source:** “FoulingTR – An 18y review of Petrobras’ real time preheat train efficiency monitoring and cleaning,” PSE-BR 2024 proceedings, keynote, p. 11.

The keynote describes 18 years of monitoring, implementation across more than 20 distillation units, real-time flow and temperature inputs, and digital-twin KPIs including clean/operating U, exchanger efficiency and Rf. This broad programme-level description does not establish a single continuous dataset, exact date coverage, per-unit row counts, or public availability of the raw measurements.

## 3. Lineage and independence decisions

| Evidence cluster | Site/equipment scope | Data or model boundary | Independence decision |
|---|---|---|---|
| 2007 monitoring description | One 360,000 bpd refinery; 25-exchanger train | FoulingTR system description | Programme/asset context; no row-level dataset |
| 2011 single-HX series | 360,000 bpd refinery; 200,000 bpd CDU; one downstream exchanger | 378 estimation + 77 post-shutdown prediction observations | One specific industrial time-series evidence cohort; likely linked to 2007 monitoring description |
| 2009 real-network case | Brazilian refinery; network topology not fully disclosed in accessible record | Stream-split optimization case | Related Petrobras industrial case; exact asset overlap unresolved |
| 2013 35-HX network | 35 exchangers, five branches, exchanger IDs 28–62 | Network model, stream data and simulated weekly cleaning schedule | Linked to 2009 and Assis 2012 references; not a new raw time series |
| 2024 FoulingTR programme | 20+ distillation units; 18-year programme | Programme-level monitoring/digital-twin description | Portfolio-level lineage; not one dataset and not row-independent from earlier FoulingTR cases by default |

### Asset-count discrepancy: 25 vs 35

The 2007 source describes a 25-exchanger monitored train, while the 2013 source models 35 exchangers and excludes the post-preflash section because monitoring was not installed. The 2011 case is one exchanger in the larger CDU. These descriptions may refer to different boundaries, programme vintages, or equipment subsets. The evidence reviewed does not resolve the difference. Preserve 25 and 35 as separate source statements; do not harmonize them.

### 2009/2011/2013 common refinery question

The common Petrobras affiliation, refinery access, authorship network and explicit cross-citations support a related publication family. However, the 2009 source does not identify enough plant details to prove row-level or tag-level identity with the 2011 one-HX series. The 2013 source references 2009 for network topology and Assis et al. (2012) for stream data. Treat them as linked research outputs with unresolved asset/data overlap, not as multiple independent plants.

## 4. Suitability for this project

| Intended use | Suitability | Conditions |
|---|---|---|
| Fouling-rate model methodology | High | 2011 equations and parameter estimation are useful; verify equations and units before implementation |
| Same-exchanger temporal prediction benchmark | Medium–high, source-summary only | 2011 provides 378/77 split and post-shutdown test; raw rows and target derivation unavailable |
| Cross-refinery external validation | No | Only one specific exchanger prediction case; no independent site holdout |
| Network cleaning optimization | Medium | 2013 provides a real network structure and reproducible model assumptions, but outputs are simulated |
| Training a general ML model | No, not from current public materials | No row-level raw process data; only point counts and figures |
| Deposit chemistry / ageing validation | Low | No deposit chemistry series disclosed in these sources |

## 5. Required acquisition and clarification

Request from the authors/Petrobras CENPES:
1. Original anonymized 455-point 2011 dataset, retaining the two windows and a source flag for estimation/prediction.
2. Timestamp, timezone, actual sampling interval, PI tag names, units, scale factors, quality flags and calibration history.
3. Raw flow, pressure and temperature tags separately from FoulingTR-computed clean/operating U and Rf.
4. Exact FoulingTR Rf calculation, clean reference U, geometry basis, fluid-property inputs and software version.
5. Exact exchanger ID and its mapping into the 25-exchanger (2007) and 35-exchanger (2013) network representations.
6. Actual shutdown, cleaning, maintenance and operating-mode event logs; do not treat the published prediction window or simulated cleanings as a maintenance log.
7. 2009/2013 full stream and equipment tables, Assis et al. (2012) source data, and clarification of the 25-versus-35 exchanger boundary.
8. Research-use, confidentiality, publication and redistribution permissions.

## 6. Sources reviewed

- Liporace & Oliveira (2007), DOI 10.1080/01457630601064595: https://doi.org/10.1080/01457630601064595
- Oliveira Filho et al. (2009), DOI 10.1016/j.applthermaleng.2009.04.012: https://doi.org/10.1016/j.applthermaleng.2009.04.012
- Costa et al. (2011), proceedings PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/6_Costa_Modeling_F.pdf
- Assis et al. (2013), DOI 10.1016/j.cherd.2013.06.005: https://doi.org/10.1016/j.cherd.2013.06.005
- Lemos et al. (2013), proceedings PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/07_Costa_F.pdf
- Gonçalves de Assis et al. (2024), PSE-BR proceedings: https://repositorio.usp.br/directbitstream/3aa83f07-1c33-4c70-8aff-961cd2943575/Proceedings_of_PSE-BR_2024.pdf

## 7. Final acceptance status

**CLOSED:** source-level lineage review; 2011 point counts and separated temporal windows; 2013 network structure and model/data provenance; 25-versus-35 equipment boundary flagged; process measurements distinguished from FoulingTR-derived Rf and simulated cleaning outputs.

**OPEN:** raw data acquisition; author confirmation of asset/tag crosswalk; actual cleaning-event records; independent reproduction; cross-refinery validation.

No raw historian data, synthetic observations or graph-digitized time series were created in this audit.
