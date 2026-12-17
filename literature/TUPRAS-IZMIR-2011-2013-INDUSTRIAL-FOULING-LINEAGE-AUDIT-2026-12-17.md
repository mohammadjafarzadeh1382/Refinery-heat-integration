# TÜPRAŞ İzmir — diesel hydroprocessing and CDU preheat-train fouling-monitoring lineage audit (2011–2013)

**Audit date:** 2026-12-17  
**Purpose:** Reconcile the 2011 diesel hydroprocessing unit (DHP) case, the 2013 crude-distillation preheat-train (CDU-PHT) case, and the 2013 AIChE software-program summary. Determine which equipment and observations are distinct, what is measured or derived, and what cannot be claimed as an openly acquired dataset.

## 1. Executive conclusion

The publications document a real TÜPRAŞ İzmir Refinery monitoring program that applied simulation and plant instrumentation to two distinct process applications:

1. **Diesel hydroprocessing unit (DHP), 2011:** a four-shell E-2 exchanger installation in the DHP feed/effluent preheat service. A fouling-resistance trend is calculated for a reported 1,710-day service period. The clean-reference coefficient is empirically fitted from the first two days of hourly operating data, with 45 feasible observations.
2. **Crude-distillation CDU preheat trains, 2013:** two trains, upstream and downstream of the desalter, with 18 numbered exchanger positions (E-1 to E-18). Real-time inlet/outlet temperature indicators are installed on shell and tube streams. The paper compares measured operational tube-outlet temperatures with modelled clean-state temperatures for a period whose plots span 26 February 2011 to 18 October 2012.

The 2013 AIChE abstract by TÜPRAŞ authors describes one software approach used in both the CDU preheat trains and DHP feed/effluent exchangers. It is a program-level description, not a third independent refinery dataset.

**Dataset-lineage conclusion:** all three sources are linked to the same İzmir refinery and closely related monitoring software/program. The DHP E-2 application and CDU E-1–E-18 application are separate physical process trains and equipment groups; they must not be merged as one exchanger time series. Conversely, the publications must not be counted as three separate refinery/site datasets. Exact row-level overlap, historian tag IDs, sample cadence and common time periods are not available.

## 2. Source records

### 2.1 2011 DHP publication

Şahin, G., Orman, S., Becer, M., Ayhan, U. B., Özçelik, Y., & Balkan, F. (2011). “Fouling Monitoring in Diesel Unit Preheat Exchangers.” *Proceedings of the International Conference on Heat Exchanger Fouling and Cleaning 2011*, pp. 56–61 (conference pagination 56–61; verify page range against final proceedings PDF before manuscript submission).  
PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/9_Becer_F.pdf

The paper identifies TÜPRAŞ İzmir Refinery and the DHP. It describes the DHP preheat train with exchangers E-1 and E-2; E-2 is the case evaluated in detail. E-2 is shown as a four-shell arrangement, with shell-and-tube construction and multi-pass flow. The design details reported for the selected E-2 case include:
- four shells;
- four tube passes per shell;
- design heat-transfer area approximately 1,843 m²;
- design flow approximately 400 standard m³/h;
- the paper notes that fouling reduced exchanger capacity and reduced flow through the exchanger tubes.

The source schematic shows the four shells arranged in a combined parallel/series configuration. The precise asset tag is E-2 in the paper, but no plant historian tag crosswalk is provided.

### 2.2 2013 CDU publication

Akınç, H. E., Becer, M., Bakır, M., Özçelik, Y., & Balkan, F. (2013). “Fouling Monitoring in Crude Oil Preheat Trains.” *Proceedings of the International Conference on Heat Exchanger Fouling and Cleaning 2013*, pp. 18–20.  
PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/03_Becer_PHT_F.pdf

The affiliations identify TÜPRAŞ Head Office, TÜPRAŞ İzmir Refinery, and Ege University. Two crude preheat trains are selected as pilot applications:
- **First train, upstream of desalter:** E-1 to E-7 (seven exchanger positions).
- **Second train, downstream of desalter:** E-8 to E-18 (eleven exchanger positions, including the common/merging E-12 exchanger).
- Total numbered exchanger positions in the two schematics: **18**.

Temperature indicators are installed at inlet and outlet streams on both shell and tube sides. The paper states that real-time plant data are processed by the developed software and uses the operational outlet temperatures to calculate dirty heat-transfer performance. A clean-state outlet-temperature reference is simulated from exchanger geometry, stream physical properties, flow conditions and heat-transfer correlations.

The figures compare operational and simulated tube outlet temperatures:
- First-train figures show E-1 through E-7.
- The x-axis labels cover 26 February 2011 to 18 October 2012 for most of the train; E-5/E-6 plots show a more limited set of labels ending around 10 July 2012.
- A separate 90-day comparison is shown for E-12, a second-train exchanger.

