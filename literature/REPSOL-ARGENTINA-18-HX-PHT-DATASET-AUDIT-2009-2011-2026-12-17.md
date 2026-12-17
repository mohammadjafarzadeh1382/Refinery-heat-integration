# Repsol Argentina — 18-exchanger crude preheat train evidence and lineage audit (2009–2011)

**Audit date:** 2026-12-17  
**Scope:** Reconcile the 2009 YPF Argentina case study and the 2011 SmartPM case-study reuse; distinguish field-data evidence, reconciled values and simulated cleaning/operating scenarios.

## 1. Primary sources

1. Ishiyama, E. M., Wilson, D. I., Paterson, W. R., Heins, A. V., & Spinelli, L. (2009). “The Importance of Scheduling and Desalter Control of Preheat Trains of Crude Distillation Units: A Case Study.” *Proceedings of the International Conference on Heat Exchanger Fouling and Cleaning VIII*, peer-reviewed, pp. 53–60 (verify final pagination against proceedings version). PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/8_Ishiyama_F.pdf
2. Ishiyama, E. M., Pugh, S. J., Paterson, W. R., Polley, G. T., & Wilson, D. I. (2011). “Management of Crude Preheat Trains Subject to Fouling.” *Proceedings of the International Conference on Heat Exchanger Fouling and Cleaning 2011*, peer-reviewed, pp. 31–38. PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/5_Ishiyama_F.pdf

The 2011 Case Study 2 explicitly identifies a **REPSOL refinery preheat train in Argentina consisting of 18 heat exchangers** and states that its network, exchanger parameters and crude properties are those reported in Ishiyama et al. (2010). The 2009 paper, with YPF engineering affiliations, also analyzes an Argentine refinery network consisting of 18 exchangers with a desalter and flash tower. The common country, 18-HX network, desalter/flash configuration and explicit reference back to an earlier study make these records a **high-confidence related network lineage**. The accessible 2011 paper's direct citation is to Ishiyama et al. (2010), not to the 2009 conference paper, so the exact identity of every asset and every raw observation across the 2009 and 2011 documents remains a candidate relationship rather than proven row-level identity.

## 2. Physical process boundary

The network represents a crude distillation unit preheat train (PHT) including:
- 18 shell-and-tube exchanger positions;
- desalter;
- flash tower / preflash section;
- furnace / coil inlet;
- multiple streams and branches, including heavy gas oil (HVGO);
- a pair of exchangers 6A/6B immediately upstream of the desalter, treated as control exchangers for desalter inlet temperature;
- four exchangers 8A–8D sharing the HVGO hot-side stream;
- downstream exchanger group 9A–9E.

This is a network-level process application. “18 heat exchangers” is not a count of 18 separate refinery datasets or 18 independent measurement files. The papers do not expose all plant equipment tag IDs in a historian crosswalk.

## 3. Time-series evidence and availability

The 2009 paper reports that refinery operating data were collected over a **nine-month period**, filtered and used to generate fouling-resistance-versus-time profiles for each exchanger. It does not disclose:
- exact start/end calendar dates for the nine-month interval;
- sample cadence or historian polling interval;
- raw row counts per exchanger or per signal;
- full tag names / tag-to-exchanger map;
- exact number of observations retained after filtering;
- an openly downloadable historian file.

The 2011 paper's Case Study 2 reuses the 18-HX Repsol Argentina case as reported in Ishiyama et al. (2010). It compares exchanger fouling-rate estimates with maximum film temperature and average tube-side velocity. It does not publish a second row count or a new sampling schedule. Therefore the 2009 and 2011 papers should be treated as related publications within one likely network/data lineage, not two independent refinery datasets.

## 4. Measurements, reconciliation and derived targets

### 4.1 Measured/plant-origin variables (M)

The 2009 paper describes plant operational data and its heat-balance quality check in terms of:
- hot- and cold-side inlet/outlet temperatures;
- mass flow rates;
- heat capacities / thermo-physical properties associated with the process streams;
- process operating state and unit availability;
- exchanger operating conditions used to calculate heat duty.

The 2011 SmartPM methodology describes monitoring indicators populated with time-dependent flow rate, temperature and/or pressure values. It can obtain values from DCS or an external data historian.

The public case study does not give a complete signal-by-signal DCS tag dictionary or a full numeric raw-data table.

### 4.2 Reconciled values (R)

The 2009 filtering pipeline has two important steps:
1. Remove periods of process upset, including periods when a unit is taken offline for cleaning.
2. Select data only when hot-side and cold-side heat duties agree within a specified tolerance based on measurement and property uncertainties.

The reported percentage of data accepted varies from **30% to 85%** across exchanger datasets. This is a material data-quality fact: the published fouling trends are derived from a filtered subset of operational history, not every historian row.

Reconciled flow/temperature/heat-balance data should be stored separately from raw sensor data. The authors use reconciliation to create reliable operating parameters and fouling-resistance profiles; missing data can also be generated by the SmartPM simulation/reconciliation workflow. Generated values must not be labelled as measured observations.

