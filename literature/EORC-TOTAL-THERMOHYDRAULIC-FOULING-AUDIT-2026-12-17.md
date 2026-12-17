# EORC and TOTAL Normandy/Grandpuits — thermo-hydraulic evidence audit

**Audit date:** 2026-12-17  
**Scope:** EORC E155AB operating-data boundary and processing lineage; TOTAL Normandy/Grandpuits case-study boundary, publication lineage and Grandpuits refinery chronology.  
**Disposition:** Source-level QA extension. No raw historian export acquired, no model rerun, no new process time series created.

## 1. Executive decisions

1. EORC E155AB's 1,256-day interval is a real industrial thermo-hydraulic evidence window between two major shutdowns. It is not a public downloadable raw CSV. The paper describes filtering, removal of about 9% gross-error measurements, interpolation of intermittent shell-side outlet temperatures, and heat-balance reconciliation of shell-side inlet temperatures.
2. The E155AB study includes useful measured channels: tube-side pressure drop, tube-side inlet/outlet temperatures and flow, shell-side flow, and intermittently available shell-side outlet temperature. The source does not establish a uniform high-frequency Historian cadence or publish the complete raw timestamped export.
3. Published duty and pressure-drop trends are calculated from primary measurements; apparent deposit thickness, effective conductivity and composition histories are model-inferred. Keep these layers separate from directly measured process channels and end-of-run laboratory deposit chemistry.
4. EORC E155AB and E155X are distinct exchangers in parallel preheat trains. The E155X tube/deposit characterization is not an E155AB time-series extension. The seven 2018 foulant sample records are deposit chemistry/context, not operational time-series rows.
5. The TOTAL 2019 conference paper and 2022 journal paper are publication versions of the same two-site case-study family: Normandy and Grandpuits. They are not separate datasets and must not be merged across sites.
6. The TOTAL SmartPM paper does not disclose timestamped monitoring rows, sampling cadence, tag dictionary, full exchanger geometry, or actual cleaning work orders. The Normandy schedule is explicitly illustrative; the Grandpuits hydraulic simulation was preliminary and still under validation in the paper.
7. Grandpuits conventional crude refining stopped in March 2021 according to TotalEnergies' official site. Therefore the repository ID suffix 2019-2022 denotes the publication lineage, not a demonstrated 2019–2022 continuous operating-data period. Do not treat it as a 3-year process dataset.

## 2. EORC E155AB: measurement and processing boundary

### 2.1 Operating window and equipment
The 2017 Applied Energy study analyses 1,256 days between two major shutdowns, after a network structural change intended to improve coil inlet temperature and reduce fouling in E155AB. E155AB consists of two AET shells in series, E155B followed by E155A on the crude tube side, with two tube passes per shell. The heating fluid is VGO on the shell side.

### 2.2 Channels and temporal limitations
The source identifies the following measured channels:
- tube-side differential pressure;
- tube-side inlet temperature;
- tube-side outlet temperature;
- tube-side flow rate;
- shell-side flow rate;
- shell-side outlet temperature, reported intermittently with gaps.

The paper does not publish the complete row-level historian file, timestamp column, timezone, exact sampling interval, tag IDs, calibration history or full missingness mask. It is not valid to infer a regular daily/hourly cadence solely from plotted profiles.

### 2.3 Filtering and reconstruction
The paper states:
- gross-error points were removed, amounting to about 9% of measurements;
- available shell-side outlet temperatures were interpolated;
- shell-side inlet temperatures were reconciled using an exchanger heat balance.

Accordingly, any future export or reconstruction must preserve at least four distinct data states: original measured value, gross-error exclusion flag, interpolated value, and heat-balance-reconciled value. The paper's reconciled analysis input must not be relabelled as raw measured Historian.

### 2.4 Published trends and model-derived outputs
The paper reports tube-side duty declining from approximately 30 MW after the first shutdown to about 9–10 MW after around 700 days. Tube-side pressure drop rises from approximately 1.7 bar to nearly 4.5 bar. These are source-reported trend values; they are not a substitute for raw samples.

The end-of-run tube-side deposit had an average measured inorganic content of 58.6 wt% (E155A/E155B samples averaged); the shell-side deposit was reported as 70 wt% inorganic. The paper also compares model-inferred inorganic fractions (for example 52.0 wt% under the co-continuous conductivity model) against measured deposit composition. Do not treat the model estimate as an additional independent laboratory measurement.

The apparent deposit thickness, conductivity and radial composition histories are inverse/model outputs inferred from primary thermo-hydraulic measurements. They must be stored as derived outputs with model version, assumptions, uncertainty and input lineage, not as sensor channels.

### 2.5 Suitability
EORC is high-value for:
- method benchmarking of thermo-hydraulic fouling diagnosis;
- checking the importance of pressure-drop channels alongside thermal indicators;
- deposit composition and inorganic/organic interpretation;
- comparing inferred deposit profiles with end-of-run laboratory samples.

EORC is not yet suitable for:
- raw time-series ML training;
- an independent raw-Historian temporal test;
- a fully independent refinery validation claim;
- claiming exact sample cadence or reconstructing a timestamped 1,256-day CSV from figures.

## 3. TOTAL Normandy and Grandpuits: two sites, one publication family

### 3.1 Publication lineage
The 2019 HECF proceedings paper and the 2022 Heat Transfer Engineering journal article carry the same title and discuss the same Normandy and Grandpuits case studies. They are publication versions within one evidence family, not two independent datasets.

### 3.2 Normandy
The article describes a post-desalter preheat train with parallel branches, tube-insert services, and fouling examples E5A (crude/tube-side) and E1A (heavy-product/shell-side). Cleaning constraints are topology-dependent. Crucially, the proposed/optimized cleaning schedule is expressly illustrative and is not the actual refinery cleaning history. Economic values are scenario assumptions, not measured plant costs.

