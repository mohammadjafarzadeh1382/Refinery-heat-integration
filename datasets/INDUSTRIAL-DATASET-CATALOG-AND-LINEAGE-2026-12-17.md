# Industrial refinery fouling dataset catalog and lineage register

**Version:** 1.0  
**Audit date:** 2026-12-17  
**Repository:** Japharzadeh/Refinery-heat-integration  
**Scope:** Publicly described industrial crude-oil refinery fouling and preheat-train records.  
**Status:** Source-evidence catalog. It is not a declaration that the raw data have been acquired.

## 1. Counting rules and evidence taxonomy

Five counting units must remain distinct:

1. Publication (paper, thesis, abstract).
2. Plant/site (refinery or industrial site).
3. Process application (CDU preheat train, DHP train, battery or other process boundary).
4. Asset/cycle (exchanger, exchanger shell/battery, operating run or cleaning-to-cleaning cycle).
5. Dataset/record (timestamped row-level file or source-reported sequence/case).

A publication can reuse an existing dataset; one paper can describe several sites; a paper may report multiple case series without disclosing their raw rows. A 31-case table is not automatically 31 independent files, and a deployment footprint of more than 20 units is not a raw-dataset count.

Evidence classes:
- **M — measured:** instrument, historian or DCS values such as temperatures, flows, pressures and event timestamps.
- **R — reconciled:** values reconstructed or adjusted through data reconciliation, heat/mass balance or estimators.
- **D — derived:** calculated U, duty, LMTD, Rf, effectiveness, deposit thickness or thermal conductivity.
- **S — simulated:** model-generated trajectories, synthetic data and counterfactual cleaning schedules.
- **P — plotted/published only:** curves, tables and aggregate statistics, not row-level machine-readable data.

A process-derived fouling resistance is not a direct sensor measurement of deposit mass, thickness or resistance. Its equation, clean reference, units and uncertainty must be retained.

“Not public / not acquired” means that no row-level raw file with a verified lawful reuse basis has been received in this audit. It does not mean that plant measurements did not exist.

## 2. Canonical industrial evidence-family register

The DF identifiers below are local tracking IDs for evidence families or process applications. They are not external dataset IDs and do not claim statistical independence.

