# QA report — TOTAL Normandy and Grandpuits SmartPM case studies

**Review date:** 2026-12-17  
**Scope:** 2019 conference paper and 2022 journal version; source-evidence audit only.

## 1. Publication lineage

The 2019 HECF conference paper and 2022 *Heat Transfer Engineering* journal article have the same title and describe the same two TOTAL refinery case studies. They are treated as related versions of one publication family, not two independent datasets.

The case studies are two distinct sites:
- TOTAL Normandy refinery.
- TOTAL Grandpuits refinery.

Do not pool the sites into one process model or assume common exchanger tags, crude properties, geometry, operating conditions or cleaning history.

## 2. Normandy evidence

- The post-desalter crude preheat train is described with two parallel branches, then four branches before the furnace.
- Twelve shells with tube inserts are reported; this is a shell count for insert-equipped services, not an asserted total exchanger count.
- E5A is presented as an example dominated by tube-side crude fouling; E1A is presented as an example dominated by shell-side heavy-product fouling.
- The final network section has no bypasses to isolate individual exchangers during cleaning, so branch shutdown and flow diversion are required.
- The optimized cleaning schedule is explicitly illustrative and does not represent the actual Normandy refinery cleaning strategy.
- The paper's economic assumptions (cleaning cost, outage duration, energy cost, opportunity cost and CO2 cost) are illustrative and explicitly not actual site economics.

## 3. Grandpuits evidence

- Crude-side fouling is identified as the dominant network impact.
- E31AB plain-tube and E31CD insert-equipped exchangers are compared; the source reports similar geometry and flow rates but a hotter surface for E31CD due to its network position.
- Hydraulic constraints involve pump capacity and minimum furnace-inlet pressure.
- Cleaning actions are constrained by branch shutdown/flow diversion and coupled unit cleaning.
- The paper explicitly says the Grandpuits hydraulic simulation was preliminary and its detailed results were still under validation with the refinery.

## 4. Data availability and model limitations

The SmartPM system is described as connected to plant Historian data and performs data reconciliation using temperatures, flows and pressures. Yet the paper explicitly withholds geometry, monitoring data, physical properties and actual economic parameters due to confidentiality.

Not publicly available:
- row-level historian exports;
- timestamps and sampling cadence;
- complete tag dictionary and units;
- per-exchanger record counts;
- raw flow/temperature/pressure series;
- cleaning work orders and event dates;
- actual site-specific economic parameters.

Figures show historical and predicted profiles, but they are not raw measurements. This repository does not digitize them.

## 5. Acceptance

**PASS:** 22-row source-evidence ledger, two-site separation, publication-version lineage, Normandy schedule qualification and Grandpuits preliminary hydraulic-model qualification.

**ACCEPTED AS:** industrial case-study evidence for fouling monitoring, data reconciliation, exchanger cleaning constraints and digital-twin workflow.

**NOT ACCEPTED AS:** raw Historian dataset, independently reproducible HEN case, confirmed implemented cleaning schedule, or fully validated Grandpuits hydraulic model.

## 6. Open actions

1. Request anonymized historian exports and tag dictionary separately for Normandy and Grandpuits.
2. Request exchanger geometry, insert details, crude properties and actual operating envelopes.
3. Request cleaning work orders and actual implementation dates to distinguish recommendations from actions.
4. Request the validation report and measured-vs-model hydraulic residuals for Grandpuits.
5. Request the full 2022 journal article and compare any additions against the 2019 proceedings before updating the evidence ledger.
6. Obtain written permission for research use and redistribution.

## 2026-12-17 site chronology and identifier-scope extension

TotalEnergies' official announcement of 2020-09-24 stated that crude refining at Grandpuits would end in Q1 2021; the company's official Grandpuits site states that refining stopped in March 2021. This chronology does not establish the date range of the SmartPM monitoring data, which the paper does not disclose.

The `2019-2022` suffix in the repository evidence-family ID denotes the conference/journal publication lineage, not a continuous operating dataset period. The 2019 conference paper and 2022 journal article remain related versions of the same two-site case family, not two independent datasets.

The source-evidence ledger now contains 24 rows, including the official site-closure chronology and an explicit repository-scope record. The raw Historian export remains unavailable. Normandy's cleaning schedule remains illustrative; Grandpuits hydraulic simulation remains preliminary/under validation as stated by the paper.

Comparative audit: `literature/EORC-TOTAL-THERMOHYDRAULIC-FOULING-AUDIT-2026-12-17.md`.
