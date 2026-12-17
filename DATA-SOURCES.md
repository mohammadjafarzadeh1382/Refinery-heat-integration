# Data-source register

Updated 15 December 2026. All reported/derived distinctions are retained in each dataset's README.

## 1. Direct refinery and petrochemical case data

### PINCHCO Case 23 – Bandar Imam aromatics plant
- Source PDF: https://www.pinchco.com/images/site/case23-benchmarksolutionforthebandarimamaromaticsplant.pdf
- 6 hot and 10 cold streams. The study describes the plant case as a simplified grass-roots study.
- Repository: `datasets/PINCHCO-Case-23-Bandar-Imam/`.
- C10 has an unresolved ~13.044% sensible-heat balance discrepancy; do not treat it as validated.

### PINCHCO Case 24 – Crude fractionation
- Source: Declercq / PINCHCO, *Benchmark solutions for a crude fractionation unit*, 21-page PDF: https://www.pinchco.com/images/site/case24-benchmarksolutionsforacrudefractionationunit.pdf
- Repository: `datasets/PINCHCO-Case-24-Crude-Fractionation/`.
- Extraction covers Table 24.1 (13 process streams, 2 utilities), Tables 24.2–24.4 and Figure 24.5; reduced-grid bands and source-result records are separate CSVs.
- QA: maximum stream-duty residual 0.05 kW; aggregate process/utility balance −0.02 kW; Table 24.2 utility/area/TAC checks reproduce within printed rounding; CI 50046880287 SUCCESS.
- This is a steady-state HEN benchmark, not raw refinery Historian/fouling data. Full independent network synthesis remains open (P7-02). Source PDF is linked, not mirrored; reuse rights for its numerical transcription require verification.

### Zawia refinery – catalytic naphtha reforming (2026)
- Eltnay et al. (2026), “Heat Exchanger Network Retrofit for Energy Savings in a Catalytic Reforming Naphtha Unit at Zawia Oil Refinery Using Pinch Technology,” *Journal of Technology Research*, 4, 24–33. DOI: https://doi.org/10.26629/jtr.2026.03.
- PDF: https://jtr.cit.edu.ly/ojs/index.php/jtr/en/article/download/74/130
- Repository: `datasets/Zawia-refinery-2026/`.
- 3 hot + 4 cold streams, CP values reported; balances agree with Q≈CP·ΔT within 0.00753%. CC BY-NC 4.0.

### Kuwait refinery CDU crude-oil preheat train (2021)
- Alhajri et al. (2021), “Retrofit of heat exchanger networks by graphical Pinch Analysis – A case study of a crude oil refinery in Kuwait,” *Case Studies in Thermal Engineering*, 26, 101030. DOI: https://doi.org/10.1016/j.csite.2021.101030.
- Article: https://www.sciencedirect.com/science/article/pii/S2214157X21004439
- Repository: `datasets/Kuwait-refinery-CDU-preheat-train-2021/`.
- 8 hot streams, serial crude-feed heating intervals and 19 exchanger records. The crude stream CPs are derived from source enthalpy/temperature values. CC BY 4.0.

### Canadian FCC refinery unit (2012)
- Natural Resources Canada, CanmetENERGY, *Energy Recovery at a Fluid Catalytic Cracking (FCC) Unit* (2012).
- Official PDF: https://publications.gc.ca/collections/collection_2013/rncan-nrcan/M154-60-2-2012-eng.pdf
- Repository: `datasets/Canadian-FCC-refinery-2012/`.
- Published simplified engineering case based on an existing 35,000 BPD FCC unit; refinery/operator is not identified. Source review covers Tables 1-5 and operating/economic inputs. Repository holds 15 Table 1 equipment rows, five Table 2 utility segments, four Table 3 DeltaTmin classes, Table 4 targets, 15 Table 5 cross-pinch rows and three retrofit outcomes. Utility aggregation and cross-pinch row sums are independently recalculated; label/rounding discrepancies remain visible. E1A/E1B mixing correction is preserved. No raw Historian, row-level measurement lineage, mCp, flow, Cp, U, area, fouling or cleaning series are published. Suitable for industrial FCC case-study and cross-pinch comparison, not full independent Pinch reconstruction or raw-time-series validation. Crown copyright applies; no CC BY/OGL is claimed. Restructured CSV reuse/adaptation rights are not assumed cleared; see the dataset rights review and request 11 (DRAFT / NOT SENT).

