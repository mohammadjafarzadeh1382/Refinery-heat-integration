# Dataset and source register

## A. Plant-oriented refinery / petrochemical studies

### 1. PINCHCO Case 24 – Crude Fractionation Unit
- PDF: https://www.pinchco.com/images/site/case24-benchmarksolutionsforacrudefractionationunit.pdf
- Source: Table 24.1, PDF page 1; 11 hot and 2 cold streams.
- Repository: `datasets/PINCHCO-Case-24-Crude-Fractionation/`.
- Source-reported targets: pinch at 210 °C (MCR), heating 20,375 kW, cooling 8,593.98 kW, crisscross area 12,943.94 m², total annual cost 3,285.36 k$/year.
- Status: full stream/utility table transcription and preliminary balance report stored; source PDF binary not mirrored.

### 2. PINCHCO Case 23 – Bandar Imam Aromatics Plant
- PDF: https://www.pinchco.com/images/site/case23-benchmarksolutionforthebandarimamaromaticsplant.pdf
- Source: Table 23.1, PDF page 1; 6 hot and 10 cold streams.
- Repository: `datasets/PINCHCO-Case-23-Bandar-Imam/`.
- The source presents the existing Bandar Imam plant study as a grass-roots project with simplifying assumptions; do not call it raw historian data.
- Status: full stream/utility transcription and balance report stored. C10 has an unresolved ~13.044% energy-balance discrepancy; original source value preserved. PDF binary not mirrored.

### 3. Refinery preheat-train fouling and cleaning (2020)
- Paper: Federico Lozano Santamaria and Sandro Macchietto, “Stability of Optimal Closed-Loop Cleaning Scheduling and Control with Application to Heat Exchanger Networks under Fouling,” *Processes*, 8(12), 1623 (2020). DOI: https://doi.org/10.3390/pr8121623
- Article: https://www.mdpi.com/2227-9717/8/12/1623
- Industrial case: 5 physical exchanger units represented as 9 modeled exchanger sections. Article reports daily measured flow/temperature averages over 1,240 days; the row-level series is shown graphically but not supplied as a downloadable table.
- Repository: `datasets/refinery-preheat-train-2020/`: 9 rows of exchanger geometry and fouling/cleaning parameters, plus economic/furnace parameters transcribed from Appendix A Tables A2/A3.
- License: CC BY 4.0 (per article).

### 4. Refinery CDU fouling data-driven study (2025)
- Paper: “Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting,” *Sensors*, 25(16), 4936 (2025). DOI: https://doi.org/10.3390/s25164936
- Article: https://www.mdpi.com/1424-8220/25/16/4936
- Reports 61,170 observations sampled every five minutes and six process variables. Data Availability Statement says raw data are available on request from corresponding authors.
- Repository: `datasets/refinery-fouling-2025/`: published variable summaries, crude-oil blend property summaries and exchanger geometry only. Raw series is not archived.

### 5. Swedish oil refinery – 212 thermal streams
- Paper: https://www.mdpi.com/1996-1073/13/4/958
- Reports 122 hot and 90 cold streams across refinery units; stream data were collected in 2008 with process engineers. Aggregate hot-side load 1,372 MW and cold-side load 1,226 MW.
- Status: paper-level summary only; no complete machine-readable 212-row stream table has been verified or committed.

### 6. CDU preheat-train data reconciliation
- DOI: https://doi.org/10.1016/j.applthermaleng.2018.10.081
- Status: paper identified; downloadable underlying measurement data not verified.

## B. PINCHCO literature benchmarks and transcribed tables

Central index: `datasets/PINCHCO-Benchmarks/README.md`. These CSV files are source-table transcriptions, not source binaries, and the download catalogue does not assign a blanket open-data license. Keep source attribution and check reuse terms.

