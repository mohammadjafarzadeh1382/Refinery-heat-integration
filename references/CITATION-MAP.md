# Manuscript citation map

This file maps manuscript claims and dataset lineages to the stable keys in `references.bib`. It is a navigation aid, not a substitute for checking the cited page/table and exact claim support.

## Primary refinery heat-integration cases

| Manuscript use | BibTeX key | Source location / permitted use |
|---|---|---|
| Shiraz distillation stream table and exchanger schedule | `KhorshidiZareKhademi2016ShirazHEN` | Table I and exchanger schedule; source transcription and diagnostic reconciliation. No raw Historian claim. |
| Zawia naphtha reformer case and five-point ΔTmin grid | `EltnayEtAl2026ZawiaReformer` | Published seven-stream table; steady-state case, not raw timestamped Historian validation. |
| Zawiya CDU historical version and reported 2022 targets | `RahoumaKrirAbduallah2022ZawiaHEN` | Table 1 and reported targets; preserve C-1/C-2 inconsistency, comparison-only. |
| Zawiya CDU intermediate publication version | `RashedEtAl2024ZawiaHEN` | Nine-stream table; corroborates same lineage, not independent refinery replication. |
| Canonical Zawiya CDU PTA input and 2026 reported targets | `AliEtAl2026ZawiyaHEN` | Table 1 and Table 2; canonical 2026 stream-table reproduction. |

## PTA method and educational benchmarks

| Manuscript use | BibTeX key | Source boundary |
|---|---|---|
| Educational Problem Table Analysis benchmark | `NPTELProblemTableAnalysis` | Worked academic example; software benchmark only. |
| Pinch-analysis explanation and example | `CornellPinchAnalysis` | Educational method resource; not an industrial data source. |

## Fouling and network-monitoring prior art

| Manuscript claim being bounded | BibTeX key | Why it is relevant |
|---|---|---|
| Constrained Kalman filtering for refinery HEN fouling monitoring | `ApioEtAl2023ConstrainedEKF` | Publisher abstract confirms application to an actual crude-distillation PHT. Publisher full text was not accessible in this audit; detailed technical assessment is based on the related 2020 Apio dissertation, Chapter 4. Do not claim access to raw historian data. |
| Public technical companion for Apio refinery HEN state estimation | `Apio2020KalmanStateEstimationThesis` | Full-text reviewed: five exchangers; 255 days of OSIsoft PI ProcessBook data at 10-minute sampling; 15 states/equations, 8 output measurements and 19 inputs; CEKF with backward RTS smoothing; Rf is modelled as a constant state (dRf/dt=0), not a deposition/removal kinetic model. Underlying row-level PI series is not publicly attached. Likely same case lineage as the 2023 article; do not count as a second industrial dataset. |
| Data-driven crude-oil exchanger fouling modelling | `DologluEtAl2023DataDrivenCrudeOil` | Expanded ScienceDirect indexed sections reviewed; complete chapter still inaccessible. One real-refinery PHT case with eight identical parallel multi-pass shell-and-tube exchangers (fouling on both sides); daily 15-day-ahead overall-heat-transfer-rate prediction from crude-planning, online and laboratory inputs. Eight predictors include 15-day lags of shell-side ΔT, overall heat-transfer rate and viscosity; 1/3/7/15-day viscosity rolling means; plus an unspecified cumulative-sum feature. MLR best among eight algorithms. Target is overall heat-transfer rate, not established direct measured Rf. Refinery identity, exchanger tags, pooling strategy, row count/cadence, split/leakage controls, numerical metrics and public raw data remain unknown. One refinery case, not eight independent sites. |
| Standalone exchanger xTH monitoring under temperature control | `PatilSrinivasanSrinivasan2022xTH` | Publisher record/abstract reviewed. Excess pressure-drop and excess thermal-load indicators under feedback control; illustrated on a cooler with tube-side utility and a heater with shell-side utility. Exact plant/simulation provenance and raw data are not established; methodological precursor to 2023 HEN extension, not a confirmed industrial historian dataset. |
| Dynamic refinery preheat-train modelling and optimization under fouling | `LozanoSantamariaMacchietto2022DynamicRefineryPreheat` | Full-text reviewed: Model A (2D distributed) vs Model B (1D radially distributed/axially lumped); Ebert–Panchal deposition/removal; 37 exchangers across eight networks for model comparison; separate five-exchanger real-refinery hot-end case with 1,240 daily-average plant measurements; one-year simultaneous cleaning/flow-split optimization and Model-A simulation check. No row-level public historian export located in reviewed article material. This rules out first-of-kind claims for dynamic refinery fouling models or cleaning/flow optimization. |
| Closed-loop cleaning scheduling and control under fouling | `LozanoSantamariaMacchietto2020ClosedLoopCleaning` | Full-text reviewed: develops schedule-instability metrics (allocation, sequence and timing) and compares terminal-cost, frozen-decision and schedule-change-penalty strategies in closed-loop NMPC; includes an industrial refinery case with nine exchanger shells over a 1,240-day horizon. Appears to share the industrial case lineage of the 2022 dynamic-model paper; do not count as an independent refinery dataset. |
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