### Azzawiya Oil Refining Company CDU — exergy-based rematching (2026)
- Mahadzir, S. and Maghtuf, M.A.A. (2026), “Exergy-Based Rematching of a Crude Preheat-Train Heat Exchanger Network: An Industrial Refinery Case Study,” *Platform: A Journal of Engineering*, 10(2), Article 2, pp.12–21. DOI: https://doi.org/10.61762/pajevol10iss2art002.
- Publisher: https://journal.utp.edu.my/paje/vol10/iss2/2/; searchable full-text: https://www.academia.edu/172255751/EXERGY_BASED_REMATCHING_OF_A_CRUDE_PREHEAT_TRAIN_HEAT_EXCHANGER_NETWORK_AN_INDUSTRIAL_REFINERY_CASE_STUDY.
- Repository: `datasets/Azzawiya-refinery-CDU-exergy-2026/`.
- ARC CDU, Libya; approx. 312,500 kg/h mixed crude; base crude 15→223°C through six matches; source-reported base HEN recovery 44.823 MW.
- Per-match Q is recalculated from reported crude CP and intervals; hot-side CP is derived from Q/hot temperature drop. Independent constant-mCp exergy recalculation is in validation files. E-2 retains 0.001697 MW residual vs Table 4.
- Table 5 has an internal component-sum mismatch in Base (+0.026 MW) and S1 (+0.033 MW); S2 sums exactly. Published values are preserved.
- PAJE policy identifies CC BY 4.0; retain attribution. Raw Historian and fouling histories are not published in the repository.
- Related-source warning: possible broader-site overlap with `datasets/Zawiya-refinery-CDU-2022-Rahouma/` is unconfirmed at asset/unit level; do not merge or count as independently verified refinery sites without crosswalk. `datasets/Zawia-refinery-2026/` is a catalytic reforming unit and remains separate.

### Canadian FCC and Kuwait CDU are separate industrial sources; the Azzawiya 2026 CDU and Zawia catalytic reformer are also separate units/plants.



### Saudi Aramco / Luberef Yanbu VDU B-1001 (2022)
- Farooq and Almutairi (2022), Part 1, “Low-cost retrofits to improve efficiency at Aramco refinery,” OGJ, 3 January 2022: https://www.ogj.com/refining-processing/article/14223162/low-cost-retrofits-to-improve-efficiency-at-aramco-refinery
- Part 2, “Pinch analysis spots design retrofits to support Aramco unit upgrades,” OGJ, 7 February 2022: https://www.ogj.com/refining-processing/article/14233848/pinch-analysis-spots-design-retrofits-to-support-aramco-unit-upgrades
- Repository: `datasets/Aramco-Yanbu-VDU-B1001-2022/`.
- Part 1 supplies unit context and narrative exchanger-side temperatures; Part 2 supplies aggregate targets, retrofit estimates and embeds Table 1 hot/cold stream data as an image. The accessible image rendition was not reliably legible; the full Table 1 and raw historian series are not archived.
- The current package contains 23 aggregate metrics, 6 unit-context records and 43 narrative temperature observations. It is not a row-level Pinch/HEN benchmark. A data-access request draft exists at `requests/08_ARAMCO_YANBU_B1001_STREAM_DATA_REQUEST.md`; not sent.

### Preem Lysekil – whole-refinery stream inventory (2013 report)
- Andersson, E.; Franck, P.-Å.; Åsblad, A.; Berntsson, T. (2013), *Pinch analysis at Preem LYR*, Chalmers University of Technology / CIT Industriell Energi.
- Public report: https://publications.lib.chalmers.se/records/fulltext/193621/193621.pdf
- Repository: `datasets/Preem-LYR-2013/`.
- The report states that streams were extracted for all PFD-identified streams across all refinery units, using PFDs, process-computer screen captures, historical data and process-engineer input. Each unit had a separate worksheet and each stream had an individual calculation area. The underlying workbook, “Pinch Analysis at LYR-Data”, is administered by CIT and is not published with the report. Some values were estimated and their uncertainty is documented in the report. A request draft is in `requests/01_PREEM_LYR_STREAM_DATA_REQUEST.md`.

