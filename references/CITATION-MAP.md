# Manuscript citation map

This file maps manuscript claims and dataset lineages to the stable keys in `references.bib`. It is a navigation aid, not a substitute for checking the cited page/table and exact claim support.

## Primary refinery heat-integration cases

| Manuscript use | BibTeX key | Source location / permitted use |
|---|---|---|
| Shiraz distillation stream table and exchanger schedule | `KhorshidiZareKhademi2016ShirazHEN` | Table I and exchanger schedule; source transcription and diagnostic reconciliation. No raw Historian claim. |
| Zawia naphtha reformer case and five-point ΔTmin grid | `EltnayEtAl2026ZawiaReformer` | Table 1, printed p. 28; seven-stream steady-state case, not raw timestamped Historian validation. |
| Zawiya CDU historical version and reported 2022 targets | `RahoumaKrirAbduallah2022ZawiaHEN` | Table 1, printed p. 6; Table 2, printed p. 13. Preserve C-1/C-2 enthalpy and total-utility inconsistencies; comparison-only. |
| Zawiya CDU intermediate publication version | `RashedEtAl2024ZawiaHEN` | Table 1, printed p. 112; matches the 2026 nine-stream table at displayed precision; same lineage, not independent replication. |
| Canonical Zawiya CDU PTA input and 2026 reported targets | `AliEtAl2026ZawiyaHEN` | Table 1 and Table 2; canonical 2026 stream-table reproduction. |

## PTA method and educational benchmarks

| Manuscript use | BibTeX key | Source boundary |
|---|---|---|
| Educational Problem Table Analysis benchmark | `NPTELProblemTableAnalysis` | Worked academic example; software benchmark only. |
| Pinch-analysis explanation and example | `CornellPinchAnalysis` | Educational method resource; not an industrial data source. |
| Literature HEN numerical benchmarks (modified Tjoe–Linnhoff Case Study 1 and simplified crude-oil preheat-train Case Study 2) | `XuEtAl2022ProcessesHENBenchmarks` | Xu et al. (2022), *Processes*, 10(8), 1459, Tables 2 and 4. Case 1 is attributed to Tjoe and Linnhoff and later modified by Li and Chang; Case 2 is attributed to Akpomiemie and Smith. Both are numerical reproduction benchmarks from one paper, not independent refinery sites or raw Historian validation. |

## Fouling and network-monitoring prior art