| ID | Site and physical boundary | Main publications and lineage | Time span / reported scale | Measured inputs (M) | Derived targets / outcomes (D or S) | Raw-data status | Independence and validation judgement |
|---|---|---|---|---|---|---|---|
| **DF-01** | INA/MOL Rijeka; one horizontal TEMA AES Class R CDU preheat exchanger, 207 m² | 2025 Sensors; related 2022 HTE, 2022 E005A/E005B abstract, 2024-online/2025 PST paper and Vretenar 2024 thesis | 61,170 observations at 5-min cadence; >7 months in one selected post-overhaul cycle within a year of history | Six process signals: hot/cold inlet/outlet temperatures and hot/cold mass flow; laboratory crude properties collected | Clean virtual-sensor outlet temperatures; Uclean, Ufouled, Rf=1/Ufouled−1/Uclean and effectiveness decline | Raw historian file not openly downloadable; described as available on request; no receipt or permission | One potentially overlapping Rijeka evidence family. Multiple papers/thesis must not be counted as independent datasets. Exact row/tag overlap remains open. |
| **DF-02** | Polish CDU preheat network; 26 shell-and-tube floating-head exchangers, 220 kg/s crude throughput, about 150 MW; equipment E-01…E-26; 2018 monitors E05/E09/E25 | Markowski & Trafczynski 2011; Trafczynski et al. 2018, 2021, 2023; Markowski et al. 2022 | 2018: two operating windows 2006-08-15–2009-05-07 and 2009-06-10–2011-10-04 for E05/E09/E25. 2021/2023: one shared three-year 26-HX archive; exact calendar dates not stated | Plant temperatures, flow and process variables; exchanger geometry and properties | Calculated U and measurement-aided inferred Rf; 2021/2023 hypothetical and optimized cleaning schedules | No raw 26-HX historian file, complete tag dictionary, date crosswalk or reuse licence | High-confidence same physical Polish CDU/network family across 2011/2018/2021/2023. 2021 and 2023 are one dataset, not two. Exact row/date overlap of 2018 and later 3-year archive unresolved. 2022 case remains model-based absent asset proof. |
| **DF-03** | Unnamed refinery hot-end HEN; five exchangers, four double-shell units, nine shell-level model units | Lozano-Santamaria & Macchietto 2020 Processes; 2021-online/2022-issue HTE assessment; related 2019/2020 online scheduling work; underlying Coletti 2010 thesis and Lanchas-Fuentes et al. 2016 | 1,240 daily-average measurements over 1,240 days; exact calendar dates and raw file not disclosed | Plant flow rates and stream temperatures; crude/recycle inlet conditions | Simulated/estimated U, fouling/deposition states, cleaning and flow-control trajectories | Published plots and model parameters only; no verified raw CSV or data-use licence | One 1,240-day measurement family reused in related model papers. Separate from Polish DF-02. Coletti thesis validates models against four units in two refineries; exact overlap with this series requires confirmation. |
| **DF-04** | Tehran Oil Refinery southern CDU; one industrial preheater comprising two 6-m shells in series | Kashani et al. 2012 | About six months / 185 relative days; 2-hour sampling; exact row count and absolute dates not stated | Five DCS signals: shell/iso-feed inlet/outlet T, tube/crude inlet/outlet T and tube-side crude volumetric flow | ANN target is calculated combined tube/shell Rf from process/thermal variables | No row-level DCS file, absolute timestamps, full tag dictionary or permission | One distinct Tehran field-data family. Two-day welding shutdown is not cleaning; two-day iso-feed flow sensor gap must remain a missingness flag. |
| **DF-05** | Anonymized Malaysian refinery; one modeled exchanger from an 11-HX, 66.5-MW crude preheat train | Radhakrishnan et al. 2007 | Data A: 996 daily averages ×44 variables, 2002-05-20–2005-02-16. Data B: 2005-02-17–2005-06-09; row count unknown | 42 candidate process/crude-property inputs plus two outlet-temperature outputs; flow, temperature, crude assay, blend and metal/property features | Outlet temperatures predicted; efficiency derived as Udirty/Uclean; maintenance performance inferred thermally | No raw CSV, Data B row count, tag dictionary or licence | One industrial case. 63 PCA outliers removed, 933 retained. Random 50/40/10 split is not chronological. Later drift and incomplete hot-melting cleaning reset are documented. |
| **DF-06** | Four anonymized Japanese refinery sites A–D; final/high-temperature shell-and-tube exchangers before furnace; data contributors Cosmo Oil, ENEOS, Idemitsu Kosan, Taiyo Oil | Kansha et al. 2022; possibly related Mei et al. 2023 IEEE soft sensor | 31 source-reported operating datasets: A=14, B=12, C=3, D=2. These are not row counts; cadence, row counts and dates are not stated | Temperatures, flows and cumulative crude volume since previous cleaning | U=Q/(A·LMTD); Rf conventionally 1/U−1/U0, with alternate Rf≈1/U; linear Rf=aPsum+b | No raw historian file, row manifest, tag dictionary or licence | Four refinery case groups in one multi-company publication; not 31 independent refineries. Cleaning-timing validation only on seven threshold-crossing records from site A. 2023 overlap unresolved. |
| **DF-07** | Preem Göteborg; groups E45, E5AB and E50ABC | Ishiyama et al. 2017 conference paper and related 2018 journal version | Figures show intervals around Aug–Oct 2015; full cadence, row count and complete time boundaries not stated | Plant temperatures, flow and gauge pressures; crude-side pressure drop | Rf, deposit thickness and effective conductivity inferred from coupled thermal/hydraulic model and roughness/pressure assumptions | Raw time series unavailable; no direct deposit material samples | Real industrial thermal/hydraulic evidence. Inferred deposit state depends on assumed roughness (43/200 μm) and pressure-drop uncertainty; no laboratory material confirmation. |
| **DF-08** | One anonymous US refinery exchanger downstream of desalter | Ishiyama et al. 2017/2018 | About three years; no row count or cadence stated | Plant temperatures, flows, reconciled performance histories and cleaning records | Derived Rf, inferred residual/aged deposit state, cleaning-cycle/cost scenarios | No raw file, tag IDs, site name or licence | Distinct real refinery case in same Ishiyama publication as DF-07; five dated cleaning events. Aging state is inferred, not directly sampled. |
| **DF-09** | Algiers refinery; E101 battery, CBA and FED cells | Harche et al. 2014 and 2016 | Exact row counts and complete date range not established | Industrial temperatures/flows; 2014 paper also examines deposit samples | Calculated U/Rf; chemical and microscopic deposit observations | No raw historian export | Related E101 evidence cluster; exact row-level/time overlap unresolved. CBA and FED are separate equipment sections. |
| **DF-10** | Algiers refinery; separate E102 exchanger battery | Harche & Mouheb 2022 | Full raw period and row count not established | Process temperatures/flows and pressure-drop gauge readings | Kern-derived Rf and theoretical pressure drop | No raw file | Different battery from E101 in same refinery. Measured gauge and calculated pressure drop must remain separate; source reports discrepancy and uncertainty. |
| **DF-11** | Algiers refinery E101 CBA; three counter-current shell-and-tube exchangers in series | Kouidri et al. 2025 Eng; Kouidri et al. 2025 SAGE/AIME | Same reported 290-day period, 2019-03-14–2019-12-17; row count/cadence not disclosed | Four temperatures and two mass-flow variables | Calculated fouling target; CFN/RN and response-surface predictions | Full series said to be available on request in one paper; no file/permission received | Two publications describe same likely campaign, not two independent datasets. Cross-paper flow-range discrepancy and apparent 1,000× reciprocal-U unit issue remain open. |
| **DF-12** | Real refinery, eight identical parallel multi-pass shell-and-tube exchangers; site anonymized | Dologlu et al. 2023 | Daily prediction up to 15 days; row count, date range and sampling detail not stated | Online sensors, crude planning/lab properties; selected lagged ΔT/U, viscosity and cumulative processed-crude features | Target is overall heat-transfer rate, not directly Rf | No raw file or licence located | Independent industrial case candidate. Heat-duty forecast is not interchangeable with Rf prediction. |
| **DF-13** | Actual Brazilian refinery CDU HEN; exact site and exchanger count undisclosed | Apio et al. 2023 | Row count, cadence and time period not stated in accessible record | Sparse/missing temperatures and flows; incomplete crude physicochemical properties | Constrained EKF with smoothing reconstructs unavailable measurements and estimates Rf | No raw file or tag dictionary | Real plant state-estimation evidence. ANP/Petrobras funding does not prove a specific Petrobras plant or link to DF-17. Reconstructed states are not direct measurements. |
| **DF-14** | One anonymized southeastern Brazilian refinery; 25 shell-and-tube HXs across seven branches A–G | Soares et al. 2025 JBTH | 57,225 article-reported records, 2014-09-01–2021-07-25; exact cadence, per-HX distribution and full timestamps absent | Hot/cold inlet/outlet T, hot/cold flow and operational U coefficients | Rf target; equation, units and provenance not disclosed | Article calls CSV confidential; no raw CSV or permission acquired | Real multi-HX record claim. Model R²≈0.29–0.30; scaling described before 80/20 split; no chronological split; sequence length one shown; possible U/Rf target circularity needs clarification. |
| **DF-15** | TÜPRAŞ İzmir diesel hydroprocessing unit (DHP); E-2 four-shell installation | Şahin et al. 2011; 2013 AIChE abstract mentions DHP | Rf history covers 1,710 days; only 45 feasible hourly observations from first two days reported for clean-U baseline fitting. Full count/cadence/date boundaries absent | Four shell/tube inlet/outlet temperatures and process flows | Ud derived from duty/LMTD; Uc fitted from early operating data; Rf=1/Ud−1/Uc | No raw DCS export, tag dictionary, work orders or licence | One DHP application. The 45 baseline points are not the total 1,710-day series. |
| **DF-16** | TÜPRAŞ İzmir CDU; two crude preheat trains, E-1–E-18 (7 upstream and 11 downstream of desalter) | Akınç et al. 2013; same software program as DHP and 2013 AIChE abstract | Most plots span 2011-02-26–2012-10-18; E-5/E-6 shorter; E-12 includes 90-day comparison. Count/cadence absent | Real-time shell/tube inlet/outlet temperature indicators; flow/pressure/composition data used by software | Clean Uc/outlet temperature simulated; dirty Ud from operating data; Rf derived | No raw rows, tag dictionary, complete maintenance events or licence | Same refinery/software program as DF-15, but physically distinct CDU trains. AIChE abstract is not an extra data series. |
| **DF-17** | Petrobras FoulingTR lineage; 360,000-bpd refinery, 25-HX PHT; 2011 detailed case uses one post-desalter exchanger in 200,000-bpd CDU | Liporace & Oliveira 2007; Costa et al. 2011a HEATMODEL; Assis et al. 2024 deployment review | 2011 case: 378 estimation points/604 days (Apr 2005–Dec 2006) +77 prediction points/245 days (Dec 2008–Aug 2009), total 455 reported points. 2007/2024 row counts absent | PI System flow, pressure and temperature signals; stream composition/properties and geometry | Petrox + HTRI Xist clean reference; dirty U and process-derived Rf; fouling-rate parameters fitted | No raw PI historian file, exact cadence, tag crosswalk or licence | Likely shared 360k-bpd site/software family in 2007 and 2011, but exact asset/row overlap unproven. 2024 >20 units is deployment footprint, not dataset count. |
| **DF-18** | Three anonymized Brazilian refinery preheat trains in Petrobras FoulingTR 2011 environmental/economic paper | Costa et al. 2011b | Capacities 190,000 / 105,000 / 308,000 bpd; time horizons 2,076 / 1,250 / 1,574 days; no row counts/cadence | Plant-level measured flows/temperatures and total train heat load | Clean train simulated with Petrox/HTRI; dirty-vs-clean absorbed heat and energy penalty | No row-level files, site mapping or licence | Three source-reported train cases. Mapping to DF-17/other installations unresolved. |
| **DF-19** | ENAP Refinerías, Concón, Chile; Topping 1 and Topping 2 preheat systems | Ishiyama, Pugh, Melo & Seguer 2018 HTRI paper | Monitoring Jan 2014–Jan 2018; plant capacities about 54,000 and 36,000 bbl/day; row count/cadence absent | Sparse temperature and flow measurements; reconciled to heat/mass balances | Fouling model fitted to operating conditions; clean/dirty heat recovery and cleaning scenarios | HTRI-copyrighted source; raw history not public | Real refinery case. Reconciled values must be labelled R rather than M. Two topping systems at one refinery. |
| **DF-20 (candidate)** | Coletti 2010 thesis validation: four exchanger units in two refineries | Coletti 2010 Imperial College thesis; related Lozano-Santamaria/Macchietto model lineage | Validation periods 4–16 months per reported exchanger; exact raw series counts/cadence require extraction | Plant exchanger measurements, likely temperatures and flow; exact variable matrix not yet audited | Outlet-temperature predictions and fouling-related parameter estimation | Thesis document accessible under its document licence; underlying historian export/redistribution rights not established | Auxiliary field-evidence candidate. May overlap with DF-03; do not count as independent before asset/date verification. |
| **DF-21** | Argentina; one 18-HX crude preheat train with desalter and flash tower; YPF/Repsol source lineage | Ishiyama et al. 2009; Ishiyama et al. 2011 Case Study 2 | 2009 reports 9 months of operating data; exact dates, cadence and row counts not disclosed. 2011 describes Repsol Argentina 18-HX train and links its basis to 2010 work | Temperatures, flows, heat capacities/properties; heat-balance filtered operating data | Calculated duty, U, Rf(t), local fouling rate, film temperature and tube-side velocity; cleaning/bypass scenarios simulated | No raw historian file, full tags, exact retained rows, cadence, cleaning work orders or permission | High-confidence related 18-HX Argentine PHT lineage across 2009/2011 papers; exact row-level relation unresolved. Heat-balance acceptance varies 30–85% across exchanger records. |
| **DF-22** | ExxonMobil multi-train crude PHT programme; seven train contexts across earlier/newer phases; 25 HXs in newer thermal-hydraulic phase across two trains | Chunangad et al. 2016 AIChE abstract; Chunangad et al. 2017 HEFC paper | New phase: daily thermal/hydraulic records for 25 HXs over five years. Fit cohort after filtering: 14/25 HXs, 61/108 potential exchanger-operating-years, 58 cycles (102–1,584 days). Separate validation: 12 HXs/six trains/23 cycles | Crude-side flow, inlet/outlet temperatures and pressures/pressure drop; cycle boundaries and operating context | Heat duty, thermal/hydraulic fouling resistance, deposit thickness estimates and Ebert–Panchal parameters are model-derived | No raw historian files, row-level dates, tag dictionary, rejection manifest, complete crude assays or licence | One ExxonMobil research/data programme; 2016 abstract and 2017 paper are linked. Seven trains, 25 HXs, 58 cycles and >100 operating-years are different count units, not dataset count. |
| **DF-23** | One anonymous TotalEnergies refinery CDU PHT; upstream preflash schematic has 12 shell positions; downstream schematic has 14 exchanger elements; cleaning proposal covers 18 shells | Suarez et al. 2023 SmartPM project proposal | Data coverage, cadence and row count undisclosed | Historian temperatures, flows, pressures; advanced data-reconciliation inputs | Derived shell-side Rfo and tube-side Rfi; SmartPM clean/dirty network and cleaning campaign simulations | No raw data, tag list, geometry, crude properties, detailed costs, realized results or permission | One real refinery case and historian connection; paper is a project proposal. Proposed savings/cleaning scenarios are not measured post-implementation outcomes. Do not add 12 shells +14 elements +18 campaign shells as one exchanger count. |
| **DF-24** | One anonymized German refinery thermal-cracking/visbreaker-related process; nine numbered exchanger positions E1–E9 | Ishiyama et al. 2015 HEFC paper | About one year of temperature/volumetric-flow monitoring; exact calendar boundaries, cadence and rows not stated; selected plots extend to ~400 days | Stream temperatures, volumetric flow and process/stream composition where available | SmartPM-reconciled heat-transfer coefficients, wall temperatures, wall shear, duty/effectiveness and side-specific Rf | No raw historian, full tag dictionary, exact cleaning dates/work orders or permission | Separate thermal-cracking process family. E1–E4 first 100 days excluded for unstable visbreaker data; cleaning marks are plotted, not a full work-order table. Do not merge with other SmartPM PHT applications solely by software/authors. |
| **DF-25** | Esfahan Oil Refinery, Iran; CDU crude preheat train; 2013 scope 24 preheaters; 2015 post-desalter and preflash exchangers; 2017 end-of-run tube sample | Mozdianfard & Behranvand 2013; Mozdianfard & Behranvand 2015; Mozdianfard, Behranvand & Amani 2017 | 2013 operational/maintenance history; 2015 two operating periods; exact absolute dates, cadence and row counts not disclosed. 2017 SEM/EDX sample is a point material sample, not a time series | Plant maintenance and throughput records; some temperatures unavailable for full historical period and some operating conditions reconstructed/estimated | Fouling rates and Ebert–Panchal parameters are derived; SEM/EDX gives direct deposit morphology/elemental evidence for one sampled end-of-run tube | No complete historian files, 24-HX tag dictionary, row counts/cadence, exact 2013/2015/2017 asset crosswalk or data reuse permission | One high-confidence related Esfahan refinery evidence cluster with distinct modalities (operational records, two-period model and deposit sample). Do not merge every record as one same-exchanger time series. |
| **DF-26** | TOTAL Normandy refinery; post-desalter CDU PHT, 12 shells with tube inserts and selected shell groups including E5A/E1A etc. | Ishiyama et al. 2019, Case Study 1; possibly related to TOTAL SmartPM programme, but not proven same as 2023 anonymous case | Historical performance trends and cleaning observations; exact time coverage, cadence and row count undisclosed. 2018 cleaning schedule is illustrative scenario | Plant operating/history data and qualitative deposit observations during cleaning (significant shell-side heavy-hydrocarbon deposits) | SmartPM-reconciled tube film coefficient, tube pressure drop, shell/tube Rf, thermal/network performance; 2018 clean schedule and economic/energy projections simulated | No raw historian, full tag/geometry/crude data, cleaning work-order details or reuse permission | One real refinery case. Schedule and multi-year energy/net-benefit figures are simulated, not realized savings. |
| **DF-27** | TOTAL Grandpuits refinery; separate CDU PHT with plain-tube E31AB and insert-equipped E31CD comparison and pump-limited hydraulic system | Ishiyama et al. 2019, Case Study 2 | Historical trend plots; exact time range, cadence and row count not disclosed | Operating fouling trends and measured/predicted furnace-inlet-pressure history, plant pump conditions | Derived fouling resistance and preliminary hydraulic/network pressure simulations | No raw historian, detailed tags/geometry, exact cleaning history or permission | Distinct real refinery case in same 2019 paper as DF-26. Authors explicitly say detailed hydraulic simulation results were still under validation; do not describe as fully validated or realized optimization. |

