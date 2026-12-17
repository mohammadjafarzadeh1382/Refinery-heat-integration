# ExxonMobil — seven crude preheat trains and multi-cycle thermal-hydraulic fouling data (2016–2017)

**Audit date:** 2026-12-17  
**Primary source:** Chunangad, K. S., Chang, R. Y., Casebolt, R. P., et al. (2017). “Evaluation and Prediction of the Thermal and Hydraulic Performance of Crude Preheat Exchangers.” *Proceedings of the International Conference on Heat Exchanger Fouling and Cleaning 2017*. PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/01_Chunangad_Evaluation-and-Prediction-of-the-Thermal.pdf  
**Related preliminary source:** Chunangad, K. S., Chang, R., Curcio, L., & Casebolt, R. (2016). “(186b) Consider Thermal and Hydraulic Impacts of Fouling in Crude Preheat Exchanger Design.” AIChE Annual Meeting abstract/program record, ExxonMobil Research and Engineering.

## 1. Executive conclusion

The 2017 paper reports a large industrial data effort from **seven different crude preheat trains**, with operating data from many exchanger run-cycles and several cleaning events. It distinguishes:
- an earlier thermal-only data collection phase from six trains;
- a newer thermal-and-hydraulic phase with daily data for 25 crude-side exchangers across two preheat trains over five years;
- model evaluation/prediction against a separate set of 12 exchangers in six trains over 23 run-cycles from the earlier project.

After data quality/reconciliation filtering, the paper reports **14 of 25 exchangers**, **61 of 108 possible operating years**, and **58 operating run-cycles** used for parameter estimation. The run-cycle durations span **102–1,584 days**. The 2017 article describes over 100 years of combined plant operation/experience across the broader dataset/validation effort; this is not the duration of one continuous historian file.

The 2016 AIChE abstract is a preliminary related presentation from the same ExxonMobil team on seven crude preheat trains, thermal/hydraulic impacts and Ebert–Panchal model use. Treat 2016 and 2017 as one likely research/data lineage, not two independent acquisitions, unless the authors provide an explicit acquisition manifest.

## 2. Data phases and asset scope

### Phase 0 / earlier project
- Thermal-performance measurements from six crude preheat trains.
- The 2017 paper uses these data to assess/predict 12 exchangers in six trains over **23 run-cycles**.
- Exact row counts, sample cadence and absolute date boundaries are not disclosed in the accessible paper.

### Phase 1 / newer thermal-hydraulic acquisition
- Daily thermal and hydraulic data for crude on the tube side of **25 heat exchangers** between desalter and furnaces.
- These 25 exchangers are distributed across **two different preheat trains**.
- Data cover a **five-year period**.
- Measured variables include flow rates, inlet/outlet temperatures and inlet/outlet pressures; thermal and hydraulic performance are evaluated together.
- The paper also summarizes the wider experience as more than 100 operating years of data across the combined study/validation records.

### Asset/cycle distinctions
The reported 25 exchangers are not 25 refineries. The seven preheat trains are not necessarily seven separate plants; the paper does not disclose plant names or establish a one-to-one mapping of train to refinery. Run-cycles represent continuous operating intervals between relevant cleaning/maintenance events, not additional exchangers or sites.

## 3. Measured, derived and filtered evidence

### 3.1 Measured plant data (M)
The paper explicitly identifies:
- tube-side crude flow rates;
- inlet and outlet temperatures;
- inlet and outlet pressures / pressure drop;
- cleaning or operating run-cycle boundaries;
- crude/feed composition changes and operating conditions where available.

The key methodological contribution is use of both thermal and hydraulic performance, because pressure-drop evolution can reveal deposit growth not captured by heat-transfer duty alone.

### 3.2 Derived quantities (D)
- Heat duty and heat-transfer performance.
- Fouling thermal resistance.
- Hydraulic resistance / pressure-drop behavior.
- Deposit thickness estimates where used by the model.
- Fouling-rate model parameters, including Ebert–Panchal parameter sets.
- Model-based heat-duty and pressure-drop predictions.

These derived states depend on exchanger geometry, flow regime, fluid properties, data reconciliation and model assumptions; they are not direct sensors measuring deposit mass or thickness.