| Source case | Data / stream count | Source URL |
|---|---:|---|
| Case 6 – MAGNETS User Manual | 6 streams (5 hot, 1 cold) | https://pinchco.com/images/site/case6-s-examplemagnetsusermanual.pdf |
| Case 7 – Ciric and Floudas, modified by Bochenek | 6 streams (3 hot, 3 cold) | https://pinchco.com/images/site/case7-examplefromciricetal-2015_09_24.pdf |
| Case 8 – Shenoy (3 variants of 2H/2C) | 4 distinct streams | https://pinchco.com/images/site/case8-examplefromshenoymodifiedbyfrausto-hernandez_v2.pdf |
| Case 9 – Castillo threshold problem | 11 streams (6 hot, 5 cold) | https://pinchco.com/images/site/case9-examplefromcastillo-2014_09_18.pdf |
| Case 10 – Wu–Xiao | 20 streams (10 hot, 10 cold) | https://pinchco.com/images/site/case10-examplefromwuxiaoetal-2014_09_21.pdf |
| Case 13 – Ahmad mid-size | 5 streams (3 hot, 2 cold) | https://pinchco.com/images/site/case13-examplefromahmadzamorarevfonioserna&al-2015_06_06.pdf |
| Case 14 – multiple utilities (Shenoy) | 3 process streams (2 hot, 1 cold) + 3 hot utilities + 1 cold utility | https://pinchco.com/images/site/case14-examplemultipleutilities-2015_11_23.pdf |
| Case 15 – 9SP aromatics revisited | 9 process streams (4 hot, 5 cold) | https://pinchco.com/images/site/case15-improvedtick-offprocedure(9sp-aromaticsplantrevisited)v2.pdf |
| Case 16 – Björk & Pettersson revisited | 15 streams (8 hot, 7 cold) | https://pinchco.com/images/site/case16-theimportanceofdrivingforcesinheatexhangernetworkdesign.pdf |
| Case 17 – 10SP1 | 10 streams (5 hot, 5 cold) | https://www.pinchco.com/images/site/case17-newbenchmarkforthe10sp1case2015_06_12.pdf |
| Case 18 – Ahmad 10-stream | 10 streams (6 hot, 4 cold) | https://www.pinchco.com/images/site/case18-the10streamsliteraturecaseofahmad(1985)-2015_09_13.pdf |
| Case 19 – Ahmad small | 5 streams (3 hot, 2 cold) | https://www.pinchco.com/images/site/case19-examplefromahmad&al-smalll-2015_06_08.pdf |
| Case 20 – Problem 1 | 6 streams (3 hot, 3 cold) | https://www.pinchco.com/images/site/case20-synthesisofheatexchangernetworks-acomparisonofmethods-2016_09_23_v3.pdf |
| Case 20 – Problem 3 | 10 streams (7 hot, 3 cold) | same Case 20 PDF |
| Case 21 – Shenoy | 4 streams (2 hot, 2 cold) | https://www.pinchco.com/images/site/case21-smartoptimisationprocedures2019_01_25.pdf |
| Case 22 – Example 1 (Gundersen–Grossmann) | 6 streams (3 hot, 3 cold) | https://pinchco.com/images/site/case22-pinchanalysiswithcrisscrossoptimisation-2019_05_21.pdf |
| Case 22 – Example 2 (Colberg–Morari) | 7 streams (3 hot, 4 cold) | same Case 22 PDF |
| Case 25 – Faria | 9 streams (4 hot, 5 cold) | https://www.pinchco.com/images/site/case25-theimportanceoftargetinginheatexchangernetworksynthesis-examplefromfaria-bagajewicz-v2.pdf |
| Case 26 – Example 1 | 7 streams (3 hot, 4 cold) | https://www.pinchco.com/images/site/case26-thepowerofcrisscrossoptimisationpriortodesignforheatexchangernetworksynthesis.pdf |
| Case 26 – Example 2 | 20 streams (13 hot, 7 cold) | same Case 26 PDF |

- The 20 additional PINCHCO case folders contain 173 process-stream rows (95 hot, 78 cold) before deduplicating related variants. Cases 23 and 24 in their separate folders add 29 more source-case rows.
- Case 8 and Case 21 use the same underlying 2H/2C process-stream temperatures and duties, with different utility/economic and optimization settings; they are not independent stream systems.
- Case 13 mid-size and Case 19 small share the same five-stream structure, with roughly tenfold difference in heat duties; treat them as scale variants, not independent processes.
- Case 15 revisits the 9SP aromatics benchmark; Case 16 revisits Björk–Pettersson; both are established literature tests, not additional industrial refineries.
- Case 16 revisits Björk and Pettersson; it overlaps a literature case in OpenHENS.
- Case 27 repeats the Case 14 multiple-utility case and is not separately counted.
- Case 15 heat-unit header appears inconsistent with table magnitudes and mCp; CSV records magnitudes as kW based on dimensional consistency and the unit issue is flagged.
- Case 25 utility-cost values are highly unusual and source says origin is unknown.
- Case 26 Example 1 includes isothermal condensing/evaporating streams, so mCp is not available in the ordinary sensible-heat sense.

## B.1 Additional PINCHCO industrial application notes

