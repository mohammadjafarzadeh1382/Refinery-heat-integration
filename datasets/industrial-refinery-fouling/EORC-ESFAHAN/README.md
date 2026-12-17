# EORC / Esfahan refinery — E155AB and preheat-train field data

## Status
This is one industrial data lineage across several papers, not three independent datasets. No original historian spreadsheet or complete time series was found as a public download.

## Source publications
1. Mozdianfard & Behranvand (2013), “A field study of fouling in CDU preheaters at Esfahan refinery.” Applied Thermal Engineering 50(1), 908–917. DOI https://doi.org/10.1016/j.applthermaleng.2012.08.025
   - Uses technical and maintenance reports, flow rates, inlet/outlet temperatures, physical properties, mechanical data and fouling-resistance trends.
   - The article itself describes limitations and scattered operating records; do not assume uniformly sampled Historian data.
2. Mozdianfard & Behranvand (2015), “Fouling at post desalter and preflash drum heat exchangers of CDU preheat train.” Applied Thermal Engineering 89, 783–794. DOI https://doi.org/10.1016/j.applthermaleng.2015.06.045
   - Describes an eight-year field investigation beginning in 2008, including two major shutdowns, visual inspection, operating data, fouling resistance and foulant chemistry.
   - Severe fouling at E155A-B; inorganic content in samples from two shutdowns.
3. Diaz-Bejarano et al. (2017), “Organic and inorganic fouling in heat exchangers – Industrial case study: Analysis of fouling state.” Applied Energy 206, 1250–1266. DOI https://doi.org/10.1016/j.apenergy.2017.10.018
   - Explicitly reports 1,256 days of operation for E155AB.
   - Uses temperature, flow, tube-side pressure-drop measurements and end-of-run deposit composition.
   - Full author manuscript: https://bura.brunel.ac.uk/bitstream/2438/18832/1/FullText.pdf
4. Diaz-Bejarano et al. (2019), “Organic and Inorganic Fouling in Heat Exchangers: Industrial Case Study Analysis of Fouling Rate.” Industrial & Engineering Chemistry Research 58, 228–246. DOI https://doi.org/10.1021/acs.iecr.8b05810
   - Reuses the E155AB/EORC data lineage to analyse apparent fouling rate and inorganic-to-organic ratio.
5. Behranvand et al. (2018), “A comprehensive investigation of refinery preheaters foulant samples originated by heavy crude oil fractions as heating fluids.” Fuel 224, 529–536. DOI https://doi.org/10.1016/j.fuel.2018.03.077
   - Open-access full text: https://bura.brunel.ac.uk/bitstream/2438/15994/3/FullText.pdf
   - Seven VGO/VB deposit samples from the same Iranian refinery lineage; samples were collected at a major shutdown after a four-year operating period.
   - Published Tables 1–3 are transcribed into the companion CSVs. These are deposit-sample/chemistry data, not a time-series Historian export.

## Dataset scope
- Refinery: Esfahan Oil Refining Company (EORC), Iran.
- Main exchanger: E155A-B, post-desalter / pre-flash drum.
- Duration: 2015 paper describes an eight-year field investigation; 2017 paper describes 1,256 days of operating data for E155AB. Keep these duration statements distinct.
- Variables reported across the lineage: flow rates, inlet/outlet temperatures, tube-side pressure drop, fouling resistance, operating/cleaning/shutdown events, and deposit composition from shutdown samples.

## Published EORC operating/deposit data now stored
- e155x-intact-tube-published-summary.csv — E155X tube geometry, four-year operating context, reported process changes and inorganic-content comparison.
- source-link-audit.md — corrects the identity of the Brunel PDF URL and documents the E155X/E155AB overlap.

## Published EORC deposit data now stored
The open-access 2018 Fuel paper provides structured data for seven foulant samples. The following tables are transcribed exactly into companion CSVs:
- eorc-foulant-sample-operating-context.csv — Table 1 sample/exchanger/fluid/tube-material/temperature context.
- eorc-foulant-solvent-fractions.csv — Table 2 maltenes/asphaltenes/insoluble fractions.
- eorc-foulant-elemental-analysis.csv — Table 3 elemental percentages and crystalline compounds.
- additional-source-leads.md — two EORC thesis leads and a complementary field-study project.

