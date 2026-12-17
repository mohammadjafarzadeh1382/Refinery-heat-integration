# TOTAL Normandy and Grandpuits — SmartPM industrial fouling case-study audit (2019)

**Audit date:** 2026-12-17  
**Primary source:** Ishiyama, E. M., Juhel, C., Aquino, B., Hagi, H., Pugh, S. J., & Zettler, H. U. (2019). “Advanced Fouling Management Through Use of HTRI SmartPM: Case Studies from TOTAL Refinery CDU Preheat Trains.” *Proceedings of the International Conference on Heat Exchanger Fouling and Cleaning 2019*. PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/32_Ishiyama-et-al.pdf

## 1. Executive conclusion

The six-author paper reports two real Total refinery CDU preheat-train applications:
1. **TOTAL Normandy refinery** — a post-desalter preheat-train section with 12 shells containing tube inserts, plant cleaning observations and historical performance profiles for selected exchanger shells. The paper includes SmartPM reconciliation and fouling prediction and demonstrates cleaning-schedule optimization.
2. **TOTAL Grandpuits refinery** — a distinct crude preheat train with plain-tube and insert-equipped exchangers, including E31AB and E31CD comparison. It considers the hydraulic limitation imposed by feed/booster pump head and exchanger pressure drop.

Both cases are real refinery applications of the same SmartPM software, but are different refinery sites and different physical networks. They should be tracked as two process/site evidence cases, not merged into one time series. The paper does not disclose raw time-stamped records, exact monitoring cadence, row counts, detailed geometry, crude properties or full cleaning work orders.

**Critical qualification:** the Grandpuits hydraulic simulation is explicitly described by the authors as preliminary, with detailed results still under validation with the refinery at the time of writing. Normandy's cleaning-schedule outputs are generated optimization scenarios for illustration; they are not reported as measured post-implementation savings. Do not convert the modeled economic/energy values to actual realized outcomes.

## 2. Source and site context

The author affiliations identify:
- HTRI (authors Ishiyama, Pugh and Zettler);
- TOTAL Research and Technology Feluy;
- TOTAL Normandy refinery;
- TOTAL Research and Technology Gonfreville.

The abstract describes two case studies from TOTAL refinery preheat trains and states that SmartPM performs advanced data reconciliation, simulates detailed exchanger operation using HTRI shell-and-tube calculation methods, infers fouling resistance for individual shells in shells-in-series, and uses dynamic fouling models to assess network performance.

The case studies are:
- Normandy refinery, France;
- Grandpuits refinery, France.

These are two plant/site-level applications in one publication. The 2019 source does not establish that the 2023 TotalEnergies SmartPM project-proposal paper is either of these two networks. Keep the 2023 case separate pending an explicit site, tag and time-period crosswalk.

## 3. Case Study 1 — TOTAL Normandy refinery preheat train

### 3.1 Physical boundary

- Post-desalter section of the CDU crude preheat train.
- Crude flows on the tube side.
- Crude is split into two parallel branches after the desalter, recombined, then split into four parallel branches before the furnace.
- Twelve shells with tube inserts are shown in the case-study network schematic.
- Tube insert technologies shown include Turbotal and Spirelf products.
- The paper names individual shells/exchanger components including E5A, E1A, E1AB/E1CD, E2A/E2B, E3A/E3B, E4AB/E4CD, E5B, E6A/E6B, E7AB/E7CD/E7E/E7F, E8A/E8B and E9A/E9B across the schematics and cleaning-benefit table. These labels represent shells or shell groups, not necessarily one-to-one independent exchangers.

The detailed plant geometry, crude blend and properties, full shell design data and monitoring dataset are withheld for confidentiality.

### 3.2 Measured and observed plant inputs (M)

The software uses operational/historian data and the paper presents historical trend plots that combine:
- tube-side film heat-transfer coefficient;
- tube-side pressure drop;
- inferred fouling resistance;
- plant observations during cleaning.

The paper explicitly reports that visual observation during exchanger cleaning revealed significant shell-side fouling by a heavy hydrocarbon stream. This is important because a crude-side-only model would miss the dominant fouling on the shell side for the illustrated E1A/E5A evidence. The authors fit a separate heavy-product fouling contribution and compare its predictions with observed behavior.