### Swedish refinery – site-wide energy targeting (2020)
- Svensson et al. (2020), “Studying the Role of System Aggregation in Energy Targeting: A Case Study of a Swedish Oil Refinery,” *Energies*, 13(4), 958. DOI: https://doi.org/10.3390/en13040958.
- Article: https://www.mdpi.com/1996-1073/13/4/958
- Repository: `datasets/Swedish-refinery-2020/`.
- Real refinery, 16 units/7 areas; paper reports 122 hot and 90 cold streams. Site totals and Table 1 target scenarios are archived. Complete 212-row stream data are not supplied as a machine-readable file in the accessible article.

### Classic six-hot/one-cold refinery preheat train
- Osman and Mirghani (2022), *Processes*, 10(12), 2541. DOI: https://doi.org/10.3390/pr10122541.
- Article: https://www.mdpi.com/2227-9717/10/12/2541
- Repository: `datasets/Crude-preheat-train-6H1C-literature-case/`.
- Six hot and one cold stream with CP, exchanger duties/areas and utility data; 11 utility paths, five combinations, and 80+80 HRAT appendix rows transcribed. Article reuses the case previously studied by Ibrahim (2013) and cites Panjeshahi and Tahouni (2008) as source [20]; 2008 flows/properties crosswalk to the reported 2022 CP values. This is a literature-reused regression case, not an independent new refinery or raw Historian. CI run 49879451515 SUCCESS; source discrepancies and BPA h mismatch are retained. See SOURCE-REVIEW.md and QA-REPORT.md.

## 2. Fouling and exchanger-performance sources

### Industrial refinery preheat train (2020)
- Lozano Santamaria and Macchietto (2020), *Processes*, 8(12), 1623. DOI: https://doi.org/10.3390/pr8121623.
- Article: https://www.mdpi.com/2227-9717/8/12/1623
- Repository: `datasets/refinery-preheat-train-2020/`.
- Nine modelled exchanger sections, geometry, deposition/removal kinetics, cleaning duration/costs and economic values. Article reports 1,240 daily measurements but not a row-level downloadable time series.

### Dynamic refinery preheat-train model under fouling (2022)
- Lozano-Santamaria, F. and Macchietto, S. (2022), “Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling,” *Heat Transfer Engineering*, 43(15–16), 1349–1364. DOI: https://doi.org/10.1080/01457632.2021.1963537.
- Publisher page: https://www.tandfonline.com/doi/full/10.1080/01457632.2021.1963537
- Repository folder: `datasets/refinery-preheat-train-dynamic-model-2022/`.
- Publisher provides original CSV downloads for Table 3 (exchanger/fouling/cleaning) and Table 4 (stream specifications/properties). They were not adapted/copied because the article has CC BY-NC-ND 4.0; download and preserve the original publisher files unmodified. The 1,240-day row-level measurement series is not publicly downloadable. This appears to be the same nine-section hot-end refinery network described in the 2020 paper in this repository; do not double-count as a second industrial dataset.

### CDU fouling data-driven study (2025)
- “Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting,” *Sensors*, 25(16), 4936 (2025). DOI: https://doi.org/10.3390/s25164936.
- Article: https://www.mdpi.com/1424-8220/25/16/4936
- Repository: `datasets/refinery-fouling-2025/`.
- Reports 61,170 observations at five-minute intervals across six variables; raw data available on request only. Summary statistics and exchanger geometry transcribed.

