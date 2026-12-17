# Comparative refinery fouling audit — Algiers internal consistency and Brazil evidence-family separation

**Audit date:** 2026-12-17  
**Scope:** Independent primary-source re-check of Algiers 2025 E101 CBA papers and Brazil 2023/2025 refinery fouling papers; cross-case data-readiness decision.  
**Disposition:** Source-level audit extended. No raw Historian file acquired, no model reproduced, and no new independent dataset created.

## 1. Executive conclusions

1. The two 2025 Algiers papers describe the same E101 CBA equipment and the same 290-day period (2019-03-14 to 2019-12-17). They are one likely overlapping campaign, not two independent datasets.
2. A new **within-paper range inconsistency** was found in the 2025 SAGE paper (DOI 10.1177/16878132251344071): its Table 2 parametric range for crude and head-reflux mass flow is narrower than the narrative/Table 3 statistics later in the same paper. The previously documented disagreement between the SAGE and Eng papers is therefore not the only range issue.
3. The SAGE paper also describes E102 CBA as an additional exchanger in the process narrative, while its experimental procedure, equipment table and data scope identify E101 CBA. This may be a valid process-flow description of downstream E102, but the measurement boundary should be confirmed explicitly before any stream/asset mapping.
4. The 2025 Eng and SAGE papers report incompatible mass-flow ranges for the same nominal 2019 E101 CBA campaign. Do not combine or unit-convert the ranges until source tags, native units, scale factors and data subsets are obtained.
5. The Apio et al. (2023) Brazil study and Soares et al. (2025) Brazil study are separate publications and separate evidence records. The public sources do not establish that they refer to the same refinery or equipment. Country and process similarity are not sufficient to merge them.
6. Soares et al. report 25 exchangers, seven branches, 57,225 records and a seven-year date span, but the raw CSV is confidential/not public. Its reported model R² values are only about 0.29–0.30; temporal generalization and target leakage remain unresolved.
7. Apio et al. describe a real CDU preheat-train case using a constrained extended Kalman filter with smoothing to estimate unavailable measurements and fouling resistance. The public abstract does not disclose plant identity, exchanger count, time span, cadence or raw data. It is method evidence, not a row-level dataset.

## 2. Algiers E101 CBA: new internal inconsistency

### 2.1 Asset and period identity
Both 2025 papers identify E101 CBA at the Algiers refinery, three counter-current shell-and-tube exchangers in series, and the same stated period: 14 March to 17 December 2019 (290 days). This strongly supports treating them as one campaign lineage pending a row-level export crosswalk.

### 2.2 SAGE paper internal flow-range discrepancy
The SAGE paper DOI 10.1177/16878132251344071 contains the following reported values:

| Variable | Table 2 parametric range | Table 3 narrative/statistics | Assessment |
|---|---:|---:|---|
| Crude oil mass flow (MFC) | 23.50–46.09 kg/s | 23.50–92.72 kg/s | Upper bound differs by 46.63 kg/s; unresolved |
| Head reflux mass flow (MFH) | 38.98–80.10 kg/s | 23.22–91.42 kg/s | Both lower and upper bounds differ; unresolved |

The Table 3 narrative also reports mean MFC 40.60 kg/s and mean MFH 54.20 kg/s. These means fit within the broader Table 3 intervals but do not establish which interval is the valid model-design/observed-data range. Do not silently replace Table 2 with Table 3 or vice versa.

### 2.3 Cross-paper flow-range discrepancy
The previously reviewed Eng 2025 paper reports substantially different mass-flow ranges (crude oil 111.6–439.2 kg/s; head reflux 127.73–499 kg/s) from the SAGE paper. These values cannot be reconciled by one common unit multiplier applied to both streams. Potential explanations include different flow-tag bases, scaling, data subsets, unit transcription, or a paper error. None is established.