---

## 3. Publication deduplication and lineage crosswalk

The FOU numbers in the literature matrix are publication/source tracking IDs, not dataset-family counts. Keep them for traceability, but use the canonical DF identifiers above for evidence-family counting.

| Existing FOU IDs / publication group | Canonical family | Deduplication decision |
|---|---|---|
| FOU-01, FOU-11, FOU-12, FOU-13 and related Rijeka records | DF-01 | Same potentially overlapping Rijeka/refinery research family; exact asset and cycle overlap remains partly unresolved. |
| Polish 2011, 2018, 2021, 2023 sources; FOU-34 lineage note | DF-02 | 2021 and 2023 reuse one three-year 26-HX dataset; 2018 tags link to same physical network; do not count publications as separate datasets. |
| 1240-day model papers 2019/2020/2022 and Coletti 2010 | DF-03 / DF-20 candidate | Related model/plant lineage; do not count each paper or thesis as a new independent dataset. |
| FOU-06, FOU-17 and FOU-35 | DF-05 | Same Radhakrishnan et al. 2007 Malaysia paper; IDs reflect audit depth, not three datasets. |
| FOU-04 and FOU-14; possible Mei et al. 2023 | DF-06 | Same Kansha 2022 paper; 2023 Japanese soft-sensor overlap is not yet resolved. |
| Ishiyama 2017 conference and 2018 journal version; FOU-30 | DF-07 + DF-08 | Same underlying Preem and US field cases; not four datasets. |
| FOU-08, FOU-18 and FOU-33 | Simulation/method family | Duplicate/overlapping references to Loyola-Fuentes & Smith 2019; not field dataset records. Confirm final bibliographic title/pages from publisher before manuscript citation. |
| FOU-07 and FOU-21 | Simulation/model reference | Same Lozano-Santamaria & Macchietto dynamic-model assessment, not separate plant data. |
| FOU-03 and FOU-37 | DF-14 | Same Soares et al. 2025 Brazil paper. |
| Algiers 2014/2016; 2022; 2025 Eng/SAGE | DF-09, DF-10, DF-11 | Early E101 cluster; separate E102 battery; two 2025 papers likely reuse same E101 CBA 2019 campaign. |
| TÜPRAŞ DHP 2011 + 2013 AIChE abstract | DF-15 | Abstract is program summary, not a new DHP dataset. |
| TÜPRAŞ CDU 2013 + 2013 AIChE abstract | DF-16 | Same software program, but CDU physical equipment is distinct from DHP E-2. |
| Petrobras 2007 + 2011a + 2024 | DF-17 | Same FoulingTR development/site lineage likely; 2024 >20 units is software footprint, not number of datasets. |
| Petrobras 2011b | DF-18 | Three anonymized train cases; mapping to DF-17 unresolved. |
| Ishiyama 2020 visualization | Simulation reference | Not another Preem/US raw-data release. |
| Loyola-Fuentes 2018/2019/2020 and De Cesaro 2025 | Simulation/method references | Use for methods and numerical testing, not as measured refinery validation. |
| EPA E-03 student project | Rejected candidate | Do not use for supervised validation: raw CSV/permission absent, target leakage and row-count contradiction. |