**Label inconsistency:** Table 1 calls the two VB samples VBTI-1 and VBTO-2, while Tables 2–3 call them VBTO-1 and VBTI-2. The CSVs preserve the labels as printed in each source table; do not merge until the authors confirm mapping.

## Important limitation
The 1,256 days are described as available plant data used in the analysis, but the full 1,256-row primary-measurement CSV is not publicly linked. Published graphs and model-derived deposit profiles are not raw measurements. The 2013 paper describes scattered operational and maintenance data; do not assume regular cadence. The seven 2018 foulant sample records are deposit chemistry/context, not time-series operating records.

## Acquisition
Request from Mohammad Reza Mozdianfard and Elaheh Behranvand:
- original historian export for E155A and E155B, timestamps and tag names;
- flow, inlet/outlet temperature and differential-pressure tags;
- records from both shutdowns and cleaning dates;
- maintenance reports and exchanger inspection records;
- deposit sample lab reports and SEM-EDX outputs;
- data dictionary, missing-data notes and permission for research use/redistribution.

No request has been sent by this repository update.


## Source-lineage and transcription QA update (2026-12-17)

The primary-source crosswalk was rechecked:
- The 2017 Applied Energy case and 2019 IECR fouling-rate paper concern E155AB and the same underlying four-year operating-data lineage; the 2019 paper describes the latter as a companion analysis.
- The 2019 IECR intact-tube paper concerns E155X, a separate exchanger in a parallel preheat train at the same refinery, processing the same crude feed under similar conditions. Its four-year operating period partially overlaps the E155AB record period; it is not the same exchanger.
- The 2018 Fuel paper reports seven deposit samples from the same EORC refinery context after a four-year operating period. Its sample tags are E1A–E5 and are not directly mapped to E155AB/E155X in the public paper.

### Corrections made
- In `e155x-intact-tube-published-summary.csv`, the E155X rows now cite the correct 2019 DOI `10.1021/acs.iecr.9b01202`; the two E155AB comparison rows cite the 2017 Applied Energy DOI `10.1016/j.apenergy.2017.10.018`.
- In `eorc-foulant-solvent-fractions.csv`, the five source em-dash markers for VGO asphaltenes are preserved as em dashes rather than silently converted to numeric zero. The article explains that VGO is asphaltenes-free and minor measured increases were adjusted into the insoluble fraction.
- The VB sample-label discrepancy between Table 1 (VBTI-1/VBTO-2) and Tables 2–3/figures (VBTO-1/VBTI-2) remains explicitly unresolved. No automatic cross-table relabeling was performed.

### Rights and data type
The 2018 Fuel article states CC BY-NC-ND 4.0. The structured table transcriptions are factual source extractions; do not create or redistribute altered figures or derivative visualizations without rights review. The 2019 ACS article's figures are used by permission from the 2017 article; no digitized graph values have been added.

The 1,256-day E155AB operating period is described in the 2017 paper, but the complete timestamped raw historian series is not publicly linked or stored here. The seven 2018 samples are deposit-chemistry records, not process time series.

## 2026-12-17 raw-versus-reconciled data boundary

The 2017 E155AB paper's 1,256-day period is between two major shutdowns. Its analysis set is not an untouched raw export: about 9% gross-error measurements were removed; shell-side outlet temperatures were intermittent and interpolated; shell-side inlet temperatures were reconciled using a heat balance. Preserve measured, excluded, interpolated and reconciled states separately. The paper does not publish timestamps, timezone, tag IDs, exact cadence or complete raw rows.

The reported duty and pressure-drop trends are calculated from primary measurements. Apparent deposit thickness, effective conductivity and radial composition histories are inverse/model outputs, not sensor readings. End-of-run laboratory composition remains a separate evidence layer. See `QA-REPORT.md` and `literature/EORC-TOTAL-THERMOHYDRAULIC-FOULING-AUDIT-2026-12-17.md`.