| Manuscript claim being bounded | BibTeX key | Why it is relevant |
|---|---|---|
| Constrained Kalman filtering for refinery HEN fouling monitoring | `ApioEtAl2023ConstrainedEKF` | Publisher abstract confirms application to an actual crude-distillation PHT using constrained Kalman filtering with smoothing. Full text remains inaccessible for direct equation/data comparison. The detailed 2020 dissertation chapter by the same lead author documents a likely shared five-exchanger Brazilian refinery case and 255-day PI ProcessBook series. Treat the pair as one likely case lineage, not independent site validations; do not claim the journal article's raw-data statement has been verified. |
| Public technical companion for Apio refinery HEN state estimation | `Apio2020KalmanStateEstimationThesis` | Full-text reviewed, Chapter 4. Brazilian CDU second preheat battery; only one of two mirrored branches is modeled, with five series counter-current exchangers. PI ProcessBook data: 255 days at 10-minute sampling; hot/cold temperatures and flow rates, but shell-side HE-2 temperatures unavailable. Model: transient energy balances/LMTD, CEKF plus backward RTS smoother, 15 states/equations, 8 output measurements, 19 inputs. Rf is an augmented constant parameter (dRf/dt=0), not a kinetic deposition/removal model; fluid properties held constant. No public raw historian export. Likely same case lineage as 2023 article. |
| Data-driven crude-oil exchanger fouling modelling | `DologluEtAl2023DataDrivenCrudeOil` | Expanded ScienceDirect indexed sections reviewed; complete chapter still inaccessible. One real-refinery PHT case with eight identical parallel multi-pass shell-and-tube exchangers (fouling on both sides); daily 15-day-ahead overall-heat-transfer-rate prediction from crude-planning, online and laboratory inputs. Eight predictors include 15-day lags of shell-side ΔT, overall heat-transfer rate and viscosity; 1/3/7/15-day viscosity rolling means; plus an unspecified cumulative-sum feature. MLR best among eight algorithms. Target is overall heat-transfer rate, not established direct measured Rf. Refinery identity, exchanger tags, pooling strategy, row count/cadence, split/leakage controls, numerical metrics and public raw data remain unknown. One refinery case, not eight independent sites. |
| Standalone exchanger xTH monitoring under temperature control | `PatilSrinivasanSrinivasan2022xTH` | Publisher record/abstract reviewed. Excess pressure-drop and excess thermal-load indicators under feedback control; illustrated on a cooler with tube-side utility and a heater with shell-side utility. Exact plant/simulation provenance and raw data are not established; methodological precursor to 2023 HEN extension, not a confirmed industrial historian dataset. |
| Dynamic refinery preheat-train modelling and optimization under fouling | `LozanoSantamariaMacchietto2022DynamicRefineryPreheat` | Full-text publisher text reviewed; *Heat Transfer Engineering* 43(15–16), pp. 1349–1364, DOI 10.1080/01457632.2021.1963537. Figure 6 gives the industrial network; Table 3 (downloadable CSV) gives equipment/fouling/cleaning specifications; Table 4 gives stream inlet/physical-property specifications; Figure 8 compares Model B and Model A furnace-inlet temperature. The separate refinery case has five exchanger units/four double-shell units represented as nine modeled sections and 1,240-day daily-average plant inlet measurements. The 37-exchanger/eight-HEN comparison uses Model-A-generated trajectories, not 37 plant datasets. Shares one industrial case lineage with the 2020 article. Table 3 CSV is not a historian download; no public row-level raw historian export located. |
| Closed-loop cleaning scheduling and control under fouling | `LozanoSantamariaMacchietto2020ClosedLoopCleaning` | Full text reviewed: *Processes* 8(12), 1623, DOI 10.3390/pr8121623. Section 6.1 (Case Study 2—Definition) and Figures 14–15 locate the industrial topology and measured daily-average inlet flow/temperature histories over 1,240 days; Appendix A, Tables A2–A3 locate equipment/fouling/aging and cost parameters. The paper explicitly says the closed-loop “plant” is simulated using the predictive model with deliberately modified fouling-deposition parameters (Section 2, before Section 3; Section 6.1, Figure 16). Thus measured inlet histories are not equivalent to a public row-level historian export or measured closed-loop output trajectory. Source wording says five inlet streams but parenthetically lists crude oil plus five recycle streams; count remains unresolved. The 2022 paper shares this case lineage. |
| Model-based foulant characterization with xTH | `PatilSrinivasanSrinivasan2022Characterization` | Separate 2022 companion article (DOI 10.1016/j.cherd.2022.07.011): estimates foulant thickness from excess pressure drop/mass-flow changes and conductivity from temperature measurements; two illustrative fouling configurations, reported scenario error <3%. No raw refinery historian data or independent field validation established in accessible record; do not confuse with 2022 monitoring paper DOI 10.1016/j.cherd.2022.02.032. |
| Network-level thermal/hydraulic performance monitoring | `PatilSrinivasanSrinivasan2023xTH` | Publisher record and indexed case-study/conclusion sections reviewed; extends xTH to exchanger interactions and normal/alert/alarm charts. Case studies use HEN-2 attributed to Smaïli et al. (2002), ten exchangers HX1–HX10, crude oil on tube sides, hot streams on shell sides, multiple flow/setpoint scenarios and 5% noise. Literature benchmark, not new refinery historian validation. Full numerical scenario matrix and data provenance remain unaudited. |
| Neural-network and gradient-boosting fouling detection in refinery preheat train | `UjevicAndrijicRimac2025DataDrivenFouling` | Full-text reviewed; one INA/MOL Rijeka AES exchanger, 61,170 five-minute rows, four crude batches and laboratory properties; clean-baseline LSTM/XGBoost/epsilon-NTU virtual sensing with calculated Rf; chronological 4,000/1,000 development plus 1,000-point deviation-detection segment; raw data on request only. Not a public raw dataset or multi-exchanger refinery validation. |
| Deposition/removal-informed hybrid temporal fouling estimation | `RenEtAl2025DepositionRemovalTemporal` | Publisher abstract/indexed snippets reviewed; PI-HTM combines deposition/removal physics, TCN-BiGRU, cleaning-triggered online adaptation, state-transition parameter updates and monotonicity constraints; three real-world datasets and reported R² values are abstract-level only. Full text and dataset lineage/access remain unverified. |

## Rules for use