### EPA 2011 Petroleum Refinery Information Collection Request (ICR) — public non-CBI archive
- Official EPA page: https://www.epa.gov/stationary-sources-air-pollution/comprehensive-data-collected-petroleum-refining-sector
- Repository: `datasets/EPA-2011-Refinery-ICR/`.
- 15 original binaries are archived and manifest-verified: one Component 1 non-CBI ACCDB, three Component 2 ZIPs and eleven docket PDFs (0074, 0076, 0078–0086). The three ZIPs contain 248 file members / 695.9 MB uncompressed; member CRC, safe paths and SHA-256 checks pass.
- Component 1 schema: 209 tables / 1,010 fields (read-only metadata only; no row values exported). Component 2 all-pollutants ACCDB: one table / 350,743 rows / 66 fields / 13 indexes, schema-only; it includes emissions, facility/process/release-point and stack-source descriptors, not HEN stream records. No actual records were exported.
- Component 3 contains selected PDF-derived non-CBI transcriptions (nine facility-average examples and three aggregate tables); the companion workbook remains unmirrored. Component 4 memo PDFs are archived; companion summary spreadsheets are not. Facility submissions 0064–0069 require per-item public/non-CBI screening before any addition; CBI data are not included.
- Use for public facility/unit/emissions context and selected feed chemistry only. It is not a complete hot/cold stream table, exchanger-level HEN dataset or raw refinery Historian. See the dataset README and QA-REPORT.md.

## 3. Oil-field treatment/stabilization and other industrial process cases (not refinery HEN datasets)

### Oil treatment and stabilization unit retrofit (2026)
- Kaldybayeva et al. (2026), “Energy-Efficient Retrofit of Heat Exchange Networks for Oil Treatment and Stabilization Units at Oil Fields,” *Energies*, 19(3), 685. DOI: https://doi.org/10.3390/en19030685.
- Article: https://www.mdpi.com/1996-1073/19/3/685
- Paper reports a 4 Mt/y oil preparation and stabilization unit, not a petroleum refinery. The publisher's indexed article text exposes Table 1 (six streams), Table 2 (seven exchangers/utilities), Table 3 (five evolved-network entries) and Table 4 (energy comparison); these published values are transcribed in streams/ and processed/. Supporting source data remain available from the corresponding author upon request; Table 5 is image-only in the accessible HTML and is not transcribed.
- Independent QA recalculates CP from mass flow/Cp and exchanger areas from Q/(LMTD×K×0.9). Table 2/3 areas reproduce within 2%. Stream 4 source duty “15.373” is interpreted as 15,373 kW based on CP×ΔT but kept flagged for confirmation. Table 4 has a suspected ×10 utility-capacity scale issue and a USD 60 arithmetic discrepancy. See processed/QA-REPORT.md, AUTOMATED-QA.md and computed-audit.json. Do not present these published transcriptions as raw historian measurements.

### Saudi Aramco / Luberef Yanbu VDU B-1001 (2022)
- Farooq and Almutairi (2022), “Pinch analysis spots design retrofits to support Aramco unit upgrades,” *Oil & Gas Journal*, 7 February 2022.
- Article: https://www.ogj.com/refining-processing/article/14233848/pinch-analysis-spots-design-retrofits-to-support-aramco-unit-upgrades
- The authors say the primary model used VDU historian data and Table 1 contains selected hot/cold stream data. The Table 1 image could not be reliably transcribed from the accessible page. Reported aggregate targets: at existing ΔTmin 34°C, hot and cold utilities 21.53 and 17.13 Gcal/h; at retrofit ΔTmin22°C, targets 19.5 and 15.1 Gcal/h. Potential heater reduction around2.0 Gcal/h and recovery/steam potential are reported. Do not claim stream-row CSVs are archived.

### XpertSystems OIL-019 synthetic refinery sample (2026)
- Source: https://huggingface.co/datasets/xpertsystems/oil019-sample, pinned revision a57667616d96ded1ea754097b08ae5c0871013b8. License: CC-BY-NC-4.0.
- Repository: datasets/synthetic-refinery-data/OIL-019-XpertSystems/.
- Eight CSVs, 210,820 rows, 30 refinery IDs and 360 process units. CI verifies file hashes, schemas, row counts, foreign keys, control/HX record counts and timestamp parsing.
- The sample is synthetic and predominantly marginal Gaussian/uniform. Its labels are independently sampled; fouling is not runtime-conditioned; distillation temperature is not tray-conditioned; blending is not refinery-linked. QA identified one physically impossible FCC conversion value (102.17%). Use only as a software/pipeline test fixture; exclude from measured refinery evidence, supervised plant learning claims and industrial validation. License prohibits commercial use.