### 3.3 Grandpuits
The paper compares plain-tube E31AB and insert-equipped E31CD services, describes crude-side fouling and hydraulic constraints involving pump capacity and minimum furnace-inlet pressure. The paper itself qualifies the detailed hydraulic simulation as preliminary and under validation with the refinery. It cannot be cited as independently validated hydraulic ground truth.

### 3.4 Confidentiality and missing data
The publication does not provide row-level Historian exports, timestamps, cadence, complete tags/units, per-exchanger record counts, cleaning work orders, full exchanger geometry, crude properties or actual site economics. SmartPM's data reconciliation and model outputs are described, but the public case study is not a reproducible data release.

### 3.5 Grandpuits chronology
TotalEnergies' official announcement (24 September 2020) stated that crude refining would be discontinued in Q1 2021. Its official Grandpuits site now states that refining stopped in March 2021. Thus the 2019–2022 suffix in this repository's evidence-family ID must not be interpreted as a 2019–2022 operating series. The precise operating dates underlying the SmartPM plots remain undisclosed.

## 4. Dataset-role decision matrix

| Evidence family | Raw row-level data | Strongest evidence | Appropriate role now | Not justified |
|---|---|---|---|---|
| EORC E155AB | Not public/acquired | 1,256-day thermo-hydraulic case, measured ΔP/T/flow and deposit chemistry | Published industrial benchmark / method validation after source-level reproduction | Raw ML training or independent raw-data test |
| EORC E155X | No full time series | Separate parallel-train exchanger, tube sample and radial SEM-EDX profile | Deposit structure/composition cross-check | Merge into E155AB chronology |
| EORC 2018 seven samples | Published tables transcribed | Solvent fractions and elemental composition | Deposit chemistry analysis | Process time series |
| TOTAL Normandy | Confidential | Fouling monitoring, network topology and cleaning constraints | Qualitative/algorithmic cleaning-decision case | Treat illustrative schedule as actual events |
| TOTAL Grandpuits | Confidential | Fouling and pump/furnace-inlet hydraulic constraint case | Qualitative hydraulic case-study context | Independent hydraulic validation or post-2021 refining series |

## 5. Acquisition request specification

### EORC
Request a de-identified E155AB historian export covering the 1,256-day window, with:
- timestamp, timezone, sampling interval and original tag IDs;
- tube-side ΔP, tube inlet/outlet temperature and flow;
- shell-side flow and all available shell temperatures;
- quality flags, instrument calibration/maintenance history and raw missingness;
- original gross-error exclusions and exact 9% rejection mask;
- original interpolation and heat-balance reconciliation procedure and output;
- shutdown, cleaning, desalter, crude-feed and network-change event log;
- E155A/E155B shell-specific geometry and the mapping of every channel to equipment.

Ask for E155X as a separate export/sample dossier, not appended to E155AB. Request the thesis/project materials already identified in additional-source-leads.md.

### TOTAL Normandy and Grandpuits
Request separate anonymized exports for each site:
- site, CDU, exchanger and shell tags;
- timestamp/timezone/cadence and row counts;
- raw and reconciled measurements separately;
- exchanger geometry and insert specifications;
- crude/product properties and operating envelopes;
- actual cleaning work orders and shutdown/branch-diversion events;
- Grandpuits hydraulic validation report, measured-vs-model residuals and acceptance sign-off;
- explicit distinction between historical measurements, SmartPM inferred fouling states and scenario outputs.

## 6. Repository changes required

- Extend EORC source-evidence ledger with the 1,256-day measurement boundary, 9% gross-error exclusion, shell-temperature interpolation/reconciliation and model-derived-output distinction.
- Update EORC validator expected evidence-row count.
- Extend TOTAL source-evidence ledger with official Grandpuits refining-stop chronology and explicitly state that the ID suffix refers to publication years, not the process-data time span.
- Update TOTAL validator and QA/README to keep the two sites and illustrative/preliminary model outputs separate.
- Keep the master register classification as source-evidence only; no raw Historian acquisition or independent validation is claimed.

## 7. Sources reviewed

- Mozdianfard & Behranvand (2013), EORC field study, DOI 10.1016/j.applthermaleng.2012.08.025: https://doi.org/10.1016/j.applthermaleng.2012.08.025
- Díaz-Bejarano et al. (2017), E155AB thermo-hydraulic case, DOI 10.1016/j.apenergy.2017.10.018; full manuscript: https://bura.brunel.ac.uk/bitstream/2438/18832/1/FullText.pdf
- Ishiyama et al. (2022), TOTAL SmartPM cases, DOI 10.1080/01457632.2021.1963542: https://doi.org/10.1080/01457632.2021.1963542
- TotalEnergies (2020-09-24), Grandpuits refinery conversion announcement: https://totalenergies.com/newsroom/energy-transition-total-investing-more-eu500-million-convert-its-grandpuits-refinery-zero/
- TotalEnergies official Grandpuits site, refining ceased March 2021: https://grandpuits.totalenergies.fr/totalenergies/notre-projet-pour-grandpuits/le-site-de-grandpuits

## 8. Acceptance

**CLOSED:** EORC 1,256-day data-boundary review; EORC measured/reconstructed/model-derived separation; TOTAL two-site and publication-version lineage; Grandpuits cessation chronology; suitability classification.

**OPEN:** original EORC and TOTAL historian acquisition; exact timestamps/cadence/tag dictionaries; maintenance-event crosswalk; independent model reproduction; Grandpuits hydraulic validation report.

No raw Historian records, synthetic time-series observations, or digitized graph traces were created in this audit.