The paper reports that the exchangers were mechanically cleaned during installation of the monitoring instrumentation and that a typical CDU exchanger cleaning interval is about 3–4 years. It expects operational temperatures to approach clean-state simulated outlet temperatures during the months after cleaning. This is not a complete cleaning-event log or a multi-year set of timestamped cleaning records.

### 2.3 2013 AIChE program abstract

Akınç et al. (2013), “(220c) Novel Approach in Heat Exchanger Fouling Monitoring,” *AIChE Annual Meeting* abstract.  
Abstract record: https://aiche.confex.com/aiche/2013/webprogram/Paper334954.html

The abstract describes a TÜPRAŞ monitoring software based on heat-exchanger simulation, real-time operating data and fouling prediction. It explicitly mentions both crude-oil distillation CDU preheat-train exchangers and DHP feed/effluent heat exchangers at TÜPRAŞ. The author/affiliation overlap with the 2011/2013 conference papers, along with the same industrial company and software program, makes this a program-level summary, not a separate plant or dataset release.

## 3. Measurement and target definitions

### 3.1 DHP E-2 — 2011

The paper defines overall fouling resistance as:

Rf = 1/Ud − 1/Uc

where:
- Ud is the dirty/operational overall heat-transfer coefficient calculated from process measurements;
- Uc is the clean-reference overall heat-transfer coefficient for the same operating conditions.

The dirty coefficient is calculated from four exchanger temperatures (tube- and shell-side inlet/outlet) and process heat duty. The heat duty is based on the tube-side mass flow and heat-capacity relation:

Q = mt cp (Ttube,out − Ttube,in)

The clean-state coefficient is not measured by a clean-state instrument. It is estimated from the first two days of operation using flow-dependent semi-empirical models:
- Model 1: Uc as a function of tube-side mass flow only;
- Model 2: Uc as a function of shell-side mass flow only;
- Model 3: Uc as a function of both shell- and tube-side mass flow.

The source says the clean coefficient is based on hourly operating data and that the number of feasible observations in the first two days is **45**. This 45-point count applies to clean-reference model fitting; it is not the total number of observations in the 1,710-day service history.

For Model 3 the authors compare a least-squares objective S across models:
- Model 1: S = 1,616.93
- Model 2: S = 919.64
- Model 3: S = 462.94

The preferred two-flow model is optimized first with a genetic algorithm, then refined using Nelder–Mead. The refined table reports S=462.939, L=10.946, M=0.151, a=2.343 and B=1.001. Coefficient/parameter symbols should be transcribed from the source with the original equations before any code reproduction; the paper uses inconsistent symbol notation in some paragraphs/tables.

The final fouling-resistance trend is calculated for a **1,710-day service period**. The conclusion describes correlation of tube/shell flow with calculated heat-transfer coefficients on a daily basis. The article does not publish an exact full-series row count, original historian export, exact absolute start/end dates, sensor tag dictionary or a formal cadence table. The first 45 hourly points should not be used to infer the cadence or number of samples for the complete 1,710-day service series.

### 3.2 CDU E-1–E-18 — 2013

The article's Rf definition is again:

Rf = 1/Ud − 1/Uc

- The operational/dirty side uses real-time process measurements, especially stream temperatures; pressure, flow, distillation data and exchanger design information are also part of the software's data requirements.
- The clean reference is computed iteratively from assumed outlet temperatures, average fluid properties, API correlations, Kern/Bell–Delaware heat-transfer calculations and energy balances.
- The iterative procedure calculates a clean outlet-temperature reference. Operational outlet temperatures are then used to obtain the dirty U.
- Rf is an engineering-derived state, not a direct sensor channel.

The 2013 conference article does **not** report:
- number of rows/observations;
- fixed sampling interval or historian polling cadence;
- exact absolute time boundaries for every exchanger series;
- raw tag IDs or instrument quality flags;
- full maintenance/cleaning work orders;
- per-exchanger numeric Rf tables or a separate labelled test set.

It displays operational-versus-simulated temperature plots for the 18 exchanger positions and a detailed 90-day E-12 comparison. These figures are evidence of plant monitoring and model-vs-operation comparison, not a recoverable raw historian file.

## 4. DHP 2011 operating interpretation

The 1,710-day Rf plot shows several distinct regimes:
- Early period (approximately days 0–200): Rf rises markedly. The authors associate this with rundown cracked feed (visbreaker gasoil and light-cycle oil) together with tank feed containing oxygen, which promotes gum formation by free-radical polymerization.
- After the first cleaning: Rf falls sharply; straight-run gasoil from the crude unit with rundown cracked feed does not reproduce the earlier increase.
- Around day 1,400: tank feed is reintroduced; Rf rises again, but at a lower rate because cracked feed is no longer present.
- Around day 1,600: a second maintenance program takes place. Anti-foulant chemical application is associated with a lower subsequent fouling-growth rate.