**Future identifier rule:** assign each new DOI/publication its own PUB identifier and each distinct site/process/time-series family its own DF identifier. Reuse an existing DF code if a later paper reuses or extends an asset/cycle. Create a new DF code only when physical boundary or independent timestamped acquisition is evidenced.

---



### Additional source-lineage groups added after DF-20

| Publication group | Canonical family | Deduplication rule |
|---|---|---|
| Argentina 2009 18-HX YPF case + 2011 Repsol Case Study 2 | DF-21 | Same likely Argentine 18-HX PHT lineage; do not treat as two independent data acquisitions without row/tag crosswalk. |
| ExxonMobil 2016 abstract + 2017 HEFC full paper | DF-22 | One connected research/data programme; distinguish Phase-0 thermal-only cohort, Phase-1 daily thermal/hydraulic cohort, fit cycles and validation cycles. |
| TotalEnergies SmartPM 2023 | DF-23 | One real refinery project proposal; campaign simulations are not realized intervention data. |
| German thermal cracking E1–E9 2015 | DF-24 | One distinct thermal-cracking application; keep separate from other SmartPM/PHT families absent asset/time evidence. |



### Additional source-lineage groups added after DF-24

| Publication group | Canonical family | Deduplication rule |
|---|---|---|
| Esfahan 2013 24-preheater field study + 2015 two-period post-desalter/preflash study + 2017 end-of-run tube SEM/EDX study | DF-25 | One related refinery evidence cluster, but different evidence modalities and potentially different assets/cycles; exact tag/date/sample crosswalk is still needed. |
| TOTAL Normandy and Grandpuits case studies (Ishiyama et al. 2019) | DF-26 and DF-27 | Two distinct refinery sites in one publication. Do not combine into one time series. The 2023 TotalEnergies anonymous proposal stays separate until an asset/site crosswalk exists. |