### 2.4 Equipment boundary note
The SAGE process description mentions E102 CBA as an additional downstream exchanger after desalting, but its experimental procedure and the named experimental cell identify E101 CBA. Treat this as a process-flow narrative versus data-boundary ambiguity, not proof that the dataset includes E102. Obtain the exact historian tags and measured equipment boundary.

### 2.5 Consequence for target and modelling
The SAGE paper calculates U and Rf from simplified energy-balance assumptions (counter-current flow, negligible heat loss, fouling only on crude side). Its Rf is a calculated target, not a direct instrument tag. Before model use, require:
- exact U/Rf equations and all units;
- the reference clean U and surface-area basis;
- actual versus nominal mass-flow tag names and scale factors;
- confirmation of which Table 2/Table 3 ranges were used for fitting;
- row count, sampling cadence, timestamp/time zone and filtering;
- chronological split indices and independent verification set;
- E101/E102 asset-tag mapping.

The earlier apparent reciprocal-U unit inconsistency in SAGE remains open: U is stated in kW/(m²·°C), so reciprocal U has m²·°C/kW, whereas the reported Rf distribution is labelled m²·°C/W. No conversion is applied in this audit.

## 3. Brazil publication-family separation

### 3.1 Apio et al. (2023)
Primary source: Apio et al., *Chemical Engineering Communications* 210(12), 2229–2248, DOI 10.1080/00986445.2023.2202316.

The publisher record identifies a real refinery CDU preheat-train case. The method is a constrained extended Kalman filter with smoothing to estimate unavailable process measurements and fouling resistance under missing temperature/flow measurements and incomplete oil-property knowledge. Funding acknowledgements name ANP and Petrobras; this does not identify the refinery operator or owner.

Publicly unavailable in the accessible source record: refinery identity, exchanger count/tags, time window, cadence, raw row count, data dictionary, cleaning log and raw Historian file.

**Classification:** real industrial method/case-study evidence; not a public row-level dataset. Keep measured values, missingness masks, EKF estimates and smoothed values as separate data layers if acquired.

### 3.2 Soares et al. (2025)
Primary source: Soares et al., *Journal of Bioengineering, Technologies and Health* 8(4), 363–369, DOI 10.34178/jbth.v8i4.523.

The publisher page confirms the article-reported scope: 25 exchangers, 2014-09-01 to 2021-07-25 and 57,225 CSV records from a southeastern Brazilian refinery. These are source-reported counts; the CSV is not available for independent verification.

Reported R²: DNN 0.3049, LSTM 0.29458, Hybrid 0.29720. The published workflow places scaling before the 80/20 split; whether scalers were fitted to all rows is not stated. Chronological split boundaries are not demonstrated. Visible recurrent model input shapes show sequence length one; the paper does not document a multi-step window. Rf's exact equation and provenance are absent while operational U variables are predictors, so target circularity is a potential—not proven—risk.

**Classification:** high-value multi-exchanger data-access lead and source-attributed industrial evidence; not raw Historian, not an independently reproduced benchmark, and not a strong validated ML result.

### 3.3 Brazil lineage rule
Do not merge Apio 2023 and Soares 2025. No public evidence reviewed here proves same refinery, same equipment, common tags or overlapping rows. Keep independent publication records and separate acquisition requests.

### 3.4 Petrobras legacy FoulingTR publications (2007–2013) and 2024 programme

A separate lineage audit is stored at literature/PETROBRAS-LEGACY-FOULING-LINEAGE-AUDIT-2007-2013-2024-2026-12-17.md.

- 2007 describes a 25-exchanger monitored train at a 360,000 bpd refinery.
- 2011 discloses a one-exchanger case in the 200,000 bpd CDU of a 360,000 bpd refinery: 378 estimation points (604 days) and 77 post-shutdown prediction points (245 days), with source-reported 8.9% average relative prediction error. The Rf target is FoulingTR-derived, not a direct sensor channel.
- 2013 describes a 35-exchanger, five-branch network (IDs 28–62), but the 105-week cleaning schedule and 65 cleaning actions are model outputs. The paper references 2009 for full flowsheet/equipment data and Assis et al. (2012) for stream data.
- The 25-versus-35 exchanger boundary and exact 2009/2011/2013 tag/row overlap are unresolved. Do not merge these into one continuous raw dataset.
- The 2024 18-year / 20+ unit programme is a programme-level description, not a public continuous CSV.

