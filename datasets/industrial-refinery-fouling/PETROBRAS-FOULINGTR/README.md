# Petrobras FoulingTR — industrial monitoring and legacy refinery evidence family

**Status:** public-source audit extended through the 2011 hydraulic branch study and three-refinery impact study; no raw Historian export acquired; no independent cross-refinery validation.

This folder records related but non-identical Petrobras-associated industrial evidence. It is not a raw-data archive.

## Publication/evidence clusters

1. **2007 monitoring description:** FoulingTR at a 360,000 bpd refinery, described for a 25-exchanger preheat train.
2. **2011 single-exchanger thermal series:** one exchanger downstream of the desalter in a 200,000 bpd CDU at a 360,000 bpd refinery. The paper reports 378 observations over 604 days for parameter estimation and 77 observations over 245 days for post-shutdown prediction. Reported prediction error is 8.9%; no raw 455-row file is public in the source reviewed.
3. **2011 hydraulic branch case:** one Brazilian refinery branch with seven exchangers (HE-1A–HE-7A), eight pipe segments and two pressure indicators at branch extremities. Flow/branch pressure-drop plots cover February 2007–March 2008. Effective fouling thickness (0.12–0.54 mm) is model-fitted/lumped; first-HX Rf uses an assumed deposit conductivity of 0.5 W/(m K). Exact identity/row overlap with the thermal 2011 case is unproven.
4. **2011 three-refinery impact study:** three anonymized preheat trains (190,000, 105,000 and 308,000 bpd), with 2,076, 1,250 and 1,574-day horizons. Mean absorbed-energy reductions are 10.5%, 16.2% and 6.9%. No raw row counts/cadence are published; graph-derived cost/emission values are approximate.
5. **2009 real network case:** stream-split optimization on a real Brazilian refinery network; exact asset and time-series overlap with the 2011 cases remain unresolved.
6. **2013 network cleaning model:** 35 exchangers (IDs 28–62), five branches, modelled weekly cleaning schedule over 105 weeks. The paper says stream data are based on Assis et al. (2012) and full network/equipment data on Oliveira Filho et al. (2009). Its 65 cleaning actions are model outputs, not actual maintenance records.
7. **2024 programme review:** 18 years and more than 20 distillation units; this is programme-level scope, not one continuous public CSV.

## Critical data distinction

FoulingTR uses measured flow, pressure and temperature inputs from process instrumentation and combines them with process simulation/equipment rating. The 2011 thermal Rf target is determined from process data; it is not a direct Rf sensor channel. The 2011 hydraulic thickness is a fitted effective branch parameter, not per-exchanger measured deposit thickness. The three-refinery paper reports clean/dirty aggregate heat-load comparisons; graph values are approximate figure transcriptions.

Keep raw measurements, calculated clean/operating U, calculated Rf, fitted thicknesses, estimated states and model-generated cleaning schedules in separate data layers.

The 2007 source's 25-exchanger count and the 2013 source's 35-exchanger network count are both retained as published. Their exact equipment boundary is unresolved. The 2011 thermal and hydraulic studies are also kept separate until an asset/tag crosswalk is obtained.

## Files

- source-evidence.csv: 70 source-attributed facts and repository assessments.
- QA-REPORT.md: data-boundary, arithmetic and model-readiness disposition.
- validate_source_evidence.py: structural/provenance and formula-arithmetic validator.
- Full audit: literature/BRAZIL-PETROBRAS-COMPREHENSIVE-AUDIT-AND-CALCULATION-RECONCILIATION-2026-12-17.md.

Run:
~~~bash
python datasets/industrial-refinery-fouling/PETROBRAS-FOULINGTR/validate_source_evidence.py
~~~

## Acquisition route

Request separately:
- the anonymized 455-point 2011 single-exchanger thermal series and original PI tags;
- the 2007–2008 hydraulic branch export with both pressure indicators and flow tags;
- the three-refinery clean/dirty heat-load series with anonymized site crosswalk;
- 2009/2013 network stream/equipment data and clarification of the 25-versus-35 exchanger boundary.

No request is marked as sent by this repository update. No raw file, research-use permission or redistribution permission was received.