## 4. What has actually been acquired?

For the industrial refinery literature families in this catalog:

- **Verified, lawful raw historian CSV/DCS files acquired during this audit: 0.**
- **Source-reported sizes** include 61,170 Rijeka observations, 57,225 Brazil 2025 records, Malaysia Data A 996×44, Petrobras HEATMODEL 455 points, and other series with durations but no row counts. These figures remain source-reported; they are not files in the repository.
- **Published/reconciled/derived values documented:** yes, in the individual source audits.
- **Raw-data reuse/redistribution rights confirmed:** no for the newly reviewed industrial literature families.
- **Simulated/synthetic data:** remain separate from field evidence.

Correct status: **literature-source extraction and lineage mapping substantially expanded; actual industrial raw-data acquisition remains open.** Do not say that dataset collection is complete.

---

## 5. Data-readiness tiers

| Tier | Definition | Examples | Permitted claim |
|---|---|---|---|
| **A — raw, permissioned, reproducible** | Original row-level file, checksum, licence, timestamps, tags, units and quality flags verified | No newly acquired refinery dataset from this catalog | May support reproducible data audit and model validation, subject to independent labels/splits. |
| **B — strongly described industrial data, raw unavailable** | Real plant, measurement variables and some row counts/time range, but no raw file/permission | Rijeka, Brazil 2025, Malaysia, Petrobras HEATMODEL, Tehran, Polish CDU | Literature evidence and acquisition request only; no local reproduction claim. |
| **C — industrial evidence, incomplete scale or lineage** | Plant data described, but row count/cadence/period or asset mapping incomplete | Japan, Algiers early/E102, TÜPRAŞ CDU, ENAP, Dologlu, Apio, Preem/US | Source-level methods and limitations only; no invented sample counts. |
| **D — simulation/numerical case** | Model-generated, simulated or optimized data | Loyola-Fuentes, Ishiyama 2020 visualization, De Cesaro five cases, dynamic HEN scenarios | Physics and algorithm tests, not measured refinery validation. |
| **X — rejected candidate** | Provenance, license, target definition or leakage fails | EPA E-03 student project as currently documented | Exclude from industrial target validation. |