### 3.3 Data-quality filtering
The paper describes consistency checks and data reconciliation:
- grossly inconsistent records are removed;
- heat-balance errors greater than 25% are excluded;
- cleaning events/run-cycles are identified;
- only cycles with sufficient continuous and reliable data are retained.

The final parameter-estimation set includes **14 of the 25 exchangers**, **61 of 108 possible exchanger operating-years**, and **58 run-cycles**. This indicates strong filtering and a smaller analytic cohort than the headline acquisition scope. The 58 cycles are not 58 independent plants.

The raw/filtered row counts, all rejection flags and exact accepted time intervals are not publicly disclosed.

## 4. Model formulation and reported performance

The authors use the thermal/hydraulic observations to fit the Ebert–Panchal class of crude-oil fouling models. The fitting task accounts for:
- crude-side thermal response;
- shear stress / flow regime;
- film temperature;
- deposit thermal conductivity;
- hydraulic penalty and pressure-drop response.

The paper notes identifiability challenges: different parameter sets may fit a limited operating range similarly, and stronger variation in flow/temperature is required to discriminate model parameters.

The article reports that calibrated model predictions can describe heat duty within approximately ±10% and pressure drop within approximately ±0.2 bar for several cases under comparable operating conditions. For the separate validation group, the model generally predicts heat duty within ±20% for similar conditions; significant crude-composition changes can produce heat-duty errors greater than ±50%. These are condition-dependent case results, not a universal model guarantee.

The paper's results reinforce that a fouling model trained on one crude/operating envelope should not be assumed to extrapolate accurately across different crude slates without composition-aware validation.

## 5. Data lineage and independent-count interpretation

| Source | Evidence | Relation | Count treatment |
|---|---|---|---|
| ExxonMobil 2016 AIChE abstract | Seven preheat trains, multi-cycle thermal/hydraulic fouling model motivation | Preliminary presentation by same ExxonMobil team | Related to 2017 program; not a separate dataset by default |
| ExxonMobil 2017 HEFC paper | 25 HXs across two trains/five-year thermal-hydraulic phase; 14/25 selected, 58 cycles; prior thermal-only data from six trains; prediction set 12 HXs/six trains/23 cycles | Main detailed methods/results paper | One multi-train industrial evidence family with distinct Phase-0 and Phase-1 subsets; no row-level files |
| Multiple run-cycles | 58 fit cycles and 23 validation cycles | Same exchanger/train cohort across cleaning/operating periods | Count as operating cycles, not independent datasets/sites |

Do not sum “seven trains”, “25 exchangers”, “58 cycles”, “23 validation cycles” and “over 100 operating years” as if they were the same unit. Each describes a different level of the study design.

## 6. Limitations and acquisition requirements

The paper does not provide:
- refinery/plant names or full train-to-site mapping;
- a full exchanger tag list;
- row-level timestamps or exact start/end dates for all runs;
- raw historian files;
- exact daily data row counts;
- raw quality flags or complete rejected-row manifest;
- complete crude assay/batch histories;
- all cleaning work orders and exact clean/dirty boundaries;
- a data redistribution licence.

An authorized data request should obtain:
1. raw daily time series for the 25-exchanger thermal/hydraulic phase;
2. separate Phase-0 thermal-only files and the 12-HX/23-cycle validation manifest;
3. train/site IDs and exchanger IDs, with anonymized crosswalk if required;
4. timestamps, timezone, cadence, row counts and data-quality flags;
5. exact heat-balance residual/rejection rules and all excluded-row IDs;
6. cleaning work orders and definitions of run-cycle start/end;
7. crude assay and operating-condition metadata;
8. exchanger geometry, roughness, pressure-tap location and instrument accuracy;
9. model code/parameter values and run-cycle-specific prediction results;
10. written research, publication and redistribution permissions.

No author or ExxonMobil contact has been made by this audit. No raw ExxonMobil data were downloaded or committed.

## 7. Audit status

**Completed:** review of 2017 full proceedings paper and related 2016 AIChE abstract; seven-train context; 25-exchanger Phase-1 scope; five-year coverage; input variable classes; quality filtering; 14/25, 61/108, 58-cycle analytic counts; 12-HX/six-train/23-cycle validation scope; error behavior and lineage.

**Open:** plant-to-train mapping, exact timestamps/cadence/row counts, raw historian acquisition, complete cleaning log, crude assay history and data permissions.
