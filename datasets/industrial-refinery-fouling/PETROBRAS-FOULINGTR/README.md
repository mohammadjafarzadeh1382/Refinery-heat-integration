# Petrobras FoulingTR — industrial monitoring and legacy refinery evidence family

**Status:** source-level audit extended; no raw Historian export acquired; no independent cross-refinery validation.

This folder records related but non-identical Petrobras industrial evidence. It is not a raw-data archive.

## Publication/evidence clusters

1. **2007 monitoring description:** FoulingTR at a 360,000 bpd refinery, described for a 25-exchanger preheat train.
2. **2011 single-exchanger time series:** one exchanger downstream of the desalter in a 200,000 bpd CDU at a 360,000 bpd refinery. The paper reports 378 observations over 604 days for parameter estimation and 77 observations over 245 days for post-shutdown prediction. Reported prediction error is 8.9%; no raw 455-row file is public in the source reviewed.
3. **2009 real network case:** stream-split optimization on a real Brazilian refinery network; exact asset and time-series overlap with the 2011 case remain unresolved.
4. **2013 network cleaning model:** 35 exchangers (IDs 28–62), five branches, modelled weekly cleaning schedule over 105 weeks. The paper says stream data are based on Assis et al. (2012) and full network/equipment data on Oliveira Filho et al. (2009). Its 65 cleaning actions are model outputs, not actual maintenance records.
5. **2024 programme review:** 18 years and more than 20 distillation units; this is programme-level scope, not one continuous public CSV.

## Critical data distinction

FoulingTR uses measured flow, pressure and temperature inputs from process instrumentation and combines them with process simulation/equipment rating. The 2011 Rf target is determined from process data; it is not a direct Rf sensor channel. Keep raw measurements, calculated clean/operating U, calculated Rf, and model-predicted values in separate data layers.

The 2007 source's 25-exchanger count and the 2013 source's 35-exchanger network count are both retained as published. Their exact equipment boundary is unresolved.

## Files

- source-evidence.csv: 52 source-attributed facts and repository assessments.
- QA-REPORT.md: data-boundary and model-readiness disposition.
- validate_source_evidence.py: structural/provenance validator.
- Full audit: literature/PETROBRAS-LEGACY-FOULING-LINEAGE-AUDIT-2007-2013-2024-2026-12-17.md.

Run:
~~~bash
python datasets/industrial-refinery-fouling/PETROBRAS-FOULINGTR/validate_source_evidence.py
~~~

## Acquisition route

Request the anonymized 455-point 2011 single-exchanger series, raw PI flow/pressure/temperature tags, exact FoulingTR Rf derivation, exchanger ID mapping, timestamps/cadence, quality flags, calibration and maintenance events from the authors/Petrobras CENPES. Separately request the 2009/2013 network stream/equipment data and clarification of the 25-versus-35 exchanger boundary.

No request has been sent by this repository update. No raw file, research-use permission or redistribution permission was received.