The paper does not publish:
- raw temperature/flow/pressure tag names;
- data-sampling interval;
- total row count or per-shell row distribution;
- absolute time boundaries of historical series;
- full cleaning log or cleaning-side work-order table;
- crude blend assays or valid-time intervals.

### 3.3 Derived / reconciled quantities (R/D)

SmartPM performs advanced data reconciliation and exchanger simulation. The reported historical fouling profiles use calculated:
- tube-side film coefficient;
- tube-side pressure drop;
- shell- and tube-side fouling resistance;
- exchanger thermal performance;
- clean-state and fouled-state comparison;
- network furnace-inlet-temperature and heat-duty response.

Fouling resistance is inferred from reconciled operating data and heat-exchanger calculations; it is not a direct instrument measurement of deposit mass or thickness. The paper's visual cleaning observation is direct field evidence of shell-side deposits, but no deposit sample composition/thickness or laboratory assay is reported.

### 3.4 Cleaning and optimization scenarios (S)

The network has no bypasses to isolate some exchangers in the last section during operation. The proposed operational strategy shuts down a branch and diverts its flow to other branches during cleaning. The authors apply a heuristic cleaning-scheduling algorithm and produce:
- an illustrative 2018 cleaning schedule;
- ranked lists of individual shells by net benefit;
- group-cleaning alternatives;
- one-, two- and three-year financial/energy projections.

The paper explicitly says the generated schedule is for illustration and does not reflect an actual implemented schedule. The published figures calculate net benefit, furnace inlet temperature increase, network heat-duty increase and cleaning cost under scenarios. Those figures are **simulated decision-support outcomes**, not measured realized savings.

For example, the table ranks shells such as E7CD, E7F, E8B, E9B, E3B and E3A as candidate cleaning actions for 17 August 2018. It also shows negative net benefit for several candidate shells, indicating that cleaning every fouled unit is not necessarily economically optimal. This ranking is a model output for the case study, not a completed cleaning work-order record.

## 4. Case Study 2 — TOTAL Grandpuits refinery preheat train

### 4.1 Physical scope

The second case concerns a different TOTAL refinery CDU crude preheat train at Grandpuits. It includes:
- crude-side fouling as the dominant network limitation;
- feed pump and two crude booster pumps;
- tube inserts on selected exchanger units;
- comparison of E31AB plain-tube units with E31CD tube-insert units.

E31AB and E31CD are reported to have similar exchanger geometry and flow rates, while E31CD is at a hotter network location. The plotted comparison shows negligible increase in fouling for the insert-equipped E31CD relative to E31AB under the reported conditions. This is a case-specific field/model comparison; it is not a randomized or controlled trial isolating the insert effect from all location and operating differences.

### 4.2 Measured/derived hydraulic evidence

The article presents measured and predicted furnace-inlet pressure profiles. The network hydraulic model accounts for:
- feed-pump head;
- booster-pump heads;
- pressure drops across fouled exchangers;
- a minimum allowable furnace-inlet pressure (FIP).

At constant throughput, the model predicts FIP decreasing as fouling increases; the predicted trend is compared against a historical measured FIP decline. The source states that if the minimum FIP cannot be maintained, a throughput reduction becomes inevitable because of the pumping limit.

**Validation qualification:** the authors explicitly state that the Grandpuits hydraulic simulation was preliminary and detailed results were still under validation with the refinery. Do not treat this case as fully validated hydraulic prediction or as an operationally implemented optimization result.

### 4.3 Data availability

No raw Grandpuits historian rows, timestamps, sampling cadence, data count, exact pressure tag IDs, exchanger geometry or full cleaning/event history are disclosed. The article provides plots and model descriptions, not an openly reproducible data file.

## 5. Evidence classification

| Evidence | Class | Comment |
|---|---|---|
| TOTAL Normandy operational temperatures, flow and pressure history | M | Real plant data are described and historical profiles shown; raw rows withheld |
| Visual deposit observation during Normandy cleaning | M / qualitative field observation | Confirms heavy-hydrocarbon shell-side fouling; no sample analysis |
| SmartPM-reconciled operating variables | R | Model/reconciliation outputs; must not be called raw sensor observations |
| Normandy shell-specific fouling resistance and film coefficients | D | Calculated/inferred from operating data and HTRI exchanger models |
| Normandy cleaning rank and 2018 schedule | S | Illustrative scheduling scenario, not actual implementation |
| Normandy multi-year energy/net-benefit projections | S | Counterfactual model economics |
| Grandpuits E31AB vs E31CD fouling trend | M + D | Historical operating trend combined with inferred fouling profiles |
| Grandpuits measured/predicted FIP | M + S/R | Measured pressure profile compared with preliminary hydraulic model |
| Grandpuits hydraulic simulation | S | Explicitly preliminary / still under validation |