### Case 11 – Carpet manufacturing retrofit
- Source: https://pinchco.com/images/site/case%2011-industrialcase-retrofitcarpetmanufacturingplant.pdf
- Industrial retrofit of a carpet dyeing/coating plant; approximately 2,500 h/year utilization. The report says crisscross analysis identified a design recovering 80% of maximum potential with a limited number of economic measures.
- Repository: `datasets/industrial-case-studies/PINCHCO-Case-11-Carpet-Retrofit/`.
- No complete machine-readable stream table or numerical duty dataset is published in the short case note.

### Case 12 – Distillation, CHP and heat pumps
- Source: https://pinchco.com/images/site/case12-chp-heatpumps-distillationsequencing-2012_06_20.pdf
- Industrial distillation example with 21 t/h base steam consumption; reported alternatives include about 1 t/h savings from feed preheating, 11 t/h steam plus 350 kW power with vapor recompression, and 7 t/h steam after a new distillation sequence.
- Repository: `datasets/industrial-case-studies/PINCHCO-Case-12-Distillation-CHP-HeatPumps/`.
- No complete machine-readable hot/cold stream table is provided; this is a process-integration case note.

## C. Algorithmic HEN benchmarks

### 1. OpenHENS
- Repository: https://github.com/waikato-ahuora-smart-energy-systems/OpenHENS
- Paper: Hall, K.K.; Nemet, A.; Kravanja, Z.; Walmsley, T.G. (2026), “OpenHENS: An open-source tool for heat exchanger network synthesis,” *Computers & Chemical Engineering*, 205, 109429. DOI: https://doi.org/10.1016/j.compchemeng.2025.109429
- Archived: 18 CSV cases, one XLSX practice workbook, manifest and upstream MIT license in `datasets/OpenHENS-benchmarks/`.
- Parsed count: 213 process-stream records (123 hot, 90 cold). Some examples are dairy/food and spray-drying, not refinery cases. Overlaps with existing literature benchmarks are possible.

### 2. Minimum number of matches / utility-cost benchmark suite
- Repository: https://github.com/cog-imperial/min_matches_heuristics
- Paper: Letsios, D.; Kouyialis, G.; Misener, R. (2018), “Heuristics with Performance Guarantees for the Minimum Number of Matches Problem in Heat Recovery Network Design,” *Computers & Chemical Engineering*, 113, 57–85. DOI: https://doi.org/10.1016/j.compchemeng.2018.03.002
- Archived in `datasets/min-matches-benchmarks/`: 51 minimum-utility-cost `.dat` cases, 54 derived minimum-number-of-matches instances and 18 GAMS source files.
- The Furman–Sahinidis instances are manually digitized from literature; Grossmann-random instances are generated using fixed seeds. Derived MNM files are not new independent stream datasets.
- Upstream README, Apache 2.0 license and Furman–Sahinidis reference mapping are preserved.

## D. Sector-level heat and energy datasets

### 1. EU28 Industrial Process and Waste Heat (Mendeley Data, 2020)
- Authors: Andrew Marina, Simon Spoelstra, Herbert Zondag, Anton Wemmers.
- DOI: https://doi.org/10.17632/gyxjmvzbx8.1
- Dataset: https://data.mendeley.com/datasets/gyxjmvzbx8/1
- CC BY 4.0; file: `Dataset_Industrial_Process_and_Waste_Heat.xlsx` (81.4 kB).
- Scope: paper, chemical, refinery and food sector process/waste heat up to 200°C. Refinery/chemical heat data focus on distillation-column reboilers and condensers, not full hot/cold process stream lists.
- Archive: aggregate sector totals from the public file preview only. Binary XLSX not yet committed.

### 2. IndustryHeat-EU (Zenodo, 2026)
- Authors: Vladimir Gjorgievski, Snezana Cundeva, Natasa Markovska, Neven Duić.
- DOI: https://doi.org/10.5281/zenodo.22728673
- Record: https://zenodo.org/records/22728673
- CC BY 4.0; listed file: `industry_heat_eu_v1.2.0.zip` (79.5 kB).
- Covers EU27/member-state final and useful energy demand by industrial subsector and temperature band; based on JRC-IDEES 2023.
- Archive: metadata only; ZIP binary not yet committed. It is macro-sector data, not refinery HEN stream data.

## E. Acquisition / validation rules
- A public paper or landing page is not the same as a downloaded raw file.
- Keep raw source files separate from normalized/processed versions.
- Preserve missing values as blank; do not infer missing utility duties, mCp or historian records.
- Run sensible-heat balance checks only where applicable; treat latent-heat and phase-change streams separately.
- Separate measured plant data, published transcriptions, derived benchmark cases and synthetic scenarios in all analysis and papers.
