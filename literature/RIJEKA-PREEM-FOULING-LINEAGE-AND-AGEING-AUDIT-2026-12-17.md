# Cross-publication lineage and source-boundary audit — INA/MOL Rijeka and Preem/US deposit aging

**Audit date:** 2026-12-17  
**Scope:** Compare Rijeka publications (2022, 2024-online/2025-issue, 2025 Sensors), distinguish field evidence from modelled network studies, and re-audit the 2017 conference / 2018-2020 journal deposit-aging paper.  
**Disposition:** Publication lineage reviewed; no new raw Historian dataset acquired.

## 1. Executive findings

1. The 2022 Heat Transfer Engineering paper, the 2024-online/2025-issue Petroleum Science and Technology paper, and the 2025 Sensors paper all acknowledge INA/MOL Refinery Rijeka and use real plant-history measurements in their stated methods. They form one Rijeka publication family, not three proven independent refinery datasets.
2. The 2025 Sensors paper is the only one of these three for which the public record gives a detailed series boundary: one AES exchanger, six process channels, 61,170 observations at five-minute cadence, selected post-overhaul to next shutdown, slightly more than seven months. Raw data are available on request, not openly downloadable.
3. The 2022 paper's accessible abstract confirms continuously measured temperatures and flow rates from the refinery history database and compares NTU, neural networks and NFIR. It does not disclose the asset tag, cadence, row count or overlap with the later series.
4. The 2024-online/2025-issue paper describes continuously measured process data plus laboratory crude properties, neural-network clean-outlet prediction, derived fouling resistance and about 20% effectiveness decline. It acknowledges the same refinery. Public metadata/abstract do not establish its exact asset tag, sample count, time window or identity with the 2025 Sensors series. Shared source lineage is plausible, but row-level reuse is not proven.
5. The 2020 open-access paper Incorporating Deposit Ageing into Visualisation of Crude Oil Preheat Train Fouling is a modelled generic 22-shell preheat-train case study based on Panchal and Huang-Fu (2000), with modified stream conditions and assumed fouling/ageing scenarios. It is not a new independent plant Historian dataset.
6. The 2017 HEFC proceedings paper and its later journal version (online 2019; issue 2020) are two publication versions of the same two deposit-aging case studies: Preem Göteborg and one unnamed US refinery. They are not independent datasets.
7. A source-boundary discrepancy was identified in the US case: event E is dated 2008-10-28 to 2009-01-02, while Figure 6's displayed x-axis is described as ending around 2008-11-06 and the text says a plant shutdown occurred at end-2008. Retain the printed event date, but do not assume the plotted series covers the full cleaning interval or post-clean recovery.

## 2. Rijeka publication-family crosswalk

| Publication | Publicly supported plant/data facts | Missing for lineage | Current classification |
|---|---|---|---|
| Ujević Andrijić et al. (2022), DOI 10.1080/01457632.2021.2016149 | Acknowledges INA/MOL Rijeka; continuous temperatures and flow from refinery history database; NTU, NN and NFIR fouling detection | exchanger tag, exact dates, cadence, row count, data file, explicit relation to later publications | Real industrial source evidence; asset/time overlap unresolved |
| Rimac & Ujević Andrijić (online 2024; issue 2025), DOI 10.1080/10916466.2024.2399738 | Acknowledges INA/MOL Rijeka; continuous process data plus laboratory crude properties; NN clean-outlet predictions; derived Rf; about 20% effectiveness decrease | exact exchanger tag, geometry, cadence, row count, dates, split details, row overlap | Real industrial source evidence; linked research lineage plausible; exact overlap unresolved |
| Ujević Andrijić & Rimac (2025), DOI 10.3390/s25164936 | One AES exchanger; atmospheric residue / reduced crude; 61,170 × 6 at 5 min; post-overhaul to next shutdown; four anonymized crude types; raw data on request | raw historian, timestamps/tags, assay alignment, maintenance work orders, exact overlap with prior papers | Detailed single-exchanger source evidence; raw data not acquired |

### Lineage interpretation

