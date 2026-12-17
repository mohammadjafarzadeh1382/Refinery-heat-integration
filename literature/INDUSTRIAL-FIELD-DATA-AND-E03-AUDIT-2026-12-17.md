# Industrial field-data audit: Preem/US refinery cases and public E-03 dataset claim — 2026-12-17

## Executive finding

This pass identified two high-value additions to the refinery evidence map:

1. Ishiyama et al. (2017), a full conference paper using real monitoring data from Preem Göteborg (Sweden) and a separate US refinery exchanger with a three-year performance history and dated cleaning actions.
2. A public student project/repository claiming an industrial crude preheat exchanger dataset (E-03, nominally 64,000 records), but whose notebook reveals major target leakage and whose actual CSV is not present in the repository inspected. It is not accepted as a validated fouling dataset.

The pass also inspected full text of Loyola-Fuentes et al. (2018) and the accessible accepted manuscript of Loyola-Fuentes & Smith (2019), correcting their classification: both described workflows are tested on simulated data, not independent raw plant historian records.

---

## FOU-30 — Ishiyama et al. (2017): Preem Göteborg + US refinery deposit-aging case studies

**Citation:** Ishiyama, E. M., Falkeman, E. S., Wilson, D. I., & Pugh, S. J. (2017). “Quantifying Implications of Deposit Aging from Crude Refinery Preheat Train Data.” *Heat Exchanger Fouling and Cleaning – 2017*, ISBN 978-0-9984188-0-3. Conference full text: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/02_Ishiyama_Quantifying-Implications-of-Deposit-Aging-from-Crude.pdf. Related journal version: *Heat Transfer Engineering* 41(2), 115–126, DOI 10.1080/01457632.2018.1522072.

### Evidence classification
- Preem case: real refinery monitoring data supplied by Preem Raffinaderi AB, Göteborg, Sweden.
- US case: real refinery monitoring data for one individual exchanger downstream of the desalter.
- This is not a public raw time-series release. The paper presents derived time plots, operating ranges and cleaning event dates, not a downloadable row-level historian file.
- The two cases are distinct plants/case studies within one paper; they must not be treated as two independent raw datasets already acquired.

### Case 1 — Preem Göteborg
Verified from the full conference paper:
- Plant: Preem Göteborg refinery, Sweden; acknowledgement explicitly thanks Preem Raffinaderi AB for supplying monitoring data.
- Process scope: a section of CDU crude preheat train downstream of the desalter; crude splits into five branches and is heated through shell-and-tube exchanger groups before the furnace.
- Three exchanger groups analyzed: E45, E5AB and E50ABC. All had crude on tube side; shell-side streams included LCR, HILGO and MCR.
- Monitoring variables: stream temperatures, flow rates and gauge pressures where available. Pressure-drop measurements span exchanger groups. Tube-side crude pressure drop is used to infer deposit thickness.
- Reported effective area per shell: E45 730 m²; E5AB 405 m²; E50ABC 260 m².
- E45: approximately 1,500 tubes per shell and four tube-side passes.
- E45 monitoring intervals are shown in figures around 9 Aug–3 Sep 2015 and 25 Sep–7 Oct 2015. The paper does not disclose sampling cadence or row count.
- Deposit thermal conductivity is inferred from coupled thermal/hydraulic performance. The paper explores uncertainty in surface roughness (43 and 200 μm) and ±10% pressure-drop measurement uncertainty.
- The reported inferred deposit conductivity spans roughly 0.1–0.9 W m⁻¹ K⁻¹; higher surface temperature is associated with higher maximum inferred deposit conductivity.
- Important limitation: deposits were not sampled/chemically analyzed, so the aging interpretation is inferential rather than direct material assay.

### Case 2 — US refinery
- One individual exchanger downstream of the desalter.
- Monitoring period: three years, approximately 2005–2008 in the plotted series.
- Data reconciliation used to create performance plots.
- Cleaning records explicitly listed:
  - 17–22 Mar 2006: hydroblasting.
  - 22 Jul–9 Aug 2006: gas-oil wash.
  - 25 Mar–5 Apr 2007: gas-oil wash.
  - 8–17 Jan 2008: gas-oil wash.
  - 28 Oct 2008–2 Jan 2009: hydroblasting (reported in the text after the table).