The plotted day axis gives relative elapsed days; it does not provide absolute event dates or maintenance work-order IDs. The source's narrative is the evidence for the cleaning/maintenance events; their detailed methods, downtime and exact exchanger-side scope are not released.

Negative or near-zero calculated Rf points should be preserved as source observations/estimates and audited against baseline error and measurement uncertainty. They should not automatically be clipped to zero or interpreted as physically negative deposit mass.

## 5. Data-lineage matrix

| Publication | Plant / unit | Physical assets | Data duration | Data resolution / count | Lineage determination |
|---|---|---|---:|---|---|
| Şahin et al. (2011) | TÜPRAŞ İzmir, DHP | E-2, four-shell installation | 1,710 days | 45 feasible hourly points in first two days for clean-baseline fit; full-series row count and cadence not given | One DHP asset application |
| Akınç et al. (2013) | TÜPRAŞ İzmir, CDU | E-1…E-18 across two preheat trains | Plots show roughly 2011-02-26 to 2012-10-18 (with shorter E5/E6 plot extent) | Row count/cadence not given | Distinct CDU assets from DHP E-2; same refinery/software program |
| Akınç et al. (2013 AIChE) | TÜPRAŞ program overview | Both CDU and DHP applications named | Not specified | No dataset size/count | Summary of same program; do not count as a third dataset |

**Correct counting rule:** one refinery/software program, at least two distinct physical process applications (DHP E-2 and CDU E-1–E-18), with independent time series not publicly quantified. The three publications are not three separate refineries and not three proven independent raw datasets.

## 6. Methodological strengths and limitations

### Strengths
- Real operating-data use is explicit and anchored to a named refinery and operating unit.
- The DHP paper connects changes in fouling behaviour with feed composition/operating changes and anti-foulant application.
- The CDU paper covers 18 numbered exchanger positions and uses both shell- and tube-side inlet/outlet temperatures.
- The clean reference is operating-condition dependent rather than a fixed design U applied blindly.
- The monitoring method is a clear virtual-sensor pattern: calculate clean-state performance, compare with current operation, infer Rf.

### Limitations
- Both papers rely on derived Rf, not direct deposit-thickness/mass measurements.
- The clean baseline is model-dependent; DHP Model 3 is fitted using only 45 feasible points from the initial two days.
- DHP full-series row count, exact absolute dates and cadence are missing.
- CDU row count, cadence and per-exchanger raw time series are missing.
- No raw historian CSV, tag dictionary, instrument-quality records or reusable license is published.
- The plotted profiles cannot substitute for raw data or establish exact sampling.
- The 2013 CDU study compares operational temperature data with modelled clean conditions; it does not report a rigorous independent temporal holdout or model error table.
- The DHP day-axis maintenance events are not supported by public work-order data.

## 7. Data-access checklist

An author/company request should seek:
- anonymized timestamped historian exports for DHP E-2 and CDU E-1–E-18;
- exact asset tags and mapping of E-1/E-2 in DHP vs E-1–E-18 in CDU;
- exact time-zone, timestamp and sampling-cadence definitions;
- raw shell/tube inlet/outlet temperature, flow, pressure and available fluid-property signals;
- the 45 first-two-day hourly points and the clean-U fitting script;
- the complete 1,710-day DHP input/output record and all preprocessing filters;
- the full CDU series underlying Figures 4 and 5, including the E-12 90-day data;
- all equations, coefficients, model versions and validation logs;
- exact dates, methods and scope of the first cleaning, second maintenance program and anti-foulant injection;
- instrument calibration, uncertainty and bad-quality flags;
- permissions for academic research, derived-result publication and redistribution.

No author or TÜPRAŞ representative has been contacted by this audit. No raw TÜPRAŞ historian data were downloaded or committed.

## 8. Sources

- Şahin et al. (2011), DHP fouling monitoring: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/9_Becer_F.pdf
- Akınç et al. (2013), CDU crude preheat trains: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/03_Becer_PHT_F.pdf
- Akınç et al. (2013), AIChE abstract: https://aiche.confex.com/aiche/2013/webprogram/Paper334954.html

## 9. Audit status

**Completed:** source-level review of the DHP 2011 paper, CDU 2013 paper and AIChE 2013 abstract; equipment lineage, process boundaries, real vs simulated signals, Rf derivation, clean-U calibration, 45-point clean-baseline sample, 1,710-day DHP horizon, DHP operating/maintenance periods, CDU E-1–E-18 structure and plotted period extracted.

**Open:** raw historian acquisition, total record counts, precise cadence, exact date boundaries for the DHP series, instrument tag dictionary, maintenance work orders and data-use permissions.
