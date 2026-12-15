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