- Common refinery acknowledgement establishes a shared plant/research context, not a shared equipment identity.
- The 2025 Sensors paper cites the 2022 NTU/NN/NFIR paper as prior methodology. That is method lineage, not proof that the same rows were reused.
- The 2024/2025 Petroleum Science & Technology paper and 2025 Sensors paper share authors, refinery acknowledgement and a similar reported effectiveness decline. This is a reason to suspect overlapping source campaign or asset context, but insufficient to assert identical rows.
- Until authors provide anonymized equipment tags, operating date ranges, data-export identifiers and row counts, use one linked Rijeka source-family cluster and do not count these publications as three independent datasets.
- The 2025 Sensors raw-data statement says data are available on request. No author contact or data transfer is claimed.

## 3. Rijeka methods: comparability and risks

### 2022 paper
The abstract describes continuously measured temperatures and flow rates, a semi-empirical NTU model, neural networks and a dynamic NFIR model. NFIR is used as a model-based check on the fouling-factor calculation. This is methodological triangulation within a study, not independent validation across plants. The abstract alone is insufficient to reconstruct cadence, train/test boundaries or an exact Rf series.

### 2024-online/2025-issue paper
The publisher abstract reports process measurements plus laboratory crude-property measurements, shell-and-tube neural networks and a moving-window NN. It reports approximately 97% correlation on training/test sets, MSE about 0.002/0.003, a gradual increase in inferred fouling resistance and about 20% effectiveness decrease. Rf is calculated from predicted clean versus measured dirty performance; it is not a direct sensor channel. The public abstract does not establish a new independent dataset or raw-data download.

### 2025 Sensors paper
The article specifies 61,170 five-minute points for a selected post-overhaul cycle and a six-channel process schema. It uses the first 5,000 points as an operator-informed initiation baseline and the next 1,000 to observe early divergence. The paper's own data availability statement is on-request. Its model-derived Rf and baseline assumptions remain dependent on the clean-state model. The expanded model/method review and arithmetic metric audit are stored beside the dataset.

### Required author crosswalk request
Ask for (a) anonymized exchanger equipment tags and geometry fingerprints; (b) start/end timestamps and timezone for every paper; (c) raw export row counts and stable export IDs; (d) whether the 2024/2025 and 2025 Sensors papers reuse any records; (e) whether the 2022 study uses the same exchanger; (f) exact clean/overhaul and shutdown boundaries; (g) permission for research use and redistribution. An anonymized stable crosswalk is sufficient; confidential refinery identifiers are not required.

## 4. 2020 deposit-ageing visualization paper — simulation boundary

Ishiyama, Pugh & Wilson (2020), DOI 10.1007/s41660-019-00104-8, is open access. It modifies the temperature-field-plot method to visualize coupled thermal and hydraulic fouling and ageing.

The paper explicitly says its network case study is based on the preheat train presented by Panchal and Huang-Fu (2000), with 22 individual shells in six groups. Stream inlet conditions are taken from that prior publication, except selected product temperatures are replaced with values the authors consider more realistic. Fouling and ageing are imposed through model equations and scenario parameters; a one-day computational step is used. It considers fast/slow ageing and high/low temperature sensitivity. The reported three-year network evolutions are model outputs, not three years of measured plant historian.

**Accept as:** open-access modelling methodology, thermo-hydraulic coupling, scenario generation and visualization reference.  
**Do not accept as:** measured refinery time-series, raw historian, independent industrial case, or validation target.

Important method implication: the paper shows that thermal fouling indicators can plateau or improve while hydraulic pressure-drop penalty continues to rise under ageing. Pressure-drop monitoring is therefore a critical feature for robust thermo-hydraulic fouling diagnosis. This is consistent with the Preem field study and highlights a weakness in the Rijeka six-channel public schema, which has no pressure-drop channel.

## 5. 2017 HEFC / 2018-2020 journal deposit-aging paper — source and data QA

Primary conference paper: Ishiyama et al. (2017), Quantifying Implications of Deposit Aging from Crude Refinery Preheat Train Data, HEFC 2017. Journal version: Heat Transfer Engineering 41(2), 115–126; DOI 10.1080/01457632.2018.1522072 (published online 2019; issue 2020). These are versions of the same case studies, not separate datasets.