1. Cite the source version that actually supplies the value used in a calculation.
2. When discussing the Zawiya discrepancy, cite all three publication versions as one lineage; do not count them as independent refinery cases.
3. A paper describing measured plant data does not prove that the raw data are accessible to this project.
4. Distinguish source-reported, transcribed, source-calculated and project-calculated values in both prose and tables.
5. The citation key must be traceable to a record in `references.csv`. Any incomplete record must be resolved before submission.
6. Re-check publisher metadata, page locations, reuse permissions and journal citation style at manuscript freeze.

## HEN synthesis formulation and computational implementation

| Manuscript use | BibTeX key | Source boundary |
|---|---|---|
| Classical heat-recovery-network structural optimization and superstructure context | `PapouliasGrossmann1983HeatRecoveryNetworks` | Foundational HEN synthesis literature; EXP-21E is a restricted feasibility superstructure, not a reproduction of the full structural optimization model. |
| Scientific computing implementation | `VirtanenEtAl2020SciPy` | Cite the SciPy software ecosystem used for numerical implementation. |
| HiGHS optimization solver method | `HuangfuHall2018ParallelDualRevisedSimplex` | Solver-method citation; cite alongside SciPy and the official HiGHS project where required. |

| PySCIPOpt Python interface used for alternative MILP backend | `MaherMiltenbergerPedrosoRehfeldtSchwarzSerrano2016` | Cite the modelling interface; pair with the report for the exact SCIP suite version. |
| SCIP Optimization Suite solver backend | `HojnyEtAl2025SCIP10` | Cite only if the runtime confirms SCIP 10.0; record the exact solver version in the EXP-21L output. |
| Canonical Zawiya CDU 2026 published stream table used in EXP-21E | `AliEtAl2026ZawiyaHEN` | Table 1, printed pp. 157–158; published stream data, not raw historian observations. |


| Data-driven crude-oil HEN fouling soft sensor | `MeiEtAl2023CrudeOilHENSoftSensor` | Abstract/metadata reviewed; online real-world HEN data, fouling soft sensing and future fouling prediction for cleaning schedule; R² around 0.90 reported. Plant identity, row-level data, sample cadence and overlap with other refinery datasets remain unverified. |

| Multi-period fouling prediction with cleaning-triggered online adaptation | `RenEtAl2026MultiPeriodCleaningAdaptation` | Publisher abstract/indexed sections reviewed; one industrial exchanger dataset and ConvBiLSTM-based cleaning-cycle adaptation; R² up to approximately 0.986. Same lead research group as Ren et al. 2025; dataset overlap is plausible but unverified. Do not count as an independent site without case-level matching. |

| Japanese refinery HEN plant-data lineage and fouling-management model | `KanshaEtAl2022JapaneseRefineryHENPlantData` | Full publisher PDF reviewed; four Japanese refinery companies and 31 exchanger/data cases across cases A–D; fouling resistance derived from U and related to cumulative processed volume. Mei et al. (2023) is a probable continuation/shared-data lineage due to overlapping authorship and topic, but exact row reuse is unconfirmed. |

| Rijeka refinery neural-network clean-baseline monitoring (online 2024; issue 2025) | `RimacUjevicAndrijic2024RijekaNeuralMonitoring` | Publisher abstract reviewed; same authors and INA/MOL Rijeka acknowledgment as the 2025 Sensors paper; clean outlet-temperature prediction, moving-window model and derived fouling resistance. Same site lineage, but exchanger/date-window/row-level overlap is unverified; do not count as a second independent site. |

| Crude-oil CFD weak-coupling solver and industrial validation | `FukumotoEtAl2025FoulingFOAM` | Publisher abstract states validation with industrial data from two refineries; acknowledgement credits member companies of the Society of Chemical Engineers, Japan Fouling Prevention Committee. This establishes a Japanese committee provider-pool link to the Kansha lineage, not identical plant/equipment/raw rows. Do not count as two new independent refinery datasets without case mapping. |
| Cleaning-aware multi-period industrial fouling prediction | `RenEtAl2026MultiPeriodCleaningAdaptation` | Publisher abstract/indexed sections reviewed; one industrial exchanger dataset and R²≈0.986. Shared lead authors with Ren 2025 but no plant, exchanger, cadence or time-window identity; possible overlap is unverified. |

