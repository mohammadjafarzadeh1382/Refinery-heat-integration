# Preem deposit-ageing and REF-X refinery preheat-train — completed source audit

**Audit date:** 2026-12-17  
**Scope:** Primary-source re-review, publication/version de-duplication, data-boundary reconstruction, measurement-versus-model-output classification, numerical consistency checks, licensing and acquisition gaps.  
**Disposition:** AVAILABLE-PUBLIC-EVIDENCE AUDIT CLOSED FOR BOTH FAMILIES. RAW DATA ACQUISITION AND AUTHOR CROSSWALK REMAIN OPEN.

## Executive disposition

| Family | What is genuinely available | What is not available | Scientific acceptance |
|---|---|---|---|
| Preem Göteborg + unnamed US refinery | Full open 2017 HEFC paper / journal version; published operating ranges, selected E45 time windows and five US cleaning events | Raw process-tag series, timestamps/cadence, tag dictionary, calibration files, complete bypass and maintenance logs | Deposit-ageing mechanism and cleaning-event evidence only; not a row-level time-series dataset |
| REF-X / Imperial hot-end PHT | 2020 open article, 2020 Imperial thesis, 2019 E04 shell-side fouling paper, 2022 journal article; 1,240-day network boundary, 22-channel inventory, 1,174-day E04 boundary, published model parameters and selected tables | Complete 1,240-row and 1,174-row process data files, original timestamps/tags, raw QA flags and source overlap crosswalk | High-value industrial case evidence and same-site temporal prediction literature; not an acquired raw Historian dataset |

**No raw Historian export was acquired in this audit. No plotted curve was digitized into purported raw observations.**

---

# 1. Preem Göteborg and unnamed US refinery — Ishiyama et al.

## 1.1 Publication lineage and sites

The open 2017 Heat Exchanger Fouling and Cleaning conference paper and the later *Heat Transfer Engineering* journal article (DOI 10.1080/01457632.2018.1522072; online 2019, journal issue 2020) are publication versions of the same two case studies. They are not independent datasets.

The paper covers two separate sites:
- Preem refinery, Göteborg, Sweden: three exchanger groups in a section downstream of the desalter.
- One unnamed US refinery: one exchanger downstream of the desalter.

Do not combine the Swedish and US records into one process cohort. Do not count the conference and journal versions twice.

Primary full-text source: https://api.repository.cam.ac.uk/server/api/core/bitstreams/217f097e-a856-4819-a22c-38190adf9e84/content  
Journal record: https://doi.org/10.1080/01457632.2018.1522072

## 1.2 Preem case — measured inputs and inferred deposit states

### Process boundary and observed channels
The selected Preem section is downstream of the desalter. Desalted crude is split into five branches. The paper discusses E45, E5AB and E50ABC; crude is on the tube side, with LCR, HLGO and MCR on the shell side. Pressure-drop measurements were taken at the entrance and exit of exchanger groups. The authors state that temperatures, flow rates and gauge pressures were monitored where available, and acknowledge Preem supplied monitoring data.

The paper's analysis assumes fouling is restricted to the crude tube side for these selected units, based on the shell-side streams being less prone to fouling and little product-side deposition observed during cleaning. This is a case-specific assumption, not a universal refinery rule.

### Table 2 published ranges
The existing CSV transcription is consistent with the paper's Table 2 summary:

| Group | Effective area per shell | Clean U | Crude-side surface temperature | Surface shear stress |
|---|---:|---:|---:|---:|
| E45 | 730 m² | 150–300 W/m²K | 220–260 °C | 5–15 Pa |
| E5AB | 405 m² | 80–200 W/m²K | 180–240 °C | 0.1–5 Pa |
| E50ABC | 260 m² | 100–500 W/m²K | 160–235 °C | 0.1–4 Pa |

These are published operating/design ranges, not time-indexed raw values. The E45 period-A discussion separately reports 220–240 °C surface temperature and 7–15 Pa shear; that narrower period-specific range must not overwrite the broader Table 2 range.

E45 is reported to have about 1,500 tubes per shell and four tube-side passes. The E45 monitoring windows are:
- A: 2015-08-09 to 2015-09-03.
- B: 2015-09-25 to 2015-10-07.

These are two selected observation windows, not a continuous full-year or full-train series. The crude blends differed between periods and were withheld for commercial confidentiality.

### What is measured versus inferred
Measured/monitored source variables include stream temperatures, flow rates and gauge pressure/pressure-drop measurements where available. The following are calculated or inferred, not direct sensor channels:
- overall fouling resistance Rf;
- deposit thickness δ;
- effective deposit thermal conductivity λf;
- ageing age and kinetic constants.