---

## 6. Reproducibility gates for every future data acquisition

Do not mark a family Tier A until all applicable gates pass:

1. **Provenance:** owner, site pseudonym, process unit, exchanger/battery IDs, historian source and acquisition agent.
2. **Permission:** research/commercial-use scope, publication right, redistribution restrictions, derivative-data conditions and confidentiality agreement.
3. **Integrity:** original filename, byte size, format, SHA-256, transfer date and immutable raw archive.
4. **Time:** timezone, clock convention, cadence, timestamp uniqueness, gaps, aggregation, daylight-saving handling and boundaries.
5. **Assets:** exchanger/shell/branch IDs, hot/cold-side mapping, topology, geometry and design revisions.
6. **Signals:** tag dictionary, units, range, scaling, sensor accuracy, calibration, instrument replacement and bad-quality flag semantics.
7. **Operating context:** throughput, crude batch/blend, temperature/pressure, startups, shutdowns, bypasses, trips and process-regime changes.
8. **Maintenance:** cleaning date/duration, method, chemical/mechanical type, sides cleaned, scope, inspections, deposit sampling and post-cleaning recovery.
9. **Derived variables:** equations/units for duty, LMTD, U, Rf, effectiveness, pressure drop and inferred deposit properties; store source inputs and uncertainty.
10. **Missing/outliers:** retain raw values, add quality flags, document removal/imputation/reconciliation and fit filters on training only.
11. **Target independence:** ensure predicted target is not algebraically supplied to predictors; distinguish state estimation from future forecasting.
12. **Validation:** chronological holdout, rolling-origin, operating-cycle holdout, exchanger/branch holdout and independent site test where possible.
13. **Audit:** reproducible code, environment, seed, row-count report, dictionary, CI logs and signed anomaly review.