| Tehran crude-oil pre-heater CFD plant-data case | `BayatEtAl2012CFDFoulingCrudePreheaters` | Direct source of the Tehran oil-refinery case reused in Fukumoto et al. (2025), as explicitly identified by Fukumoto reference [25] and Section 3.2. Bayat 2012 + Fukumoto Tehran case = one data/site lineage, not two independent sites. |

| Tehran refinery pre-heater process variables and derived fouling curve | `BayatEtAl2012CFDFoulingCrudePreheaters` | One shell-and-tube CDU pre-heater; article reports 618 tubes, 1 shell pass, 24 baffles; plant variables include both-side inlet/outlet temperatures, crude tube-side volumetric flow, composition and cumulative time over first three months after overhaul. Table 2 reports 490 K crude inlet, 538 K shell inlet, 0.79 m/s crude velocity and 455 W m⁻² K⁻¹ shell-side HTC. No historian row count/cadence/raw export or numeric Rf table; only derived plotted curve. Suitable for bounded literature comparison, not independent time-series validation. |

| Japanese crude-oil HEN plant-data management across four refinery companies | `KanshaEtAl2022JapaneseRefineryHENPlantData` | Publisher full text names Cosmo Oil, ENEOS, Idemitsu Kosan and Taiyo Oil; four anonymous refinery plants A-D contain 14/12/3/2 data sets (31 cases, not 31 sites). Target exchangers are the final exchangers before furnace. Rf is derived from U; authors use Rf≈1/U because U0/induction period is uncertain. Raw historian rows, timestamps and cadence are not public. |
| Japanese HEN fouling soft-sensor monitoring | `MeiEtAl2023CrudeOilHENSoftSensor` | Shares four core authors with Kansha 2022 and reports real industrial HEN data. Treat as probable shared research/data-source lineage; exact company, exchanger, date-window and row reuse are not verified. Do not add a separate independent-site count. |
| Anonymous Japanese refinery case for FoulingFOAM | `FukumotoEtAl2025FoulingFOAM` | One committee-member refinery, two exchangers A/B and one-year operating basis. Company identity and sampling details are withheld; foulant fractions were assumed from Tehran rather than measured. Could overlap one of Kansha 2022's four named-provider sites; identity match is unproven, so count as one unresolved candidate site, not a confirmed fifth site. |


| Industrial fouling dataset lineage and usability audit (2026-12-19) | `research-management/INDUSTRIAL-FOULING-DATASET-LINEAGE-MATRIX-2026-12-19.md` | Cross-publication mapping of refinery/site lineages, exchanger counts, time span/cadence disclosure, target derivation, raw-data access and permitted project use. Explicitly separates publication count, dataset count and independent-site evidence. |


| Ren et al. (2025) crude-oil fouling source datasets [39] and [40] | `RenEtAl2025DepositionRemovalTemporal` | Publisher preview confirms two crude-oil datasets are sourced from refs [39]/[40], but the accessible preview exposes only references [1]–[32] of 40. OUCI and RePEc metadata confirm article/reference count but did not expose the missing entries. Both source identities and any overlap with known refinery lineages remain unresolved; do not infer them from related Ren publications or citation numbering in other papers. |


| Rijeka 2022 NTU/NN/NFIR industrial fouling detection | `UjevicAndrijicEtAl2022RijekaNTUNFIR` | Publisher abstract and bibliographic record reviewed; continuous refinery-history temperatures/flows and INA/MOL Rijeka acknowledgment. Exchanger tag, row count, cadence, dates and raw data not disclosed in accessible record. Same Rijeka site lineage as the 2024-online/2025-issue and 2025 Sensors papers; exact row/exchanger overlap unverified. |
| Rijeka 2024-online/2025-issue neural preheat-train monitoring | `RimacUjevicAndrijic2024RijekaNeuralMonitoring` | Publisher abstract and bibliographic record reviewed; continuous process data plus laboratory crude properties, clean outlet-temperature prediction, moving-window NN and derived fouling resistance. Same INA/MOL Rijeka lineage; no public row-level data or exposed sample cadence/count in accessible record. |
| Rijeka 2025 single-exchanger six-channel time series | `UjevicAndrijicRimac2025DataDrivenFouling` | Full text reviewed; one 207 m² AES exchanger, six process channels (four terminal temperatures and two mass flows), 61,170 five-minute observations, four crude categories and laboratory density/BSW/asphaltene/nitrogen/salt/water properties. Short missing segments locally mean-imputed; raw data available on request only. Cp/enthalpy and synchronized property vectors are not established in the enumerated dataset. Rf is derived from clean-baseline versus actual U, not independently measured. |
| Lozano refinery 1,240-day daily-average operating history (shared 2020/2022 case) | `LozanoSantamariaMacchietto2020ClosedLoopCleaning`; `LozanoSantamariaMacchietto2022DynamicRefineryPreheat` | One hot-end refinery case: five exchanger units/nine shells, daily-average inlet-stream flow and temperature measurements over 1,240 days. 2020 simulated-plant trajectories use a predictive model with deliberately changed fouling parameters; 2022 37-exchanger/eight-HEN comparison uses synthetic Model-A trajectories. Appendix A/Table A2 and 2022 Tables 3–4 provide nominal geometry/model/stream-property specifications; Table 3 CSV is not historian data. No public row-level time-aligned historian export or full measured outlet/pressure matrix located. The papers are one industrial lineage. |