### 4.3 Derived quantities (D)

- Heat duties of hot and cold streams.
- Overall heat-transfer coefficients and log-mean temperature differences.
- Fouling resistance (R_f) time profiles.
- Local fouling rate from regression/smoothing of (R_f(t)).
- Maximum film temperature and average tube-side velocity.
- Model coefficients fitted to fouling-rate data.

The paper fits three continuous/differentiable fouling-resistance trend forms to the Rf-time profiles to estimate local fouling rates. These trend equations are used to interpolate the data for comparison with fouling models; they are not themselves the final physical fouling models.

### 4.4 Simulated results (S)

The 2009 paper uses the extracted fouling-rate patterns to simulate network performance and compare:
- no cleaning / no bypass control;
- cleaning only;
- cleaning combined with bypass control.

These are modeled scenarios rather than recorded post-implementation measured savings. The 2011 paper similarly uses the fouling-rate estimates and SmartPM simulator to manage cleaning and operating decisions.

## 5. Main technical findings

- Chemical reaction fouling is expected to dominate downstream of the desalter.
- The 2009 case reports exchanger fouling-rate trends for 18 positions; the data show that fouling differs materially between equipment in the same PHT.
- Exchangers 7 and 9A–9E show increasing fouling rate with increasing maximum film temperature and decreasing average tube-side velocity, consistent with the Ebert–Panchal model.
- Exchangers 8B–8D show anomalous behavior, possibly related to poor desalter operation / water carry-over, or possible shell-side fouling. The authors state more work is needed to determine the cause.
- Only a subset of data meets the specified heat-balance acceptance criteria (30–85% by exchanger dataset), so the source-derived trends have a selection bias toward reliable operating periods.
- The simulated management cases predict that cleaning/bypass strategies can improve the desalter inlet-temperature envelope, but these results are not measured intervention outcomes.

## 6. Lineage decision

| Publication | Evidence | Relationship | Counting rule |
|---|---|---|---|
| Ishiyama et al. (2009) | Nine months of plant operating data; 18-HX Argentine PHT; Rf trends per exchanger after data reconciliation | YPF Argentina case; full raw data unavailable | One source-reported PHT data lineage |
| Ishiyama et al. (2011), Case Study 2 | 18-HX Repsol Argentina PHT; fouling rates compared with film temperature and tube-side velocity; explicitly based on prior 2010 work | Strongly related to same 18-HX Argentine network; exact row overlap not shown | Related publication / continuation, not a second confirmed data file |
| Ishiyama et al. (2011), Case Study 1 | Separate well-instrumented refinery example for missing temperature/reconciliation scenarios; plant identity withheld | Not proven to be Argentina case | Model/data-reconciliation demonstration; do not merge |
| Ishiyama et al. (2011), Case Study 3 | Example network used to demonstrate simulation/retrofit/cleaning schedule capability | Model demonstration | Simulation only, not a new industrial historian dataset |

## 7. Limitations and data-acquisition gaps

- No raw time-stamped CSV or historian export was found.
- The nine-month coverage has no published calendar start/end dates or sampling interval.
- The retained row count and per-exchanger counts are not reported.
- 30–85% data acceptance indicates substantial filtering, but exact retained row IDs and rejection logs are unavailable.
- The source does not provide complete instrument tag IDs, accuracy/calibration, pressure-drop coverage or data-quality flags.
- Cleaning periods are excluded during data reconciliation, but full cleaning work orders, exact dates and methods are not supplied.
- The 2011 paper's 18-HX case is explicitly associated with earlier work (2010); it should not be counted as a second independent raw acquisition.
- A 2009 YPF affiliation and a 2011 Repsol label are in the same Argentine refinery case lineage, but the corporate/site history and exact data transfer/crosswalk should be confirmed before asserting the same legal owner or same raw data file.

## 8. Required data request

Request from the corresponding authors / refinery data owner:
- anonymized nine-month historian export with timestamps and per-HX IDs;
- exact start/end dates, cadence and time zone;
- complete tag names and mapping to the 18 exchanger positions;
- raw and reconciled datasets as separate files;
- heat-balance tolerance equations and all accepted/rejected row IDs;
- process-upset and cleaning-event log;
- crude blend and fluid-property data with valid-time intervals;
- exchanger geometry / design parameters for all 18 units;
- the detailed 2010 source referenced by the 2011 paper and any row-level overlap declaration;
- SmartPM model version and equations used for clean-state simulation / Rf extraction;
- data-use, citation, publication and redistribution permissions.

No author or Repsol/YPF representative has been contacted by this audit. No raw plant data have been acquired or committed.

## 9. Audit status

**Completed:** review of 2009 full paper and 2011 Case Study 2; 18-HX network boundary; nine-month record duration; data-reconciliation logic; 30–85% acceptance range; fouling-trend findings; related-publication lineage and simulation-vs-field distinction.

**Open:** exact calendar period, cadence, row counts, raw historian acquisition, exchanger tags, cleaning work orders, precise 2009/2010/2011 row lineage and permission.