### Minimum normalized schema

- site_id, process_unit_id, train_id, exchanger_id, shell_id, operating_cycle_id
- timestamp_utc, timestamp_local, timezone, source_tag_id
- signal_name, raw_value, raw_unit, quality_flag, calibration_id
- crude_batch_id, blend_id, lab_sample_id, lab_valid_from, lab_valid_to
- maintenance_event_id, cleaning_method, cleaning_scope, cleaning_start, cleaning_end
- value_origin = measured / reconciled / derived / simulated / figure-digitized
- equation_id, equation_version, reference_state_id, uncertainty
- file_sha256, source_citation, license_id, processing_version

Source readings, reconciled values and calculated Rf must not be collapsed into one undifferentiated table.

---

## 7. Priority acquisition plan

| Priority | Candidate | Value | Minimum requested material | Current limitation |
|---|---|---|---|---|
| **P0** | Rijeka INA/MOL 61,170-point series | High-resolution 5-min multivariate cycle | Original file, six-tag map, crude assay mapping, overhaul/cleaning chronology, Rf equation, permission | On-request only; one asset/cycle; raw not received |
| **P0** | Brazil Soares 57,225 records / 25 HXs | Multi-exchanger, multi-branch, seven-year scope | CSV, timestamp/HX/branch IDs, units, Rf equation, scaler/split code, cleaning log, permission | Confidential; methodological gaps |
| **P0** | Algiers E101 CBA 2019 (Eng/SAGE) | 290-day, three-shell series | Row-level series, flow-unit explanation, target-unit correction, tags, split indices and cleaning logs | Two papers disagree on flow ranges and reciprocal-U unit basis |
| **P1** | Malaysian 996×44 + later period | Crude assays and partial-cleaning history; documented regime drift | Data A/B, 44-tag dictionary, outlier rows, maintenance work orders and permission | No raw CSV; Data B count unknown |
| **P1** | Petrobras HEATMODEL 455 points + three other train cases | PI/Petrox/Xist industrial lineage | Two exact periods, tags, cadence, clean simulation and maintenance history, permission | Anonymous sites; raw unavailable |
| **P1** | Japan four sites / 31 case series | Multi-company cross-site field experience | 31-case manifest, row counts, cadence, dates, assets, cleaning method and permission | 31 is case count, not row count |
| **P1** | Preem + US refinery aging cases | Temperature + pressure-drop + cleaning history | Raw thermal/hydraulic trends, roughness, sensor uncertainty, cleaning logs and permission | Inferred deposits; no samples; raw rows absent |
| **P2** | TÜPRAŞ DHP and CDU | Named refinery, distinct process trains | DHP E-2 full 1,710-day rows; CDU E1–E18 traces, cadence/tags and work orders | Row counts/cadence absent |
| **P2** | 1,240-day hot-end HEN | Daily-average flow and temperature history across five HXs/nine shells | Original daily table, asset mapping and cleaning dates | Raw table not public; refinery anonymous |
| **P2** | ENAP Concón two topping systems | Four-year refinery measurements, reconciliation and cleaning optimization | Original sparse historian signals, reconciled-vs-measured flag, Topping mapping and work orders | HTRI-copyrighted source; raw unavailable |
| **P2** | Dologlu eight-parallel-HX case / Apio actual CDU | Other industrial process/HEN use cases and different targets | Full texts, tag list, period, target equation, data ownership and split | Publisher abstract/extract insufficient |

No request in this plan has been sent by this audit. Priority indicates research value, not author availability or permission.

---

## 8. Implications for the research and model design