**Classification:** valuable same-exchanger post-shutdown temporal case and network-model lineage; raw rows unavailable; not cross-refinery external validation.

## 4. Cross-case suitability and acquisition priority

Priority here means practical value as a potential data-acquisition target, not a claim that data are available.

| Priority | Evidence family | Publicly described scope | Main value | Blocking issue |
|---|---|---|---|---|
| 1 | Rijeka 2025 | 61,170 × 6, five-minute records, one exchanger, >7 months | Strongest disclosed sampling/cadence and explicit on-request raw-data route | Raw export, assay/event alignment and exact overlap with prior Rijeka papers |
| 2 | Algiers E101 CBA 2019 | 290 days, three shells in series, four temperatures + two flow variables | Explicit campaign dates, geometry and industrial fouling target | Flow-range contradictions, E101/E102 boundary, Rf units/definition, raw data on request |
| 3 | Soares Brazil 2025 | 25 exchangers, seven branches, 57,225 records, reported 2014–2021 | Broad multi-exchanger and multi-year scope | Confidential CSV, unknown cadence/tags/row grain, weak reported R², split and leakage concerns |
| 4 | EORC E155AB | 1,256 operating days with temperature, flow and pressure-drop evidence | Valuable thermal + hydraulic fouling context | No complete raw Historian; related E155X and chemistry evidence must stay separate |
| 5 | Preem / US deposit ageing | Industrial thermal/hydraulic observations and cleaning-event summaries | Deposit-ageing and cleaning-response context | Published summaries/figures only; incomplete US bypass history |
| 6 | Apio Brazil 2023 | Real CDU HEN; constrained EKF with smoothing | Useful missing-data/soft-sensor methodology | Plant boundary and all row-level data fields undisclosed |

The priority order should be revised if any author supplies a verified raw export with lawful research-use terms.

## 5. Required acquisition and clarification actions

### Algiers
Request one anonymized export for the 2019 campaign with timestamp, timezone, sampling interval, row count, six measured channels, native units, scale factors, quality flags, exchanger tags, and cleaning/maintenance events. Ask the authors to reconcile Table 2 versus Table 3 ranges, Eng versus SAGE flow ranges, E101 versus E102 boundary, and reciprocal-U units.

### Brazil — Soares
Request original CSV/FTR files, checksum, row grain, per-exchanger counts, timestamp/timezone/cadence, branch/exchanger mapping, Rf formula and units, U field definitions, scaler fit scope, split indices, LSTM window construction, maintenance events and redistribution terms.

### Brazil — Apio
Request anonymized plant and exchanger scope, raw measured channels, missingness masks, estimated/smoothed values separately, model equations, constraints, covariance matrices, initialization, smoothing window, validation protocol and data-use terms.

## 6. Sources reviewed

- Algiers Eng 2025, DOI 10.3390/eng6050085: https://doi.org/10.3390/eng6050085
- Algiers SAGE 2025, DOI 10.1177/16878132251344071: https://doi.org/10.1177/16878132251344071
- Apio et al. 2023, DOI 10.1080/00986445.2023.2202316: https://doi.org/10.1080/00986445.2023.2202316
- Soares et al. 2025, DOI 10.34178/jbth.v8i4.523: https://doi.org/10.34178/jbth.v8i4.523

## 7. Final acceptance status

**CLOSED:** primary-source metadata cross-check; Algiers 2025 campaign lineage; identification of SAGE internal flow-range inconsistency; Brazil publication separation; source-level suitability ranking.

**OPEN:** raw data acquisition; author clarifications; Algiers flow/asset/unit reconciliation; Brazil model reproduction; temporal and external validation.

No raw historian data, synthetic records or graph-digitized time series were created in this audit.
