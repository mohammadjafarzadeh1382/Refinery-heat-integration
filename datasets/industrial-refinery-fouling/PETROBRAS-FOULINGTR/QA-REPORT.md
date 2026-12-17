# QA report — Petrobras FoulingTR and linked Brazilian refinery fouling evidence

**Review date:** 2026-12-17  
**Scope:** 2007 monitoring-system description; 2009 network case; 2011 single-HX thermal series; 2011 hydraulic branch study; 2011 three-refinery impact study; 2013 network cleaning model; 2024 FoulingTR programme review.

## 1. Verified evidence and newly added primary-source checks

- **2007:** FoulingTR described at a 360,000 bpd Petrobras refinery with a 25-exchanger preheat train.
- **2011 thermal:** one downstream-desalter exchanger in a 200,000 bpd CDU at a 360,000 bpd refinery; five train branches; 378 estimation points/604 days and 77 post-shutdown prediction points/245 days; source-reported 8.9% average relative prediction error.
- **2011 hydraulic (newly audited):** one Brazilian refinery branch with seven exchangers HE-1A–HE-7A, eight pipe segments and two pressure indicators at branch extremities. Operational flow/pressure-drop plots cover 2007-02 to 2008-03. Effective branch fouling thickness is model-fitted at 0.12–0.54 mm. First-HX Rf is reported as 0.000248–0.001118 m²·K/W using assumed deposit conductivity 0.5 W/(m K).
- **2011 three-refinery impact (expanded):** three anonymized refinery trains have throughputs 190,000/105,000/308,000 bpd and horizons 2,076/1,250/1,574 days. Mean absorbed-energy reductions are 10.5%/16.2%/6.9%. The paper provides aggregate clean/dirty heat-load comparisons and plots, not raw row-level files.
- **2013:** 35 exchangers (IDs 28–62), five branches; 105-week model horizon and 65 optimized cleaning actions. These actions are not historical work orders.
- **2024:** 18-year programme and more than 20 distillation units; programme-level scope, not a continuous public CSV.

## 2. Hydraulic formula check

The 2011 hydraulic paper gives a cylindrical deposit relation. Recalculation with the published HE-1A tube inner diameter (14.85 mm), assumed fouling conductivity (0.5 W/(m K)) and rounded thickness endpoints gives:

| Thickness | Recalculated Rf | Published approximate Rf | Relative difference |
|---:|---:|---:|---:|
| 0.12 mm | 0.0002419605 m²·K/W | 0.000248 | −2.44% |
| 0.54 mm | 0.0011212872 m²·K/W | 0.001118 | +0.29% |

This is an approximate endpoint consistency check only. Rounded thickness, figure reading and the mapping between branch-effective thickness and first-HX Rf can explain the residual. It is not pointwise validation. The conductivity is an assumption, not measured deposit characterization.

## 3. Lineage and independence controls

- 2007 25-HX monitoring scope versus 2013 35-HX model scope remains unresolved.
- The 2011 thermal one-HX series and 2011 hydraulic seven-HX branch study have related authorship/Petrobras acknowledgements, but no exact common plant/tag/row crosswalk; do not merge.
- The 2011 three-refinery aggregate study names three anonymized plants and says FoulingTR was installed in four Brazilian refineries. It does not map those three to the 360,000-bpd thermal case. Keep separate.
- 2009/2013 network data are related by references, but row-level overlap is not established.
- The 2024 18-year/20+ unit review is programme evidence, not an additional raw dataset.

## 4. Data and modelling limitations

1. No source reviewed provides the original 455 thermal rows or raw hydraulic branch series.
2. Exact timestamps, timezone, cadence, PI tag names, native units, scale factors, quality flags and calibration history are unavailable.
3. Thermal Rf is calculated by FoulingTR using process measurements and simulation/rating tools; it is not a direct sensor channel.
4. Hydraulic deposit thickness is an effective fitted parameter based on branch-level pressure drop; it is not a measured deposit thickness per exchanger.
5. The 8.9% prediction error is source-reported and was not independently reproduced.
6. Three-refinery cost/emission values read from figures are approximate; do not treat them as exact source tables or audited financial/environmental measurements.
7. The 2013 65 cleaning actions are optimization outputs, not a historical maintenance log.
8. The 25-versus-35 exchanger scope and exact 2009/2011/2013 asset lineage remain unresolved.
9. No actual cleaning event chronology or raw refinery historian data was acquired.

## 5. Evidence ledger and validator

- source-evidence.csv: 70 source-attributed facts and repository assessments.
- validate_source_evidence.py: checks row count, unique IDs, required columns, lineage assertions and the cylindrical Rf endpoint arithmetic.
- Comprehensive report: literature/BRAZIL-PETROBRAS-COMPREHENSIVE-AUDIT-AND-CALCULATION-RECONCILIATION-2026-12-17.md.
- Calculation ledger: literature/BRAZIL-PETROBRAS-CALCULATION-RECONCILIATION-2026-12-17.csv.

Run:
~~~bash
python datasets/industrial-refinery-fouling/PETROBRAS-FOULINGTR/validate_source_evidence.py
~~~

A validator PASS confirms evidence-ledger structure and arithmetic from published rounded inputs only. It does not validate plant measurements, reproduce FoulingTR or establish predictive performance.

## 6. Acceptance

**ACCEPTED AS:** industrial FoulingTR programme evidence; a source-reported same-exchanger post-shutdown temporal case; a separate branch-level hydraulic fouling method case; three anonymized plant-level impact cases; and linked network-optimization evidence.

**NOT ACCEPTED AS:** a public raw Historian dataset, a downloadable 455-row benchmark, a pointwise hydraulic time series, independent cross-refinery validation, or a verified plant cleaning-event history.

**Raw historian:** not acquired.  
**Author/refinery clarification:** not received.  
**Independent reproduction:** not performed.  
**Redistribution rights for underlying plant data:** not established.