### Preem Göteborg case
- Three exchanger groups: E45, E5AB and E50ABC; crude on tube side.
- Temperature, flow and gauge-pressure monitoring; pressure drop used to infer deposit thickness and thermal/hydraulic properties.
- E45 period A: 2015-08-09 to 2015-09-03; period B: 2015-09-25 to 2015-10-07.
- Pressure-drop uncertainty is assumed ±10%; roughness sensitivity uses 43 and 200 μm.
- Rf, deposit thickness and effective conductivity are calculated/inferred, not directly measured. The paper states the deposits were not analyzed; physical confirmation of ageing would require deposit sampling or laboratory tests.
- During period B, deposit thickness is nearly constant while Rf decreases and effective conductivity increases; the fitted ageing model gives an initial deposit age of about 20–23 days and k_a 0.04–0.07 day^-1. These are fitted estimates, not direct age measurements.

### Unnamed US refinery case
- One exchanger downstream of the desalter; monitoring collected over three years; data reconciliation generated performance plots.
- Some bypass actions were not recorded and were excluded from calculations. This makes the event history incomplete.
- Cleaning events A–E are transcribed in datasets/industrial-refinery-fouling/PREEM-US/us-refinery-cleaning-events.csv.
- Event E is printed as 2008-10-28 to 2009-01-02, while Figure 6's time axis is described as ending around 2008-11-06 and a plant shutdown is stated at end-2008. This does not prove the date is wrong; it means the plotted trend cannot be assumed to show the full event or the post-clean recovery. Keep the table date unchanged and flag the boundary.
- Repeated gas-oil washes B/C/D are associated by the authors with increasing post-clean residual Rf and declining cleaning effectiveness. Without raw data and bypass records this cannot be independently re-evaluated.

### Data boundary and acceptance
The paper's figures show derived Rf, U, thickness and conductivity. They are not raw Historian exports. No cadence, raw timestamps, full tag dictionary or raw quality flags are published. The Preem and US cases are distinct sites; do not combine them. The 2017 conference and journal versions are not independent copies of the data.

**Accepted:** real industrial monitoring-derived deposit-aging evidence, Preem operating summaries, and US cleaning-event dates with source qualifications.  
**Not accepted:** raw time-series training data, directly measured Rf/thickness/conductivity, complete maintenance history, or independent row-level validation.

## 6. Cross-dataset implications for the research design

1. Build separate evidence layers: raw process measurements; laboratory assays; reconciled/cleaned measurements; derived thermal/hydraulic indicators; model outputs; cleaning/maintenance events.
2. Do not train on digitized curves as if they were raw measurements. If figures are digitized later, mark each point digitized_from_figure, preserve pixel-to-axis calibration and uncertainty, and never merge it with raw records.
3. Use event-aware temporal splits and test across exchanger/site only after the underlying asset/campaign identities are known.
4. Include pressure drop and operating-condition context wherever possible; temperature/flow-only monitoring cannot fully validate hydraulic ageing effects.
5. Keep the Preem and US 2018 cases, the Rijeka publication family, and the 2020 generic simulated network as separate evidence clusters.
6. The strongest acquisition opportunities remain: (a) Rijeka 61,170×6 five-minute historian plus assay/event mapping; (b) Preem E45 raw temperature/flow/pressure series and crude-blend classes; (c) US three-year raw performance series plus full bypass and cleaning logs.

## 7. Sources

- Ishiyama et al. (2017 conference paper; journal version 2020), DOI 10.1080/01457632.2018.1522072: https://doi.org/10.1080/01457632.2018.1522072
- Open conference PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/02_Ishiyama_Quantifying-Implications-of-Deposit-Aging-from-Crude.pdf
- Ishiyama, Pugh & Wilson (2020), DOI 10.1007/s41660-019-00104-8: https://doi.org/10.1007/s41660-019-00104-8
- Ujević Andrijić et al. (2022), DOI 10.1080/01457632.2021.2016149: https://doi.org/10.1080/01457632.2021.2016149
- Rimac & Ujević Andrijić (online 2024; issue 2025), DOI 10.1080/10916466.2024.2399738: https://doi.org/10.1080/10916466.2024.2399738
- Ujević Andrijić & Rimac (2025), DOI 10.3390/s25164936: https://doi.org/10.3390/s25164936

## 8. Final status

**CLOSED:** public-source lineage review, case separation, model-vs-measurement classification and source-boundary discrepancy identification.  
**OPEN:** raw data acquisition, exact Rijeka asset/time-window crosswalk, Preem/US Historian access, missing bypass logs, maintenance records and written data permissions.
