# Egyptian refinery HEN literature cases — evidence register

This folder separates published Egyptian refinery process-integration cases that must not be merged without site-level provenance.

## Case A — SOPC Suez atmospheric distillation unit (2023)

- Source: Abo-mousa et al. (2023), *Graphical analysis and revamping of crude distillation units under variable operational scenarios*, DOI: https://doi.org/10.1016/j.cscee.2023.100490
- Physical site explicitly identified: SOPC, Suez, Egypt.
- The article references supplementary Tables S1/S5 for stream temperatures, duties, flow rates and specific heat capacities, but declares the underlying data confidential. The accessible UCL repository copy reviewed in this project exposed the main PDF only.
- Eligibility: aggregate HEN/utility benchmark; not raw historian data or independently closed stream-level energy balance.
- Detailed record: datasets/SOPC-Suez-ADU-2023/README.md.

## Case B — unnamed Egyptian delayed-coker unit (2024)

- Source: Alazmi et al. (2024), *Graphical revamping of a delayed coker unit: A case study from an Egyptian refinery*, Thermal Science and Engineering Progress 55, 102913. DOI: https://doi.org/10.1016/j.tsep.2024.102913
- Published case scale: 29 exchanger units and approximately 36 process streams.
- Reported revamp scenario: 4.72 MW hot-energy savings, 4.83 MW equivalent electricity savings, 11% energy reduction and 13% CO2 reduction. These are modeled outcomes, not measured post-retrofit results.
- The accessible publisher record does not disclose the refinery name. Do not equate this site with SOPC Suez or any other Egyptian case.
- The complete stream-table transcription, units and supplementary-data availability have not yet been verified. No stream-level CSV is created in this folder until source tables are obtained and audited.
- Eligibility: high-priority steady-state HEN reconstruction candidate; not a verified historian dataset.

## Case C — unnamed Egyptian crude-distillation unit (2015)

- Source: Gadalla et al. (2015), *A rigorous simulation-based procedure for retrofitting an existing Egyptian refinery distillation unit*, Energy 83, 756–765. DOI: https://doi.org/10.1016/j.energy.2015.02.085
- Case capacity: 100,000 bbl/day Arabian-origin crude.
- Source authors report validation against actual column operating parameters, product-cut flows/specifications and HEN details, with maximum error 5%.
- Reported minimum heating requirement: 50.3 MW at deltaTmin = 24 C; one zero-column-modification optimization case reports approximately 16% energy reduction.
- No public raw historian export or complete machine-readable stream table was established in the reviewed material; refinery identity is not disclosed in the accessible records.
- Eligibility: technical prior art and possible literature-model reconstruction candidate; not raw data acquired by this project and not independent validation of this project's model.

## Case D — “Middle East Petroleum Refinery” CDU (2021)

- Source: Hussein et al. (2021), *Retrofitting design of heat exchanger networks using Aspen-HYSYS: A case study of crude oil refining process*.
- Ten-exchanger illustrative case with published aggregate utility figures.
- The source does not establish that the site is SOPC Suez. Keep as a separate unresolved lineage.

## Lineage and use rules

- Four distinct publication/case records are currently retained; shared physical-site identity is unproven.
- Published steady-state tables/targets may support literature reconstruction only to the extent that source numeric fields are actually disclosed and transcribed.
- None of these cases currently provides this project with a verified public timestamped historian export for fouling time-series training or independent field validation.
- Never fabricate missing stream rows, infer site identity from author affiliation, or report modeled savings as realized operating savings.

### Source-version note for the 2024 delayed-coker case
The 15 May 2024 SSRN preprint (26 pages) reports rounded hot-energy/electricity savings of 4.8/4.8 MW. The final October 2024 journal record reports 4.72/4.83 MW. These are two versions of one case, not separate datasets. Use the final journal values as canonical. The preprint PDF was discovered but not successfully downloaded or inspected page by page in this audit session; no additional stream values are transcribed from it.
