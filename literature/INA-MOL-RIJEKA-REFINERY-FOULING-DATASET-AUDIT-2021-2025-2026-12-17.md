# INA/MOL Rijeka refinery — industrial exchanger fouling evidence audit (2021–2025)

**Audit date:** 2026-12-17  
**Scope:** Publicly documented studies acknowledging INA/MOL Refinery Rijeka; source-level evidence review, lineage control and data-acquisition status.  
**Disposition:** Industrial evidence accepted; underlying operational data not yet acquired.

## 1. Executive result

The public literature identifies a real refinery operating-data family associated with INA/MOL Refinery Rijeka, Croatia. The strongest quantified public record is Ujević Andrijić and Rimac (2025), *Sensors* 25(16), 4936, DOI [10.3390/s25164936](https://doi.org/10.3390/s25164936).

The 2025 study reports:
- one industrial shell-and-tube exchanger in a CDU preheat-train context;
- a one-year plant-history window containing two production periods separated by an overhaul;
- one selected post-overhaul operating cycle with **61,170 process records**, sampled every **5 minutes**, representing slightly more than seven months of operation;
- six process channels: hot inlet/outlet temperatures, cold inlet/outlet temperatures, and hot/cold mass flow rates;
- laboratory crude-property measurements for four anonymized crude categories A–D;
- a separate clean/initiation phase of 5,000 records and a 1,000-record blind-test phase;
- source data availability **on request from the corresponding authors**, not as an open downloadable CSV.

The study is a high-value refinery fouling time-series reference, but the raw data are not in the public paper archive. The article's full PDF is already preserved in the repository under `datasets/raw-public-binaries/Papers/Rijeka-fouling-2025/sensors-25-04936.pdf`; this is the publication binary, not the historian dataset.

## 2. Primary source — 2025 Sensors study

Ujević Andrijić, Ž.; Rimac, N. (2025). “Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting.” *Sensors*, 25(16), 4936. DOI: https://doi.org/10.3390/s25164936.  
Publisher full text: https://www.mdpi.com/1424-8220/25/16/4936  
Publisher PDF: https://www.mdpi.com/1424-8220/25/16/4936/pdf

### 2.1 Plant and asset boundary

The paper acknowledges experts from INA/MOL-Refinery Rijeka. It describes an industrial CDU preheat-train exchanger; the public article does not provide the refinery equipment tag or an openly usable plant-wide HEN connectivity map.

Reported exchanger details:
- TEMA AES, Class R;
- horizontal shell-and-tube;
- hot side: atmospheric residue;
- cold side: reduced crude after flash column;
- heat-transfer area: 207 m²;
- 556 tubes; tube length 4,877 mm; outside diameter 25.4 mm;
- one shell pass and two tube passes;
- 13 baffles at 250 mm spacing;
- mean temperature correction factor F approximately 0.985.

Do not infer that this one exchanger represents the entire refinery network.

### 2.2 Process data inventory

| Field | Source statement |
|---|---|
| Source | Plant history database |
| Overall source window | One year of refinery production, two regular-production periods separated by an overhaul |
| Selected model/deployment window | Immediately after overhaul/cleaning through next process shutdown |
| Selected record count | 61,170 |
| Sample interval | 5 minutes |
| Approximate operating duration | Slightly more than 7 full months |
| Process variables | Six: four inlet/outlet temperatures and two mass-flow rates |
| Laboratory data | Density, BSW, asphaltenes, nitrogen, salt and water content |
| Crude identities | A, B, C, D; anonymized |
| Data access | Available on request from corresponding authors |

The six process channels are:
1. hot-flow inlet temperature (T_{H,i});
2. hot-flow outlet temperature (T_{H,o});
3. cold-flow inlet temperature (T_{C,i});
4. cold-flow outlet temperature (T_{C,o});
5. cold-flow mass flow (dot m_C);
6. hot-flow mass flow (dot m_H).

The paper reports four crude types; C and D are blends containing crude A. Laboratory properties are measured for the studied crude oils, but the public article does not provide the complete timestamp-aligned laboratory sample file.

### 2.3 Data preparation and modelling facts

- Short, local missing segments were filled using a local-window mean. The raw missingness mask and exact imputation positions are not provided in the paper.
- The authors visually/statistically reviewed trends and explicitly caution that some visually sharp changes are genuine process events, not outliers.
- The first 5,000 observations after cleaning are treated as the initiation/clean reference phase, based on operator discussions.
- The next 1,000 records form a blind-test phase.
- LSTM and XGBoost models predict outlet temperatures; measured-versus-predicted performance is used to infer fouling.
- The clean/dirty overall heat-transfer coefficients and (R_f=1/U_{dirty}-1/U_{clean}) are calculated quantities, not direct fouling sensors.
- Reported effectiveness decline is about 20% over the studied fouled period.
- The article estimates approximately 175 tonnes of additional CO₂ and EUR 12,000 economic loss over two months for the fouled exchanger. These are study-derived estimates, not directly measured emissions or audited financial loss.

### 2.4 Scientific QA cautions

1. The 5-minute data are real plant records, but they remain unavailable for independent row-level validation.
2. The first 5,000 records are assumed to represent a clean/initiation phase; this is based on operator knowledge and must be checked against the actual maintenance/commissioning record if data are obtained.
3. Local mean imputation can smooth short transients. Any reproduction must preserve original missing values, imputation flags and a sensitivity comparison with no-imputation/forward-model approaches.
4. Crude assay measurements need timestamps, sample IDs and blend mapping before joining to 5-minute process data. Do not forward-fill laboratory properties without an explicit sampling/hold assumption.
5. A 1,000-record blind test is a short horizon relative to the full operating cycle; deployment evaluation should also use strictly chronological, event-aware testing.
6. The source equations define (R_f) from inferred clean and measured dirty heat-transfer coefficients. It is a model-derived label and inherits uncertainty from Cp, flow, area, correction factor, LMTD and clean baseline.
7. The article's reported one-year total source window must not be confused with the selected 61,170-record post-overhaul dataset.
8. The plant-wide number of exchangers and network connectivity are not established by this single-exchanger study.

## 3. Related INA/MOL Rijeka publications — lineage, not automatic independent datasets

### 3.1 2022 publication (online 2021)

Ujević Andrijić, Ž.; Bolf, N.; Rimac, N.; Brzović, A. “Fouling Detection in Industrial Heat Exchanger Using Number of Transfer Units Method, Neural Network, and Nonlinear Finite Impulse Response Models.” *Heat Transfer Engineering*, 43(21), 1852–1866. DOI: https://doi.org/10.1080/01457632.2021.2016149.

The authors acknowledge INA/MOL-Refinery Rijeka and describe continuously measured plant-history temperatures and flow rates, comparing NTU, neural-network and NFIR methods. The accessible abstract does not establish the exact exchanger tag, sampling cadence, row count or whether the 2021 records overlap with the 2025 61,170-row dataset.

**Lineage decision:** same refinery-affiliation family; exact asset and time-window overlap unresolved. Do not add its reported results as a second independent plant dataset or merge its records with the 2025 series.

### 3.2 2025 Petroleum Science and Technology publication

Rimac, N.; Ujević Andrijić, Ž. “Monitoring of heat exchangers in preheat trains using neural networks.” *Petroleum Science and Technology*, 43(19), 2609–2627. DOI: https://doi.org/10.1080/10916466.2024.2399738.

The article acknowledges INA/MOL-Refinery Rijeka and reports continuously measured process data plus laboratory crude properties, neural-network outlet-temperature prediction and a roughly 20% effectiveness decrease. It may be related to the 2025 Sensors study, but the accessible record does not prove identical exchanger tags, rows or operating periods.

**Lineage decision:** probable shared research/plant context; exact dataset reuse unresolved. Treat as a linked publication, not a new independent refinery or a second raw-data acquisition.

## 4. Relationship to existing Preem records

The repository already contains:
- `datasets/Preem-LYR-2013/`;
- `datasets/Preem-LYR-HCU-2015-transcription/`;
- `datasets/industrial-refinery-fouling/PREEM-US/`;
- related source PDFs and a Preem LYR data request.

Preem and INA/MOL Rijeka are different refinery/operator contexts. They may be compared as separate industrial case families, but not merged into a single plant dataset. Keep each refinery, exchanger tag, source publication, time window and measurement lineage distinct.

## 5. Data availability and acquisition status

**Acquired:**
- public 2025 Sensors article and PDF;
- source-reported geometry and process variable inventory;
- source-reported sample count, cadence, operating window description and model workflow;
- related 2022 and 2025 publication metadata and abstracts.

**Not acquired:**
- 61,170 × 6 raw historian CSV;
- timestamps/time zone and raw tag names;
- missingness/outlier masks and exact preprocessing script;
- timestamped crude laboratory assays and sample-to-blend alignment;
- full exchanger tag, complete design datasheet and plant-wide HEN topology;
- cleaning/overhaul work orders and exact event dates;
- raw data underlying the 2021 and 2025 Petroleum Science & Technology publications;
- written redistribution permission.

The 2025 article's data availability statement says data are available on request from corresponding authors. No author contact or data transfer is claimed in this audit.

## 6. Research use and acceptance

**Accepted as:** source-attributed, real industrial single-exchanger fouling evidence; high-value data-acquisition target; method and feature-schema reference.

**Not accepted as:** raw local dataset; full-refinery 11/26-exchanger HEN; independently validated row-level time series; direct measured (R_f); or an additional independent dataset for each related publication.

Recommended acquisition priority is high because the stated 61,170 records at 5-minute resolution could support temporal fouling detection, model drift and cleaning-cycle studies if access is granted.

## 7. Primary references

- 2025 Sensors article: https://doi.org/10.3390/s25164936
- 2025 Sensors full text: https://www.mdpi.com/1424-8220/25/16/4936
- 2022 Heat Transfer Engineering: https://doi.org/10.1080/01457632.2021.2016149
- 2025 Petroleum Science & Technology: https://doi.org/10.1080/10916466.2024.2399738
- CroRIS record for 2025 article: https://www.croris.hr/crosbi/publikacija/prilog-casopis/844435

## 8. Audit status

**CLOSED for public-source review and lineage classification.**  
**OPEN for raw data acquisition, asset crosswalk, laboratory/process timestamp alignment, maintenance-event validation and permission.**


## 9. Independent technical-method audit (2026-12-17)

The full 2025 publisher article was re-checked against the repository's evidence register. Confirmed details and reproduction constraints:

- The selected 61,170-row / 5-minute cycle begins immediately after overhaul/cleaning and ends at the next shutdown. The article describes a wider one-year history with two production periods separated by overhaul; the selected cycle is not a continuous full-year record.
- The 5,000-point initiation/clean baseline (about 2.5 weeks) is an operator-informed assumption. The next 1,000 observations are used to watch early divergence; the paper explicitly distinguishes this from conventional independent test-set accuracy assessment.
- The rest of the selected series is used for deployment/trend monitoring. No independent refinery, exchanger or external validation series is reported.
- Short local missing segments were mean-imputed, but the raw missingness mask, exact imputation windows and un-imputed series are not publicly supplied.
- Laboratory properties include density, BSW, asphaltenes, nitrogen, salt and water. A public machine-readable timestamp/sample-ID alignment to the five-minute historian is not supplied.
- Fouling resistance is inferred from dirty and model-predicted clean overall heat-transfer coefficients; it is not a direct sensor measurement.
- The article presents both hot- and cold-side heat-balance equations, but the raw paired values needed to independently reconcile Q_H and Q_C across all rows are unavailable. The public record does not support a validated exchanger energy balance.
- The effectiveness derivation sets C_min = m_H c_p,H. This case-specific choice must be checked against both heat-capacity rates if data are obtained; it is not a general identity.
- Reproducing row-level U and R_f requires Cp, geometry, correction factor and LMTD inputs. Although exchanger geometry and mean F≈0.985 are reported, a complete row-level property/historian file is not public.
- The approximate 175 t CO2 and EUR 12,000 impact uses assumed 95% furnace efficiency and assumed fuel-gas composition, calorific value and emission factor; it is a scenario estimate, not direct stack measurement or audited financial loss.

**Disposition remains:** high-value industrial single-exchanger source evidence and acquisition target; not a local raw dataset, not independent temporal/external validation, and not a validated heat-balance dataset. The 16 evidence rows pass structural/provenance checks only.

## 10. Expanded cross-publication lineage review (2026-12-17)

A new comparative audit is available at [RIJEKA-PREEM-FOULING-LINEAGE-AND-AGEING-AUDIT-2026-12-17.md](RIJEKA-PREEM-FOULING-LINEAGE-AND-AGEING-AUDIT-2026-12-17.md).

Key clarification:
- The 2022, 2024-online/2025-issue and 2025 Sensors publications all acknowledge INA/MOL Rijeka and use real operating-data methods, but they are one linked publication family, not three proven independent datasets.
- The 2025 Sensors study alone gives a detailed public data boundary (61,170 × 6 at five-minute cadence); exact asset/time overlap with earlier papers remains unresolved.
- The 2020 deposit-ageing visualization paper is a generic 22-shell simulated network based on Panchal and Huang-Fu (2000), not another plant Historian dataset.
- The 2017 HEFC and journal versions of the Preem/US deposit-aging work are one case-study source family. The US event-E date versus Figure 6 time-axis boundary is flagged in the Preem/US QA report; no date was corrected.