- Fouling resistance changes after cleaning; repeated gas-oil washes show reduced restoration, consistent with a persistent sublayer / aged deposit.
- The paper estimates a cleaning-super-cycle of about 350 days under its proposed scenario and reports an illustrative operating-cost comparison of about US$600/day vs US$710/day, approximately US$40,000/year difference. These are case-specific economic estimates, not universal savings.
- The US refinery is anonymized; the paper does not disclose exact exchanger tag, row count, cadence or full raw tags.

### Methodological significance for the independent refinery-fouling project
This is a rare public source that links thermal and hydraulic measurements to cleaning-method history. It supports a distinct model layer for:
1. fouling state estimation from U / Rf;
2. deposit thickness inference using pressure drop and roughness assumptions;
3. aging-state estimation (fresh vs aged deposit);
4. cleaning-method effectiveness and post-cleaning reset;
5. cost-based cleaning policy.

It also demonstrates why a thermal-only model can miss hydraulic fouling. Pressure-drop data should be treated as a high-value sensor class, not an optional convenience.

---

## FOU-31 — Public E-03 / HEPR student repository: candidate only, rejected for model validation

**Original project:** https://github.com/bhalabalram/heat-exchanger-fouling-prediction  
**Related derivative app:** https://github.com/qamarshafiq/FoulingAI  
**Hugging Face derivative named in the app:** https://huggingface.co/qamarekamil/FoulingAI

### What is verified
- Original README describes a BITS Pilani Goa CHE F315 student project by Sarthak Srivastava, Khushboo Jain, Shaachi Khanna and Balram Bhala.
- README claims an industrial E-03 crude preheat exchanger dataset with about 64,000 rows, downsampled every 10 hours, and 14 input features plus HEPR.
- The original repository contains a notebook at `notebooks/ML_PROJECT.ipynb`; the actual CSV is not present at the expected common paths inspected (`data/heat_exchanger_data.csv`, `dataset.csv`, `data.csv`). The notebook points to a local Windows path `C:\Users\Khushboo\Desktop\DATASET.csv`.
- The notebook's executed output shows `X.shape = (6400, 14)` and `y.shape = (6400,)`, which conflicts by a factor of ten with the README's approximate 64,000 row claim. The raw source file is required to resolve this.
- The notebook has no repository LICENSE file. The derivative FoulingAI README itself warns that the original repository has no licence and asks users to contact the authors before using data beyond coursework.
- The derivative app's README describes 64,000 hourly records and five exchanger columns in a 49-column original file; its dataset view states that the original CSV has five exchangers. These claims are derivative documentation, not independent raw-file verification.
- The derivative app has an explicit data-quality note that the multi-year E-03 HEPR trend cannot be distinguished from zero and that the record contains no visible fouling cycle or cleaning event. Treat this as a warning, not proof of no fouling in the underlying plant.

### Critical target leakage / task-definition failure
The notebook defines:
`HEPR = (m_dot × Cp × (T_out − T_in)) / design_duty`.

However, its 14 input features include:
- tube-side mass flow;
- tube-side heat capacity;
- tube-side inlet and outlet temperatures;
- engineered `delta_t = T_out − T_in`;
- hence all direct terms used to calculate the target are supplied as predictors.