The paper uses λf = δ/Rf. It estimates deposit thickness using hydraulic performance and pressure-drop calculations; conductivity is therefore an inferred ratio of two model-derived quantities. The deposits were not analyzed in a laboratory; the authors explicitly state that physical confirmation of ageing would require shutdown sampling or laboratory tests.

### Sensitivity and uncertainty
- Pressure-drop uncertainty is assumed to be ±10% in the E45 analysis. This is a modelling uncertainty assumption, not a disclosed calibration certificate or instrument specification.
- Deposit roughness is unknown and bracketed at 43 and 200 μm. These are sensitivity scenarios, not measured roughness values.
- The assumed constant roughness itself is a limitation; the paper does not independently verify roughness evolution.

### Deposit-ageing parameter interpretation
For E45 period A, surface temperature is 220–240 °C, shear stress 7–15 Pa, and fitted deposition constant α is 50 h⁻¹ under the assumed fouling activation energy of 43.3 kJ/mol. The two-layer model gives fresh-deposit conductivity λg of 0.18–0.20 W/mK for 200 μm roughness and 0.19–0.22 W/mK for 43 μm roughness.

For period B, deposit thickness is reported nearly constant while Rf decreases and effective conductivity increases. The no-growth interpretation uses λg = 0.1 and λc = 0.9 W/mK; the fitted aging model estimates initial deposit age of about 20–23 days and ka = 0.04–0.07 day⁻¹. These are fitted model estimates conditional on the no-deposition interpretation and assumed conductivities, not direct measurements of deposit age or chemistry.

**Interpretation limit:** the observed thermal/hydraulic trends are consistent with ageing, but without deposit samples the material transformation mechanism is not physically confirmed.

## 1.3 Unnamed US refinery — cleaning-event boundary

The paper describes one downstream-of-desalter exchanger with monitoring over three years and the following five published cleaning events:

| Event | Start | End | Method |
|---|---|---|---|
| A | 2006-03-17 | 2006-03-22 | Hydro blasting |
| B | 2006-07-22 | 2006-08-09 | Gas-oil wash |
| C | 2007-03-25 | 2007-04-05 | Gas-oil wash |
| D | 2008-01-08 | 2008-01-17 | Gas-oil wash |
| E | 2008-10-28 | 2009-01-02 | Hydro blasting |

The event-E date is retained exactly as printed. A source-boundary conflict remains: the Figure 6 x-axis is described as ending around 2008-11-06, while event E extends to 2009-01-02 and the text mentions a plant shutdown at the end of 2008. The public source does not establish whether the plot includes the complete event, shutdown interval or post-clean recovery. Do not shift the event date or infer a post-clean response.

The paper also says some bypass actions were not recorded and were excluded from calculations. Thus the event log is incomplete for causal cleaning-response analysis. The published curves are reconciled/derived performance histories, not original tag exports.

## 1.4 Preem/US acceptance

**Closed:** publication de-duplication, two-site separation, published operating-range transcription, E45 observation-window transcription, five US cleaning-event transcription, measurement/derived-variable separation, roughness/pressure uncertainty, and event-E boundary warning.

**Not accepted as:** raw Historian dataset, continuous E45 time series, complete US cleaning log, direct deposit chemistry/age measurement, or independent external validation.

**Remaining acquisition only:** anonymized raw temperature/flow/pressure series, timestamps/cadence/tag dictionary, raw-vs-reconciled copies, calibration/quality flags, crude-blend classes, exact pressure-tap locations, complete bypass/cleaning/shutdown logs, and permission for academic use/redistribution.

---

# 2. REF-X / Imperial hot-end refinery preheat-train family

## 2.1 Publication family and physical boundary

Three principal public sources must be distinguished:

1. Lozano Santamaria & Macchietto (2020), *Processes* 8(12), 1623, DOI https://doi.org/10.3390/pr8121623. Open-access article with the 1,240-day hot-end industrial network case and Figure 15.
2. Diaz-Bejarano, Coletti & Macchietto (2018 online / 2019 issue), *Modeling and Prediction of Shell-Side Fouling in Shell-and-Tube Heat Exchangers*, DOI https://doi.org/10.1080/01457632.2018.1446814. Single-shell E04 case with 1,174 daily-average operating days.
3. Lozano-Santamaria & Macchietto (2021 online / 2022 issue), *Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling*, DOI https://doi.org/10.1080/01457632.2021.1963537, plus the author's 2020 Imperial PhD thesis, DOI https://doi.org/10.25560/96766.

All describe the same hot-end refinery network lineage and equipment identifiers including E04, E02AB and E05AB. Exact row-level/timestamp overlap between the 1,240-day and 1,174-day records is not publicly established. They are linked publications/case windows, not proven independent refinery datasets. Do not concatenate them or count them as separate external plants.

## 2.2 The 1,240-day network measurement record