## Preem Lysekil and Swedish 212-stream refinery benchmark

| Manuscript use | BibTeX key | Source location / permitted use |
|---|---|---|
| Preem Lysekil whole-refinery inventory methodology and source-quality limitations | `PreemLysekilPinchAnalysis2013` | 2013 report Sections 2.1–2.2: snapshot provenance, estimation of missing flow/physical properties, stream-duty method, uncertainty sources and aggregate energy balance. The complete workbook is held by CIT Industriell Energi; do not claim it is publicly downloadable. |
| Selected Preem process-stream transcription | `PreemLysekilPinchAnalysisPartII2014` | 2014 report Tables 5 and 6: ICR 810 and MHC 240 stream descriptions, hot/cold classification, Tin, Ttarget and duty. These are selected unit tables, not the complete refinery inventory. |
| Swedish refinery 212-stream constrained heat-integration case | `SwedishRefinery212Streams2020` | 2020 Energies article: 90 cold + 122 hot streams; 1,226 MW cold duty and 1,372 MW hot duty. Use as an aggregate benchmark and for published system-aggregation constraints only; no complete 212-row stream table or raw historian export was located in the reviewed full text. Do not assume it is Preem Lysekil without primary-source proof. |


### Archived Preem transcription

| Dataset path | Source / permitted use |
|---|---|
| `datasets/Preem-LYR-2014/selected-streams-ICR810-MHC240.csv` | 31 rows transcribed from 2014 report Tables 5–6 (19 ICR 810; 12 MHC 240). Published Tin, target temperature and duty are preserved; apparent Cp-flow is explicitly derived and is not a measured physical property. See adjacent README for exclusions and limitations. |

| Preem Lysekil HCU published stream table and reconciliation case | `MurciaMayo2015PreemHCUReconciliation` | Appendix 9.1, Tables 9.1–9.2: 19 stream rows (including 810-5A/5B split) and 32 temperature variables/bounds. Use for bounded PTA/reconciliation reproduction, not historian or independent validation claims. |

| SOPC Suez ADU, two operating modes | `AboMousaEtAl2023SOPCSuezADU` | Actual industrial source identified as SOPC, Suez. Article references stream tables S1/S5 (T supply/target, Q, flow, Cp) but declares source data confidential; use published utility and HEN benchmark values only until supplement is obtained and verified. |
| Middle East Petroleum Refinery illustrative CDU | `HusseinEtAl2021MiddleEastPetroleumHEN` | Ten-exchanger HEN and published aggregate utility table; site identity is not proven to be SOPC. Keep as a separate unresolved refinery lineage. |

| Egyptian delayed-coker HEN revamp | AlazmiEtAl2024EgyptianDelayedCokerHEN | 2024 Thermal Science and Engineering Progress: 29 exchanger units and approximately 36 process streams; 4.72 MW hot-energy and 4.83 MW equivalent electricity savings are modeled revamp results. Use as a published HEN/process-integration benchmark only after source-faithful stream transcription. Refinery identity is undisclosed in the accessible record; do not merge with SOPC Suez. |
| Egyptian 100,000 bbl/day CDU and associated HEN | GadallaEtAl2015EgyptianCDUProcessSimulation | 2015 Energy: rigorous CDU/HEN model reported compared with actual plant operating parameters, product cuts and HEN details (maximum error 5%). Useful as prior art and a literature-model reconstruction candidate; no public raw historian export established. Refinery identity is not disclosed in accessible records; keep separate from SOPC and the 2024 delayed-coker case. |