Therefore the model is largely learning an algebraic reconstruction of its target, not predicting future fouling. This is target leakage / target-definition circularity for the claimed fouling-prediction task. In addition:
- `time_hr` and `time_days = time_hr / 24` are redundant features.
- The 80/20 split uses `train_test_split` without `shuffle=False` or a chronological boundary; default random shuffling is used.
- Five-fold CV uses `KFold(n_splits=5, shuffle=True, random_state=42)`, which mixes temporal neighbors across folds and is not a forward-in-time test.
- The reported high R² (including MLR ≈0.9995 in the notebook's CV output) cannot be interpreted as fouling-prediction accuracy.
- The notebook also performs PCA scaling on the complete X matrix before any split for exploratory PCA; this is leakage for any evaluation based on those transformed features, although the separately fitted SVR pipeline scales within its model pipeline.
- The notebook's displayed 6,400-row result conflicts with the README's ~64,000-row claim.
- No cleaning-event labels, independently measured fouling resistance, pressure-drop trend, raw-file hash, license, or verified source citation to a plant owner were established.

### Disposition
**DO NOT USE for supervised fouling-model validation or claim it as an openly reusable industrial dataset.** Retain as a candidate engineering teaching case only, pending:
1. raw CSV delivery and checksum;
2. author confirmation of plant/source, tag definitions, units and sampling cadence;
3. explanation of 6,400 vs 64,000 row discrepancy;
4. written data-use permission/licence;
5. full cycle and cleaning-event provenance;
6. target redesign that removes all algebraic target components from predictors;
7. chronological and exchanger-held-out re-evaluation;
8. independent fouling labels or a clearly relabelled HEPR state-estimation objective.

No CSV was downloaded or committed. No data are considered acquired.

---

## Correction: Loyola-Fuentes 2018 and 2019 evidence class

### FOU-32 — Loyola-Fuentes, Jobson & Smith (2018)
“Fouling Modelling and Mitigation for Crude Oil Heat Exchanger Networks using Reconciled Operating Data.” *Chemical Engineering Transactions*, 70, 193–198. DOI 10.3303/CET1870033.

Full text confirms that operating data are replicated using a rigorous HEN simulation; random noise and bias are added; reconciliation is performed using mass/energy constraints; and fouling model parameters are fitted. This is a simulation/method-development study, not raw plant historian validation. Its contribution is the workflow: redundancy analysis, nonlinear data reconciliation, gross-error detection and parameter fitting.

### FOU-33 — Loyola-Fuentes & Smith (2019)
“Data reconciliation and gross error detection in crude oil pre-heat trains undergoing shell-side and tube-side fouling deposition.” *Energy*, 183, 368–384. DOI 10.1016/j.energy.2019.06.119.

The accepted manuscript explicitly states that the methodology is tested in a simulated case study. The network uses simulated flow/temperature measurements, adds random and biased errors, then reconciles data and estimates fouling parameters. It is not an independent raw refinery dataset. Use it as a methodological reference for the independent refinery-fouling project data reconciliation and sensor gross-error handling, not as evidence of external field performance.

---

## Updated data-quality priorities for the independent refinery-fouling project

1. Add pressure-drop channels and cleaning method/date/quality as first-class fields.
2. Keep thermal fouling, hydraulic restriction, deposit thickness and deposit aging as distinct latent states.
3. For each cleaning event, distinguish chemical wash, hydroblasting/mechanical cleaning, partial cleaning, shutdown and overhaul.
4. Never use a heat-duty ratio calculated from current measured inputs as a predictive target while simultaneously supplying those same inputs as predictors. That is a deterministic calculation task, not independent prediction.
5. If the task is HEPR estimation, use it as an engineering calculation/soft sensor and validate it against independent duty/measurement; do not call it fouling forecasting without temporal and physical evidence.
6. Make chronological split mandatory; use leave-one-exchanger-out and leave-one-cycle-out tests when data span multiple exchangers/cycles.
7. Record source-file row count, hash, cadence, timestamp coverage, gaps, duplicated timestamps, units and data licence before accepting any external dataset.

## Sources reviewed
- Ishiyama et al. 2017 full conference paper: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/02_Ishiyama_Quantifying-Implications-of-Deposit-Aging-from-Crude.pdf
- Ishiyama et al. journal record: https://doi.org/10.1080/01457632.2018.1522072
- Loyola-Fuentes et al. 2018 full text: https://www.aidic.it/cet/18/70/033.pdf
- Loyola-Fuentes & Smith 2019 accepted manuscript: https://research.manchester.ac.uk/files/182561033/FULL_TEXT.PDF
- Original E-03 student project: https://github.com/bhalabalram/heat-exchanger-fouling-prediction
- Derivative FoulingAI project: https://github.com/qamarshafiq/FoulingAI

**Status:** New industrial evidence is source-verified at paper level; no new raw historian files were acquired. E-03 candidate rejected for current model-validation use. Systematic review and data acquisition remain IN_PROGRESS.


## Source-level expansion — Ishiyama et al. 2017 and related 2020 paper

### Preem Göteborg — measured scope and derived deposit state

The full 2017 conference PDF confirms the following evidence chain:
- Plant instrumentation records stream temperatures, flow rates and gauge pressures where available.
- Pressure taps are located at the entrance and exit of exchanger groups; tube-side crude pressure drop is used to infer deposit thickness.
- The analysis calculates fouling resistance Rf and deposit thickness δ from coupled thermal/hydraulic performance, then estimates effective deposit thermal conductivity as λf = δ/Rf.
- This is not a direct deposit mass or laboratory composition measurement. The inferred thermal conductivity depends on the assumed tube roughness and pressure-drop model.
- The paper assumes no significant shell-side product fouling for the three illustrated groups because the shell-side product streams were less prone to fouling and little product-side deposit was seen during cleaning.

The three Preem groups and reported average conditions are:

| Group | Effective area per shell | Clean U range | Crude-side surface temperature | Wall shear-stress range |
|---|---:|---:|---:|---:|
| E45 | 730 m² | 150–300 W m⁻² K⁻¹ | 220–260 °C | 5–15 Pa |
| E5AB | 405 m² | 80–200 W m⁻² K⁻¹ | 180–240 °C | 0.1–5 Pa |
| E50ABC | 260 m² | 100–500 W m⁻² K⁻¹ | 160–235 °C | 0.1–4 Pa |

E45 comprises approximately 1,500 tubes per shell and four tube-side passes. The monitoring analysis uses two roughness assumptions (43 μm and 200 μm) and ±10% uncertainty in measured pressure drop. The crude blend remained relatively similar within each analyzed interval but changed between periods; exact composition is withheld for commercial confidentiality.

For E45 Period A, the inferred surface temperature is 220–240 °C and wall shear stress 7–15 Pa. The fitted deposition coefficient α is 50 h⁻¹ assuming activation energy 43.3 kJ/mol. The fresh deposit conductivity λg is estimated around 0.18–0.22 W m⁻¹ K⁻¹ depending on the roughness assumption. For Period B, inferred deposit thickness stays nearly constant while Rf declines and effective conductivity increases. The fitted distributed-ageing model estimates that the deposit at the start of Period B was already about 20–23 days old, with decay constant ka = 0.04–0.07 day⁻¹. These are fitted/inferred model states, not laboratory-confirmed deposit ages or conductivities.

The authors explicitly state that deposit samples were not chemically/materially analyzed; direct confirmation would require samples collected during shutdown or laboratory experiments. Thus this is strong thermo-hydraulic field evidence for deposit-aging hypotheses, but not a direct material-analysis dataset.

### US refinery — cleaning event record and operational limitations

The second case covers one anonymized exchanger downstream of a desalter. Three years of monitoring data were reconciled into performance plots. The paper discloses five cleaning events:
- 17–22 March 2006: hydroblasting;
- 22 July–9 August 2006: gas-oil wash;
- 25 March–5 April 2007: gas-oil wash;
- 8–17 January 2008: gas-oil wash;
- 28 October 2008–2 January 2009: hydroblasting.

The source notes a plant shutdown at the end of 2008 and says some bypass actions were not recorded and were therefore omitted from calculations. Repeated gas-oil washes produce higher post-cleaning Rf, interpreted as residual aged/coke sublayer and reduced restoration. The authors propose periodic mechanical cleaning after a succession of chemical washes. Their illustrative optimal super-cycle is approximately 350 days; an illustrative cost comparison is about US$600/day versus US$710/day and a net annual difference around US$40,000. These are case-specific calculations based on plant data and an assumed cleaning strategy, not an observed saving after an implemented intervention.

### Data lineage and limitations

- Preem and the US refinery are two separate real refinery case studies in one publication; the paper does not disclose raw time-stamped rows.
- The Preem group tags are disclosed (E45, E5AB, E50ABC), but exact historian tag IDs, row count, sampling cadence and complete time-window metadata are not.
- The US exchanger tag/site identity, row count and cadence are withheld.
- Crude-blend composition is commercially confidential; exact blends cannot be reconstructed.
- The derived δ and λf depend on assumed roughness, pressure-drop uncertainty and model structure.
- No direct material sample validates the inferred aging state.

### Do not merge this with the Ishiyama et al. (2020) visualization paper

Ishiyama, Pugh and Wilson (2020), “Incorporating Deposit Ageing into Visualisation of Crude Oil Preheat Train Fouling,” *Process Integration and Optimization for Sustainability*, 4, 187–200, DOI 10.1007/s41660-019-00104-8, is a separate **model-based visualization study**, not a second release of the Preem/US historian data. Its demonstration case is a 22-shell (six-group) preheat train based on Panchal and Huang-Fu (2000), with modeled three-year behavior, assumed flow/temperature inputs and fouling rates. It uses aging assumptions and deposit-conductivity scenarios to show that heat-duty loss can plateau while hydraulic pressure-drop penalty continues to rise. It is methodologically important, but must be classified as simulation/visualization rather than a new industrial historian dataset.