### IndustryHeat-EU v1.2.0 (industrial energy statistics; not HEN stream data)
- Repository: datasets/IndustryHeat-EU-2026/.
- Archive inventory: 56 CSV tables, 28 geographic regions and 313 process-to-energy-group mappings. Integrity and archive checks passed. DOI/version metadata mismatch in the archive is documented.
- Useful for macro industrial energy-context analysis only; it is not refinery-specific, does not contain exchanger-level streams, and must not enter the measured HEN stream benchmark.

### Carpet manufacturing retrofit (PINCHCO Case 11)
- Industrial retrofit case note; only qualitative process/temperature diagrams, no complete machine-readable stream table.
- Repository: `datasets/industrial-case-studies/PINCHCO-Case-11-Carpet-Retrofit/`.

### Distillation, CHP and heat pumps (PINCHCO Case 12)
- Industrial distillation case note; reports steam demand and integration/heat-pump options, but no complete numeric stream table.
- Repository: `datasets/industrial-case-studies/PINCHCO-Case-12-Distillation-CHP-HeatPumps/`.

### Oil-field treatment and stabilization unit retrofit (2026) – not a refinery case
- Kaldybayeva et al. (2026), “Energy-Efficient Retrofit of Heat Exchange Networks for Oil Treatment and Stabilization Units at Oil Fields,” *Energies*, 19(3), 685. DOI: https://doi.org/10.3390/en19030685.
- Article: https://www.mdpi.com/1996-1073/19/3/685
- Repository: \`datasets/Oilfield-treatment-stabilization-2026/\`.
- Abstract-level outcomes archived; stream table is image-only and the supporting data are available from the corresponding author on request. Keep separate from refinery evidence.

### Public laboratory process time series – continuous distillation mini-plant (2025 Zenodo; 2026 paper)
- Muraleedharan, A. et al. (2026), “Time series data with and without anomalies from a continuous distillation plant,” *Scientific Data*, 13, 1369. DOI: https://doi.org/10.1038/s41597-026-08308-7.
- Dataset: https://zenodo.org/records/17628963; DOI: https://doi.org/10.5281/zenodo.17628963.
- Repository: `datasets/continuous-distillation-miniplant-2025/`.
- The original Zenodo ZIP is committed once under `datasets/raw-public-binaries/Ancillary-lab-data/TUM-continuous-distillation-2025/`; size 3,563,071 bytes, MD5 verified, SHA-256 `8076e5cec0c1137ab0902c305a2603a4c4ec672308db563ff9749a9b9a7a34ec`, ZIP CRC passed. The archive has 98 members, 45 CSVs and 28 YAMLs; all YAMLs parse. The 28 time-series CSVs contain 69,528 records / 579.4 hours at 30 seconds per row; first-to-last timestamps sum to 579.156 hours. This is consistent with the final 2026 paper's “around 580 h”, while the Zenodo description and 2025 preprint table say 630 h; retain the discrepancy. Timestamp QA: 38,434 precise intervals are exactly 30 s, 15 near 30 s, 3 longer non-nominal intervals, 1 exact second-precision repeated timestamp and 31,047 minute-precision ambiguous intervals. Six exact rows and one invalid advanced label (0.5) remain preserved and flagged. 37 YAML anomaly events have candidate clock-window matches; 5 are calendar-day ambiguous, one has no calendar-day candidate and only 3 provide a complete perturbation start/end window for a candidate 1→2→3 phase check. This is measured laboratory mini-plant data only, not refinery/HEN/fouling evidence. Zenodo licence CC BY 4.0; MIT applies only to related code repositories. See its QA report and SOURCE-VERSION-AND-DISCREPANCY-LOG.md.

## 4. Academic benchmark archives

### PINCHCO Cases 6–10 and 13–26
- Central index: `datasets/PINCHCO-Benchmarks/README.md`.
- 20 additional case folders and 173 process-stream rows before deduplication, plus original Cases 23/24 in separate folders.
- Source table PDFs are linked, not mirrored. Verify original primary studies and reuse terms.

### PINCHCO small HEN benchmarks (2018 compilation)
- Daniel Declercq, *Benchmark Examples for Small Heat Exchanger Networks* (2018), PDF: https://pinchco.com/images/site/benchmark_examples_for_small_heat_exchanger_networks_2018_09_14.pdf
- Ten 2H/2C cases / 40 streams archived with CI audit [49952195503](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49952195503). All 40 mCp cells are blank in the source; no independent mCp balance check is claimed. Temperature normalization, utility profile, SHA-256 inventory and cross-archive lineage checks are committed. Example 03 matches the OpenHENS Yee–Grossmann 4-stream fingerprint despite an Adjiman attribution in this compilation; Example 09 overlaps a thermodynamic subset of PINCHCO Case 20. Example 08 base/crisscross utility variants are kept separate over one process stream set. Academic data, not refinery historian records.
- These are secondary-source academic benchmarks; some share ancestry or duplicate other sources.

### PINCHCO literature problems (2018 compilation)
- *Benchmark Solutions for Literature Problems*, PDF: https://pinchco.com/images/site/benchmarksolutionsforliteratureproblems.pdf
- Repository: `datasets/PINCHCO-literature-problems-2018/`.
- Seven academic cases / 46 streams with stream, utility, design-result and heat-pump records. CI [49951522314](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49951522314) validates source direction, directly reported mCp balances, Case 4 MJ/h-to-kW conversions, and near-isothermal exclusions. Five direct mCp checks pass; two stored derived mCp values in Case 2 are flagged (H2 +0.1851%, C2 −0.5518%) and kept separate from recalculated Q/|ΔT| values. Case 2’s 376°C hot utility remains unusual/unexplained; Cases 5.2/5.3 include near-isothermal latent services; Case 7 is 4H3C and distinct from the separate 3H3C Case 7 in PINCHCO-Benchmarks. Outputs are under `datasets/PINCHCO-literature-problems-2018/validation/`. The source PDF is linked, not mirrored; this is a secondary academic compilation, not refinery historian data.

### OpenHENS
- Repository: https://github.com/waikato-ahuora-smart-energy-systems/OpenHENS
- Paper: Hall et al. (2026), *Computers & Chemical Engineering*, 205, 109429. DOI: https://doi.org/10.1016/j.compchemeng.2025.109429.
- Repository: `datasets/OpenHENS-benchmarks/`.
- Upstream revision 5081babe (2026-07-07) verified as current HEAD during this review. Eighteen CSV files (213 process streams: 123 hot/90 cold) plus one XLSX practice workbook are archived; mixed delimiters are validated and a canonical derived stream view, case profiles, file SHA-256 manifest and QA flags are committed. The Walmsley milk-evaporator case repeats the Number field, so composite stream identity includes designation/subsystem/description. MIT software licence does not automatically relicense third-party benchmark data; see dataset QA report.

### Minimum utility cost and minimum matches benchmarks
- Repository: https://github.com/cog-imperial/min_matches_heuristics
- Paper: Letsios, Kouyialis and Misener (2018), *Computers & Chemical Engineering*, 113, 57–85. DOI: https://doi.org/10.1016/j.compchemeng.2018.03.002.
- Repository: `datasets/min-matches-benchmarks/`.
- 51 MUC input `.dat` files (1,537 parsed records), 54 derived MNM instances and 18 GAMS source files. Independent CI [49953005759](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49953005759) checked structure and 1,750 interval residual recurrences with zero failures. All 51 same-name MUC/MNM pairs are dimension-compatible when unused utilities are allowed to be omitted (6 cases). Three large-scale MNM outputs (4–6) are explicitly generated by the upstream 80H/80C random generator, but their generated MUC snapshots are not archived. Two source anomalies remain under review (Furman–Sahinidis 6sp1 HU1 direction and extra numeric columns in 7sp4); four Grossmann-random GAMS files use wall-clock seeds. See `datasets/min-matches-benchmarks/README.md` and `UPSTREAM-LARGE-SCALE-GENERATOR-PROVENANCE.md`. This is algorithmic benchmark data, not refinery historian evidence.

## 5. Sector-level / synthetic datasets

### EU28 Industrial Process and Waste Heat (2020)
- Mendeley Data, DOI: https://doi.org/10.17632/gyxjmvzbx8.1.
- Repository: `datasets/EU28-industrial-waste-heat-2020/`.
- Only aggregate preview values archived; original 81.4 kB XLSX not downloaded. CC BY4.0.

### IndustryHeat-EU v1.2.0 (2026)
- Zenodo DOI: https://doi.org/10.5281/zenodo.22728673.
- Repository: `datasets/IndustryHeat-EU-2026/`.
- Metadata only; original 79.5 kB ZIP not downloaded. CC BY4.0. Sector-level energy temperature bands, not plant-level HEN streams.

### OIL-019 Synthetic Refinery Process Dataset
- Publisher: https://huggingface.co/datasets/xpertsystems/oil019-sample
- Repository: `datasets/synthetic-refinery-data/OIL-019-XpertSystems/`.
- Publisher says 210,820 rows including 43,200 exchanger rows, explicitly synthetic, CC BY-NC4.0. Files not transferred; major generator/label limitations documented.

## 6. Source-use caution
A paper, abstract, data-availability statement or image preview is not equivalent to a downloaded raw dataset. The repository records when source data are unavailable and does not invent missing rows. For each research claim, cite the source paper and state whether its data are measured, transcribed, derived, modelled or synthetic.


## Additional Preem HCU source (2015)

- Cristina Murcia Mayo (2015), *Process Stream Data Analysis: Data Reconciliation and Gross Error Detection for Process Integration Studies*, Master's thesis, Chalmers University of Technology. Public source: https://upcommons.upc.edu/server/api/core/bitstreams/836b6916-707b-453f-8fed-86b033e67bb4/content.
- The abstract and Appendix 9.1 describe Preem Lysekil Hydrocracker Unit data supplied by Preem. Table 9.1 contains 19 stream records; Table 9.2 contains 32 temperature measurements with lower/upper bounds.
- Repository transcription: `datasets/Preem-LYR-HCU-2015-transcription/`. This is a limited HCU subset, not the full refinery inventory. The source contains an FCP unit-label inconsistency and some highlighted estimated measurements; the transcription preserves source literals and does not infer unavailable highlight flags.
- © Cristina Murcia Mayo 2015; the repository links to the thesis rather than mirroring the PDF.

## Dataset acquisition tracker
See [DATA-ACQUISITION-TRACKER.md](DATA-ACQUISITION-TRACKER.md) for a current source-by-source status, and [literature/PRIMARY-SOURCE-BINARY-REGISTER.md](literature/PRIMARY-SOURCE-BINARY-REGISTER.md) for original PDF/Excel binary status and reuse constraints.


## 3. Additional industrial Historian and process time-series sources (17 December 2026)

Seven source dossiers are maintained under `datasets/open-industrial-historian/`. Motor Oil Greece: 2022 refinery DCS compressor series, 25 sensors and approximately 35,036 readings per sensor, Zenodo [10.5281/zenodo.14866092](https://doi.org/10.5281/zenodo.14866092). Arab Potash: ABB 800xA centrifuge Historian export, 525,600 one-minute rows, Zenodo [10.5281/zenodo.17885723](https://doi.org/10.5281/zenodo.17885723). Aker BP Valhall: live compressor time series, maintenance and P&IDs via [Cognite Hub](https://hub.cognite.com/). Petrobras 3W v2: official Parquet well dataset with real and simulated/drawn instances; only real instances qualify as measured data; upstream [Petrobras/3W](https://github.com/petrobras/3W), CC BY 4.0, ~1.74 GB not mirrored. Equinor Volve: official ~40,000-file production/subsurface archive, [source](https://www.equinor.com/energy/volve-data-sharing), not mirrored. Zhejiang chemical-plant boiler: DCS archive, 86,400 five-second samples, 30 variables, separate raw/incomplete and imputed variants, [Figshare](https://springernature.figshare.com/articles/dataset/A_long-tailed_distribution_time-series_dataset_in_boiler_equipment/28868849), article DOI [10.1038/s41597-025-05096-4](https://doi.org/10.1038/s41597-025-05096-4). Gelfilter: chemical-plant differential-pressure run-to-failure ZIP/CSV, [source](https://wouterd.win.tue.nl/gelfilter.html); Historian origin and redistribution licence are not confirmed.

No new raw binaries are claimed as acquired in this update. Source-level access, licence and local archive status are distinguished in each dossier. The TUM continuous-distillation ZIP is already stored once under `datasets/raw-public-binaries/Ancillary-lab-data/TUM-continuous-distillation-2025/` and was not downloaded again.