Version note for Alazmi et al. (2024): the 15 May 2024 SSRN preprint reports rounded hot-energy/electricity savings of 4.8/4.8 MW, whereas the final journal record reports 4.72/4.83 MW. Use the final journal values in the manuscript and preserve the preprint values only as a version-history discrepancy.
| NRCan composite delayed-coker Pinch benchmark (2012) | NRCan2012CompositeDelayedCokerPinch | Official CanmetENERGY report: 18 exchanger/service records, utility segments, Pinch targets and cross-pinch summary. The source explicitly amalgamates four existing DCUs and is identical to none; use for deterministic Pinch regression only, not a single-refinery dataset or historian validation. See datasets/NRCan-Delayed-Coker-2012/README.md and transcribed CSVs. |


## Recent HEN monitoring, cleaning and super-targeting prior art (2023–2025)

| Manuscript use | BibTeX key | Source boundary |
|---|---|---|
| Measurement-aided fouling monitoring and optimal online cleaning schedule for a real-life refinery CDU HEN | `TrafczynskiMarkowskiUrbaniec2023CleaningScheduling` | Publisher abstract reports a 26-exchanger network and three years of historical operating records. Full text and raw-data availability were not verified in this review; do not imply project access to the underlying records. |
| Real-time refinery HEN leak monitoring using static/dynamic PCA and PLS | `MohammedBinShams2025LeakDetection` | Publisher abstract and data statement reviewed; data are available from the corresponding author on reasonable request, not as a public download. Leak detection is adjacent to, but distinct from, fouling estimation. |
| Stream-splitting/mixing-aware super-targeting and energy-capital trade-offs | `UlyevBoldyryevKuznetsov2023SuperTargeting` | Publisher abstract/indexed sections describe an ethylene-oxide process case and a stream splitting/mixing-aware pre-design method. It is not a refinery case and establishes prior art for super-targeting and split-stream analysis. |

## Classical pinch-design method

| Manuscript use | BibTeX key | Source location / permitted use |
|---|---|---|
| Established pinch-based HEN design context and distinction between thermodynamic targeting and network design | `LinnhoffHindmarsh1983PinchDesignMethod` | Linnhoff and Hindmarsh (1983), *Chemical Engineering Science*, 38(5), 745–763, DOI 10.1016/0009-2509(83)80185-7. Supports the established pinch/HEN design context; not a source for the project's own code implementation or results. |


## Verified source-page locator audit — 2026-12-20

| Source / claim family | Exact locator checked | Evidence and boundary | Audit status |
|---|---|---|---|
| Khorshidi, Zare & Khademi (2016), Shiraz distillation | **Table I, printed p. 1270**; printed p. 1269 identifies article and case context | Table I contains five hot and two cold streams with supply/target temperatures, FCP, tabulated Q and h. The text immediately before the table states that operating temperature/flow data were extracted and each stream duty was calculated. Treat Q as source-calculated from operating inputs, not an independently measured duty. | Locator verified in publisher-hosted PDF. |
| Ali et al. (2026), Zawiya CDU | **Table 1, printed pp. 157–158**; **Table 2, printed p. 163** | Table 1 supplies six hot and three cold stream data; Table 2 reports ΔTmin=20°C, QHmin=23,457.156 kW, QCmin=10,882.814 kW and maximum process heat recovery=47,800.391 kW. Direct cross-version audit shows its Ts/Tt/CP values match the 2022 and 2024 tables at displayed precision; its ΔH column matches the 2024 values and CP·|ΔT|, unlike the two material C-1/C-2 values printed in 2022. | Locator and reported values verified in full publisher PDF. |
| Rashed et al. (2024), Zawiya CDU | **Table 1, printed p. 112** (nine-stream table; PDF p. 10); publication pagination pp. 109–127. All nine stream rows match Ali et al. (2026), Table 1, printed pp. 157–158, at displayed precision. Its Ts/Tt/CP values also match Rahouma et al. (2022); the 2022 C-1/C-2 ΔH values are the material exception. | Overlapping authorship with Ali et al. (2026), same refinery case; treat as a version within one Zawiya lineage, not independent site validation. | Locator and nine-row numerical identity with Ali et al. (2026) verified in the publisher PDF; direct identity against the original 2022 table remains open. |
| Rahouma et al. (2022), Zawiya CDU | **Table 1, printed p. 6** (stream data); **Table 2, printed p. 13** (utility targets and total-utility row). The 2024/2026 papers identify the same Unit 10 CDU. | Ts/Tt/CP for all nine rows match the 2024/2026 versions at displayed precision; only the 2022 C-1/C-2 ΔH values materially conflict with CP·|ΔT|. QHmin=23,831.5 kW and QCmin=10,882.8 kW are retained as source-reported, not reproduced from the printed CP/T values. Table 2 total utility 34,340 kW also fails to equal its own QHmin+QCmin (34,714.3 kW). | Full PDF locator and cross-version row comparison verified. |
| Ujević Andrijić & Rimac (2025), Rijeka fouling monitoring | **Table 1, PDF p. 9** (exchanger geometry); **process-data description and Table 2, PDF p. 10** | One AES exchanger; one year of refinery production context, selected clean-to-shutdown interval; 5-minute sampling and 61,170 data points. Data Availability Statement, PDF p. 30: available on request from corresponding authors. Acknowledgment names INA/MOL-Refinery Rijeka. Not a public raw download. | Locator, sampling statement and access boundary verified in full open-access PDF. |
| Eltnay et al. (2026), Zawia reformer | **Table 1, printed p. 28** | Seven-stream input table (3 hot, 4 cold). At ΔTmin=25°C, source reports QHmin=4,450.09 kW and QCmin=3,932.73 kW; repository PTA gives 4,450.035 and 3,932.777 kW. The paper states actual operational/PFD inputs were used but does not publish raw timestamped historian records. | Full publisher PDF locator and table checked. |