The Imperial thesis, Chapter 4.5, specifies:
- measurement period: 3.5 years;
- 1,240 daily-average time points;
- measurements recorded per exchanger, not per shell;
- five flow indicators and 17 temperature indicators;
- total 22 measured variables and 27,280 time-channel values;
- plant variables are inlet flow rates and tube-/shell-side temperatures as described in the chapter.

The 2020 article's Figure 15 displays five inlet streams (Crude, BPA, SS4, SS5 and RS), each with flow and inlet temperature. Figure 15 is a 10-channel plotted view, not the complete 22-channel record. It is not a downloadable 1,240-row CSV.

The thesis reports filtering of abnormal observations using a Hodrick–Prescott trend/cycle method (smoothing parameter 1300, 95% confidence interval), time-series estimation of missing values, and a second correlated-variable check using tube-/shell-side duty consistency. If a point is rejected for an exchanger, all measurements for that exchanger at that time are discarded.

Reported excluded-observation percentages:
- tube-side flow: 1.64%;
- shell-side flow: 1.46%;
- tube-side temperatures: 2.14%;
- shell-side temperatures: 1.98%.

The thesis notes that tube-side and shell-side calculated duties do not match exactly. A systematic residual remains and may arise from physical-property specifications or unmodelled heat losses. The thesis therefore does not support a claim of exact zero-residual energy balance.

For the Chapter 4 parameter-estimation comparison, the fitting subset is measurements from operating days 250–450, when no cleanings were performed. This 200-day fitting subset must not be confused with the separate E04 paper's 445-day P1 estimation period. The thesis then compares model predictions with plant observations; it also explicitly says pressure measurements were not available for direct plant validation. Pressure-drop comparisons are model-to-model/soft-sensor based, not direct measured-pressure validation.

## 2.3 The separate 1,174-day E04 shell-side fouling study

The 2019 E04 article reports:
- one single-shell E04 exchanger at the hot end;
- daily averages over 1,174 operating days;
- inlet and outlet temperatures and flow rates for both fluids;
- 445 days in P1 for estimation;
- 729 subsequent days in P2/P3 for forward prediction, including two intermediate mechanical cleanings.

This is a valuable same-site temporal prediction design. It is not independent external validation. The authors compare predicted outlet temperatures with measured outlet temperatures using measured daily inlet conditions. They report the remaining heat-balance residual after gross-error filtering within ±10%, and define fouling-analysis duty as the average of tube-side and shell-side calculated duties. Thus it is not an exact measured equality or zero-residual energy balance.

The reported E04 fouling resistance is apparent and does not resolve spatial distribution. The model estimates that about 40% of total resistance is on the shell side at the end of P1; shell-side deposit thickness reaches about 2.5 mm; tube-to-baffle clearance is estimated to become blocked after about 120 days. These are model-derived states, not direct deposit-thickness or clearance measurements. The authors state that shell-side pressure-drop measurements and post-run inspection would be needed for further validation.

The article's P1/P2/P3 sequence and 445/729 split belong specifically to this E04 study. Do not transfer that split to the full 1,240-day network dataset.

## 2.4 The 2022 dynamic-model paper and REF-X model-comparison boundary

The 2022 paper's industrial network contains five physical exchangers, four double-shell, represented as nine shells/sections: E01A, E01B, E02A, E02B, E03A, E03B, E04, E05A and E05B. It reports 1,240 days of daily-average plant flow and stream temperatures. Table 3 gives exchanger/fouling/cleaning specifications; Table 4 gives stream inlet conditions and physical-property parameters.

The article separately compares two model structures across eight literature HENs and 37 exchangers. Those 37 are model-comparison units, not 37 raw industrial historian datasets. For the industrial five-exchanger network, the reported 1.4% operating-cost difference compares Model B's optimized operation against Model A simulation of the same decisions. It is model-to-model validation, not a comparison of a predicted future cost against an independent measured plant outcome.

The 2022 article reports a one-year optimization horizon, scheduled cleanings and dynamic flow split. These are optimization/model outputs, not historical cleaning work orders or observed operator actions.

### Table 3 and Table 4 data boundary
The repository's Table 3 CSV transcribes six parameter rows across nine exchanger shells from the publisher-rendered table. The publisher CSV download itself was inaccessible during preparation; the repository CSV is therefore a transcription, not a verified publisher-exported file. Table 4 stream inlet conditions and physical-property parameters are a separate source table and must not be assumed present in the Table 3 CSV. The original Table 4 machine-readable export is not archived in the REF-X dossier.

The 2020 *Processes* article separately provides Appendix A Tables A2/A3; the repository contains nine rows of Table A2 exchanger parameters and the Table A3 economic parameters. These are model inputs/assumptions, not the 1,240-day process measurements.

## 2.5 Numerical and validation audit