The source evidence supports a layered architecture, not one pooled black-box model trained on incompatible fouling targets:

1. **Data validation/reconciliation:** gross-error detection, sensor bias and energy/mass-balance residuals; separate measured and reconciled channels.
2. **Clean-state virtual sensor:** estimate clean outlet temperatures or heat duty using process conditions, geometry and crude properties.
3. **Fouling-state layer:** calculate a source-specific Rf/U/effectiveness indicator with its clean reference and uncertainty explicitly versioned.
4. **Hydraulic corroboration:** trend pressure drop corrected for flow, density and viscosity; keep hydraulic evidence distinct from thermal Rf.
5. **Deposit-aging layer:** only when enough history/cleaning data exist; distinguish inferred age/conductivity from directly sampled deposit properties.
6. **Regime/drift layer:** detect changes in crude batch, throughput, sensor calibration, maintenance and process configuration.
7. **Forecast layer:** predict future state on chronological windows with uncertainty, not merely reconstruct current Rf from variables used in its equation.
8. **Cleaning decision layer:** optimize only after state estimates are validated, including energy, throughput, cleaning costs, outage, side-specific effectiveness and network constraints.

Do not combine all datasets by merely renaming their targets Rf. Sources use different clean-reference definitions, side aggregation, unit systems, measurement inputs and estimation procedures. Normalize units and retain each target's provenance before any cross-site learning.

---

## 9. Remaining open work

- [ ] Obtain lawful row-level raw files or written access/permission decisions for P0/P1 candidates.
- [ ] Verify file checksums and row counts once files are actually received.
- [ ] Finish exact full-text and supplementary audit for Rijeka 2022, PST 2024/25, IEEE 2023, Vretenar thesis and Dologlu 2023.
- [ ] Resolve Japanese 2022/2023 and Rijeka 2022/2023/2024/2025 asset/cycle lineage where possible.
- [ ] Complete full PRISMA search/selection record, deduplication and exclusion reasons.
- [ ] Migrate duplicate FOU publication IDs to canonical PUB identifiers; preserve the alias map above until downstream links are migrated.
- [ ] Obtain author clarifications for the Algiers flow-range and Rf-unit discrepancy.
- [ ] Confirm TÜPRAŞ DHP/CDU source time boundaries and Petrobras HEATMODEL asset-tag crosswalk.
- [ ] Build/test normalized data dictionary only after original units and tags are acquired.
- [ ] Do not claim cross-refinery generalization until independent site data are available.

**Overall status:** Public-source literature lineage is substantially mapped. This catalog records what is published and what remains uncertain; it is not an acquisition completion certificate. PRISMA screening, restricted full-text checks, author clarifications and raw industrial data acquisition remain open.


## Supplemental public industrial time-series sources — 17 December 2026

| Source | Evidence | Classification | Local raw-file status |
|---|---|---|---|
| Motor Oil Greece compressor (2022) | 25 DCS sensors, ~35,036 readings/sensor, one-year XLSX | Real refinery DCS, rotating equipment | Not mirrored; licence verification pending |
| Arab Potash Sulzer centrifuge (2022–23) | ABB 800xA export, 525,600 one-minute rows, XLSX/CSV | Real industrial Historian, non-petroleum process | Not mirrored; licence verification pending |
| Aker BP Valhall | Live compressor time series, maintenance, P&IDs | Real oil-and-gas source; Cognite access | Access-gated; no static export |
| Petrobras 3W v2 | Parquet; real and simulated/drawn well instances | Offshore well data; real-only subset required | Upstream only; ~1.74 GB not mirrored |
| Equinor Volve | ~40,000 field files | Real offshore production/subsurface archive | Official access route only |
| Zhejiang chemical-plant boiler | 86,400 five-second samples, 30 variables, DCS; raw and imputed variants | Real chemical-plant DCS | Not mirrored; licence verification pending |
| Gelfilter | Differential-pressure run-to-failure ZIP/CSV | Industrial RUL series; Historian origin unconfirmed | Not mirrored; licence review pending |

The TUM continuous-distillation mini-plant 2025 ZIP is already present in the shared raw archive and was not downloaded again. See `datasets/open-industrial-historian/` for full source and acquisition notes.

## 2026-12-17 cross-case re-check — Algiers and Brazil

See `literature/ALGIERS-BRAZIL-FOULING-CROSSCASE-AUDIT-2026-12-17.md`.

- Algiers SAGE 2025 has internal Table 2/Table 3 discrepancies in MFC and MFH ranges; its process narrative mentions E102 while the experimental cell is E101 CBA. These are open source-boundary clarifications.
- Two Algiers 2025 publications report the same E101 CBA 290-day campaign and must be treated as one likely overlapping campaign.
- Brazil Apio 2023 (constrained EKF/smoothing, plant boundary undisclosed) and Soares 2025 (25 exchangers, 57,225 reported records) remain separate evidence families; no shared refinery or row overlap is established.