### Explicit unresolved locator tasks

1. Complete row-level audit of all Supplementary Material numeric claims and substantive citations; this remains open.
2. Obtain an author-confirmed correction or original heat-balance workbook for Rahouma et al. (2022); no formal correction notice was located.
3. Confirm whether the 2024/2026 identical Zawiya CDU table reflects corrected transcription or a new operating-data campaign; the publications do not establish this independently.

**Evidence boundary:** source-page verification establishes where a publication reports a value; it does not independently validate the underlying plant measurement, prove raw-data accessibility, or establish independent refinery replication.


| Lozano-Santamaria & Macchietto (2020), industrial refinery preheat-train case | Section 6.1 (Case Study 2—Definition), including Figs. 14–15; Appendix A, Tables A2–A3 | Five exchanger units, four double-shell units represented as nine exchangers; measured plant inlet flow/temperature values are daily averages over 1,240 days. The paper explicitly says the actual plant in its closed-loop study is simulated using the predictive model with controlled parameter mismatch. Thus the 1,240-day measurements characterize inlet variability and parameter estimation; the closed-loop simulated plant trajectory is not a public 1,240-day raw Historian export. No row-level raw export is supplied by the article. | Section/figure/table locator verified in publisher full text; exact print-page number not recorded in this pass. |


### Cross-version exact-table match — Zawiya CDU

Rashed et al. (2024), Table 1 (printed pp. 112–113), and Ali et al. (2026), Table 1 (printed pp. 157–158), contain the same nine stream records (six hot, three cold) with matching Ts, Tt, CP and ΔH values in the publisher PDFs inspected. This is direct evidence of stream-table reuse across the 2024 and 2026 publications. Rahouma et al. (2022), Table 1 (printed p. 6), has the same nine stream IDs, Ts/Tt and CP values at displayed precision, but two material C-1/C-2 enthalpy-column conflicts. For C-1, CP·|ΔT|=19,308.096 kW versus the 2022 printed 17,296.8 kW; for C-2, CP·|ΔT|=51,529.608 kW versus 53,915.2 kW. The 2024/2026 enthalpy values (19,308.09 and 51,529.60 kW) agree with CP·|ΔT| to their printed precision. This pattern is consistent with a corrected/revised enthalpy column, not evidence of changed process temperatures/CP or a new measurement campaign; no author correction notice was found. The 2022 Table 2 (printed p. 13) reports QHmin=23,831.5 kW, QCmin=10,882.8 kW and total utility=34,340 kW, although the two utility targets sum to 34,714.3 kW. The 2022 QHmin is 374.344 kW above the PTA result from the common printed CP/T inputs (23,457.156 kW). Treat all three papers as one Zawiya CDU site lineage with distinct publication versions; preserve the 2022 source values rather than overwriting them.