- 1,240 × 22 = 27,280 channel-time values: arithmetic consistency check passes.
- The 1,240-day network record is daily-average, not a proven 1,240-row raw export available to us.
- The 1,174-day E04 sequence partitions arithmetically into 445 + 729 days.
- E04 heat-balance residual is reported within ±10% after gross-error filtering; the analysis uses mean of the two side-duty estimates.
- Thesis reports nonzero systematic tube/shell duty difference and flags property/heat-loss explanations; do not describe the balance as exact.
- In the thesis' REF-X network filtering, the four percentages of discarded values are retained as source-reported screening outcomes. They do not prove that the remaining data are free of bias.
- Direct pressure measurements were unavailable for the thesis network's plant validation. Soft-sensed/model-predicted pressure drop cannot be relabelled as measured pressure.
- The 2019 E04 study's 40% shell-side resistance, 2.5 mm deposit and 120-day clearance blockage are model estimates, not direct physical measurements.

## 2.6 License and redistribution

- The Imperial 2020 PhD thesis declares CC BY-NC-ND 4.0; it allows redistribution under stated conditions but not modified versions. Do not upload altered thesis figures or derivative visualizations without permission.
- The 2022 *Heat Transfer Engineering* paper is identified in the repository as CC BY-NC-ND 4.0. Preserve attribution and do not distribute altered figures or derivative visualizations without a rights review.
- The 2020 *Processes* article is CC BY 4.0. This supports reuse of its openly licensed article content with attribution and license compliance; it does not grant rights to the refinery's underlying confidential Historian records.
- Publication open access does not imply the underlying plant data are open or redistributable.

## 2.7 REF-X acceptance

**Closed:** primary-publication lineage review, 1,240-day/22-channel boundary, 1,174-day E04 boundary, separation of 200-day thesis fitting subset from 445/729 E04 split, missing-data/outlier methodology, heat-balance limitations, measured-versus-soft-sensed distinction, model-output classification, Table 3/4 source boundary and license review.

**Accepted as:** high-value industrial refinery case family; same-site temporal validation methodology; thermal/hydraulic fouling model reference; HEN geometry, stream and cleaning-parameter source where licensing permits.

**Not accepted as:** acquired raw 1,240-row or 1,174-row Historian file; independent cross-refinery validation; direct pressure-drop validation; exact-zero energy-balance benchmark; or independently observed cleaning schedule for the 2022 optimization scenario.

**Remaining acquisition only:** authorized 1,240-day 22-channel export, separate E04 1,174-day data, original dates/timezone/tags, raw and filtered/imputed copies, missingness and outlier masks, cleaning/shutdown/bypass work orders, original Table 4 export, exact cross-publication row-overlap crosswalk, and written research/redistribution permissions.

---

# 3. Cross-family conclusion and modelling implications

1. Preem is the strongest published industrial evidence here for combining thermal performance and measured pressure-drop information to infer deposit thickness and ageing, but its derived deposit states are not direct sensors and raw series are unavailable.
2. REF-X is the strongest published same-site temporal prediction case among these sources, with a clearly stated 445-day estimation / 729-day prediction split for E04. It remains same-site temporal prediction, not external validation.
3. The 1,240-day network record and 1,174-day E04 record belong to a linked hot-end network family. Exact overlap is unknown; never concatenate or count as independent until an anonymized author crosswalk resolves it.
4. The 2022 37-exchanger model benchmark must not be misrepresented as 37 independent plant datasets.
5. The 2022 optimization's 1.4% cost difference is a comparison between two models under the same simulated decisions, not measured economic validation.
6. Both families demonstrate why target provenance matters: Rf, thickness, conductivity and blockage are inferred/modelled quantities. Keep primary measurements and derived states in separate fields.
7. For our research, these sources can define physics checks, sensitivity bounds, and a temporal-validation protocol. They cannot currently supply the raw independent test set required for a data-driven refinery model.

## Primary references

- Ishiyama et al. (2017 conference / 2019 online, 2020 issue), Preem and US deposit ageing: https://doi.org/10.1080/01457632.2018.1522072
- Open conference paper: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/02_Ishiyama_Quantifying-Implications-of-Deposit-Aging-from-Crude.pdf
- Cambridge-hosted full text: https://api.repository.cam.ac.uk/server/api/core/bitstreams/217f097e-a856-4819-a22c-38190adf9e84/content
- Lozano Santamaria & Macchietto (2020), Processes 8(12), 1623: https://doi.org/10.3390/pr8121623
- Diaz-Bejarano, Coletti & Macchietto (2019), E04 shell-side fouling: https://doi.org/10.1080/01457632.2018.1446814
- Lozano-Santamaria & Macchietto (2022), dynamic refinery preheat train model: https://doi.org/10.1080/01457632.2021.1963537
- Lozano Santamaria (2020), Imperial PhD thesis: https://doi.org/10.25560/96766