## 6. Cross-publication lineage

| Source | Site | Physical scope | Dataset relationship |
|---|---|---|---|
| Ishiyama et al. (2019) Case 1 | TOTAL Normandy | 12-shell post-desalter preheat network with inserts | One industrial case in this paper |
| Ishiyama et al. (2019) Case 2 | TOTAL Grandpuits | Separate CDU preheat network; E31AB/E31CD comparison and pump-limited hydraulic analysis | Second site/application, distinct from Normandy |
| Suarez et al. (2023) TotalEnergies SmartPM proposal | Anonymized TotalEnergies refinery | CDU PHT, 12 upstream shell positions and 14 downstream exchanger elements; campaign covers 18 shells | Same broad vendor/software lineage but site/asset identity is not published; do not merge with Normandy or Grandpuits without crosswalk |

The two 2019 cases must not be collapsed into one physical dataset. Conversely, the paper as a single publication does not mean there is one refinery. It contains two separate site case studies. The 2023 TotalEnergies case is kept separate pending site/asset/date evidence.

## 7. Data-access gaps

Not disclosed:
- raw time-stamped historian exports for either site;
- exact period start/end, sampling cadence and row count;
- complete tag dictionary and quality flags;
- full exchanger geometry and tube-insert design details;
- crude/feed blend properties and time alignment;
- exact cleaning event logs and shell-side/tube-side work scope;
- deposit samples, composition, thickness or lab analysis;
- SmartPM reconciliation residuals and model configuration;
- detailed economic inputs and realized post-implementation outcomes;
- data-use or redistribution permissions.

No authors or TOTAL representatives have been contacted by this audit. No raw plant data were downloaded or committed.

## 8. Required data request

Request separately for Normandy and Grandpuits:
1. anonymized historian exports with timestamps and shell/exchanger IDs;
2. sampling cadence, aggregation, time zone and row counts;
3. temperature, flow, pressure and pressure-drop tag dictionary with units and quality flags;
4. exchanger geometry, tube-insert types, location and design revisions;
5. crude and heavy-product composition histories;
6. exact cleaning work orders, methods, shells/sides cleaned, downtime and inspection findings;
7. visual observations and any deposit sample/laboratory analysis;
8. SmartPM reconciliation equations, clean/fouled reference definitions and residual reports;
9. historical and predicted values separated by origin;
10. cleaning-schedule scenario assumptions, costs and any actual post-implementation measurements;
11. written permission for academic use, publication and redistribution.

## 9. Audit status

**Completed:** review of complete conference paper; two refinery/site boundaries; Normandy 12-shell post-desalter train; Normandy plant cleaning observations and illustrative optimization; Grandpuits E31AB/E31CD tube-insert comparison and pump-limited FIP; preliminary validation qualification; data lineage versus 2023 proposal.

**Open:** raw historian access, row counts/cadence/date ranges, complete tags/geometry, cleaning and deposit-sampling records, validation residuals, realized savings and data-use permissions.


## 10. Bibliographic lineage cross-check — 2026-12-17

The 2019 Heat Exchanger Fouling & Cleaning conference paper is an earlier conference version of the case-study work subsequently published as Ishiyama et al. (2022), *Heat Transfer Engineering*, 43(15–16), 1365–1377, DOI: https://doi.org/10.1080/01457632.2021.1963542. The journal version has an expanded author list including Enrique Gomez Suarez and James Kennedy. Both publications describe the Normandy and Grandpuits SmartPM case-study lineage; they are **not two independent refinery datasets**. Keep the conference and journal texts as two bibliographic versions of the same underlying case-study family unless a source-level crosswalk proves additional independent observations.

Publisher journal record: https://www.tandfonline.com/doi/abs/10.1080/01457632.2021.1963542. It explicitly names Normandy and Grandpuits and confirms the journal metadata. The journal publication does not remove the raw-data access limitations or upgrade the Grandpuits preliminary hydraulic validation statement in the case-study evidence.
