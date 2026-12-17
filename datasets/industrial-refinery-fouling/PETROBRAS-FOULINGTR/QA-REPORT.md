# QA report — Petrobras FoulingTR and legacy refinery fouling evidence family

**Review date:** 2026-12-17  
**Scope:** Source-level review of 2007 monitoring-system description, 2009 refinery network case, 2011 single-exchanger time series, 2013 multi-exchanger cleaning model and 2024 FoulingTR programme keynote.

## 1. Verified industrial evidence

- 2007 publisher abstract: FoulingTR described at a 360,000 bpd Petrobras refinery with a 25-exchanger preheat train.
- 2011 proceedings: one downstream-desalter exchanger in a 200,000 bpd CDU at a 360,000 bpd refinery; five train branches.
- 2011 source-reported time series: 378 points over 604 days (April 2005–December 2006) for estimation; 77 points over 245 days (December 2008–August 2009) for prediction after another shutdown. Parameters were not refitted for the second period.
- 2011 average relative prediction error: 8.9%, compared with FoulingTR-derived Rf. This is a same-exchanger temporal prediction result, not cross-refinery validation.
- 2011 exchanger geometry: 1,520 tubes, two tube passes, 19.05 mm tube OD and 14.85 mm tube ID. Crude properties include density 819 kg/m³ and heat capacity 2,378 J/(kg·K).
- FoulingTR process inputs are flow, pressure and temperature signals from the PI System. Petrox and Xist are used in the simulation/rating chain; Rf is derived from process data and is not a direct Rf sensor channel.
- 2009 publisher record describes one real Brazilian refinery network and acknowledges Petrobras data access, but does not establish a precise asset/tag/time-series crosswalk in the accessible record.
- 2013 proceedings describe 35 exchangers (IDs 28–62), five branches, and exclusion of the post-preflash section because monitoring was not installed there. Stream data are based on Assis et al. (2012); full network/equipment data are referenced to Oliveira Filho et al. (2009).
- 2013 cleaning outputs are modelled: linear assumed fouling rates, weekly time steps, 105-week horizon and 65 scheduled cleaning actions. These are not actual maintenance records.
- 2024 proceedings describe an 18-year FoulingTR programme across more than 20 distillation units. This is programme scope, not one continuous public dataset.

## 2. Lineage and scope checks

The 2007 and 2011 sources likely describe a related FoulingTR deployment at a 360,000 bpd refinery, but exact exchanger tag mapping is not published. The 2011 series is a single-exchanger cohort, not 25 independent exchanger series.

The 2013 network model contains 35 exchangers, while the 2007 system description gives 25 monitored exchangers. The 2013 paper also excludes a section lacking monitoring. This difference is unresolved; retain the two counts as distinct source statements.

The 2009, 2011 and 2013 publications form a related Petrobras industrial research family through authorship, acknowledgements and explicit citations. Exact same-refinery, same-tag and row-level overlap is not proven for every paper. Do not count them as multiple independent refineries or merge their values.

## 3. Data and modelling limitations

1. The 2011 article reports 455 observations across two separated periods, but the original 455-row file is not publicly provided in the source reviewed.
2. Exact timestamps, timezone, sampling cadence, PI tag names, native units, scale factors, quality flags and calibration history are unavailable.
3. The 2011 Rf target is calculated by FoulingTR from process measurements and simulation/rating tools. Keep raw process tags separate from derived Rf.
4. The 8.9% prediction error is source-reported and was not independently reproduced. It is not evidence of cross-site generalization.
5. The 2013 65 cleaning actions are optimization outputs, not a historical maintenance log.
6. The 2013 linear fouling rates and clean-at-start condition are model assumptions, not measured per-exchanger histories.
7. The 25-versus-35 exchanger scope and the precise 2009/2011/2013 asset lineage remain unresolved.
8. The 2024 18-year / 20+ unit programme statement does not establish public availability of a continuous 18-year raw series.

## 4. Evidence ledger and validator

- source-evidence.csv: 52 source-attributed facts and explicit repository assessments.
- validate_source_evidence.py: checks row count, unique IDs, required columns and selected lineage/provenance assertions.
- Full audit: literature/PETROBRAS-LEGACY-FOULING-LINEAGE-AUDIT-2007-2013-2024-2026-12-17.md.

Run:
~~~bash
python datasets/industrial-refinery-fouling/PETROBRAS-FOULINGTR/validate_source_evidence.py
~~~

A validator PASS confirms evidence-ledger structure only. It does not validate the underlying plant measurements, reproduce FoulingTR, or establish model performance.

## 5. Acceptance

**ACCEPTED AS:** industrial FoulingTR programme evidence; a source-reported single-exchanger temporal case with a separated post-shutdown prediction window; and a linked network-optimization case.

**NOT ACCEPTED AS:** a public raw Historian dataset, a 455-row downloadable benchmark, an independent cross-refinery test set, or a verified plant cleaning-event history.

**Raw historian:** not acquired.  
**Author/refinery clarification:** not received.  
**Independent reproduction:** not performed.  
**Redistribution rights for underlying plant data:** not established.
