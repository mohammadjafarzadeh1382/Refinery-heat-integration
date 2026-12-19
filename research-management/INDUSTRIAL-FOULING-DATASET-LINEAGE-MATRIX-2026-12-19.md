# Industrial fouling dataset lineage and usability matrix — 2026-12-19

**Repository:** `mohammadjafarzadeh1382/Refinery-heat-integration`  
**Branch:** `feature/pta-engine-v0.1`  
**Purpose:** distinguish publications, underlying data lineages, exchanger cases, and independently evidenced refinery sites.  
**Evidence rule:** a paper count is never treated as a dataset count or independent-site count. Unknown identity or overlap remains explicitly unresolved.

## 1. Executive conclusion

The reviewed literature establishes several real industrial refinery case lineages, but it does **not** support a single precise count of independent crude-oil refinery historian datasets. Multiple publications reuse or likely reuse cases; several papers disclose no plant identity or row-level provenance; and some report derived fouling indicators rather than independent fouling-resistance measurements.

The strongest directly documented site-level groupings are:

1. **Tehran refinery:** Bayat et al. (2012) and the Tehran case reused by Fukumoto et al. (2025) are one lineage.
2. **Japanese refinery HEN:** Kansha et al. (2022) explicitly cover four refinery sites belonging to Cosmo Oil, ENEOS, Idemitsu Kosan and Taiyo Oil. Mei et al. (2023) is a probable shared research/data lineage, not a confirmed fifth site. Fukumoto et al. (2025) adds one anonymous Japanese committee-member refinery with two exchangers; whether it is one of the four Kansha sites is unknown.
3. **Rijeka refinery:** the 2022, 2024-online/2025-issue and 2025 Sensors publications form one site/author lineage. Exact exchanger and time-series overlap is not established for every publication.
4. **Apio Brazilian CDU:** the 2020 dissertation and 2023 article are treated as one probable case lineage; detailed 255-day/10-minute information is directly associated with the dissertation, not automatically attributed to every detail of the 2023 article.
5. **Lozano Santamaria–Macchietto industrial PHT:** the 2020 and 2022 papers use matching exchanger identifiers and a 1,240-day horizon; strong evidence of one shared industrial case lineage.
6. **Dologlu et al. (2023):** one anonymous real-refinery PHT case with eight parallel exchangers; its identity cannot currently be matched to another lineage.
7. **Ren et al. (2025/2026):** industrial datasets are reported, but plant/exchanger identities and raw-data provenance remain unresolved. Do not count the 2026 case as independent from the 2025 cases without case-level matching.

Accordingly, the reviewed sources establish **five distinct case groupings**: Tehran, the Japanese four-site group, Rijeka, Apio and Lozano. The Japanese grouping alone contains four named-provider refinery sites. This is a count of documented case groupings and site records, not a global count of unique independent sites: anonymized cases may overlap with these groups, and the identities of Dologlu and Ren cases remain unresolved. Additional anonymous cases (Fukumoto Japan, Dologlu, Ren) are candidates, not a defensible increment to the independent-site total. This document deliberately avoids collapsing a multi-site publication into one physical site or inflating anonymous cases into confirmed new sites.

## 2. Lineage matrix

| Lineage / publication group | Site evidence | Exchanger / case count | Time span and cadence | Target and derivation | Raw-data access | Independence assessment |
|---|---|---:|---|---|---|---|
| Tehran — Bayat 2012; Fukumoto 2025 Section 3.2 | Tehran Oil Refinery explicitly identified | One industrial shell-and-tube CDU pre-heater; 618 tubes, one shell pass, 24 baffles. CFD domain reduced to one 0.5 m × 25 mm tube | First three months after overhaul; exact dates, historian row count and cadence undisclosed | Fouling-resistance curve derived from shell- and tube-side heat-transfer effects; not a direct independent Rf sensor series | No public row-level historian export or numeric Rf table located; plotted curve only | **Confirmed shared lineage.** Fukumoto explicitly cites Bayat as source of Tehran case. Count once |
| Japan — Kansha 2022; Mei 2023 | Kansha names Cosmo Oil, ENEOS, Idemitsu Kosan and Taiyo Oil; four anonymized refinery plants A–D | 31 exchanger/data cases distributed 14/12/3/2 across four refinery sites; not 31 sites | Historical online plant data; exact common date span, timestamp rows and cadence not published in accessible paper | Overall U calculated from duty/area/LMTD; Rf conventionally 1/U−1/U0, then approximated as 1/U because clean U0/induction period uncertain; processed crude volume used | No public row-level raw historian file identified | **Four confirmed sites.** Mei shares four core authors and is probable same research/data-source lineage; exact row/exchanger reuse unverified. Do not count Mei as new site |
| Anonymous Japan — Fukumoto 2025 | One unnamed refinery supplied by a member of the Society of Chemical Engineers, Japan Fouling Prevention Committee | Two exchangers A/B | Operating conditions based on one year; exact dates, sample count and cadence undisclosed | Measured fouling resistance used for trial-and-error fitting of reaction kinetics; asphaltene/salt fractions were not measured and were assumed from Tehran case | Only a small subset shown in Fig. 14; no public row-level export identified | **Unresolved candidate.** May be one of Kansha's four sites; identity not disclosed. Do not count as a confirmed fifth Japanese site |
| Rijeka — Ujević Andrijić et al. 2022; Rimac & Ujević Andrijić 2024-online/2025 issue; Ujević Andrijić & Rimac 2025 | INA/MOL Rijeka explicitly acknowledged in the 2025 study; same author/site lineage in related publications | 2025 Sensors paper: one AES shell-and-tube exchanger, 207 m². Other publications' exact exchanger overlap is unverified | 2025 series: 61,170 five-minute observations over slightly more than seven months, selected clean-to-shutdown cycle; earlier papers' exact spans/cadence not disclosed in accessible records | 2025 Rf derived from actual versus clean-baseline U; six process channels and crude-lab properties | Data available on request from corresponding authors, not a public direct download | **One refinery/site lineage.** Exact equipment and row overlap across all papers unverified; never count the three publications as three independent sites |
| Apio — 2020 dissertation; Apio et al. 2023 | Actual Brazilian crude-oil CDU/PHT case; plant identity not established in reviewed material | Five-exchanger preheat train | Dissertation chapter: 255 days, PI ProcessBook, 10-minute samples. Do not transfer every dissertation detail to 2023 article without direct full-text confirmation | Constrained EKF plus backward smoothing; estimated temperatures and fouling resistance | No public raw historian export identified | **One probable case lineage**, not two publications/two sites. 2023 article itself remains abstract-reviewed in the register |
| Lozano Santamaria & Macchietto 2020 and 2022 | Industrial refinery preheat-train case; refinery identity not stated here | 2020 case: nine shell-side exchanger units E01A/B through E05A/B; 2022 describes five units including four double-shell exchangers | 1,240-day horizon in both; raw row cadence not established as a public downloadable series | Dynamic Ebert–Panchal fouling model; 2020 closed-loop cleaning-schedule stability; 2022 dynamic-model fidelity and cleaning/flow-split optimization | No public row-level historian export located in reviewed material | **Strong shared-case lineage** based on matching equipment identifiers and horizon; not two independent refinery datasets |
| Dologlu et al. 2023 | Real refinery PHT; site name not disclosed in accessible chapter record | Eight identical parallel multi-pass shell-and-tube exchangers | Row count, dates and cadence undisclosed | Daily prediction up to 15 days of overall heat-transfer rate; target is not established as directly measured Rf | No public raw data identified | **One anonymous industrial case.** Cannot currently match or separate it from other anonymous lineages |
| Ren et al. 2025 | Three real-world fouling datasets reported: two crude-oil, one crystalline; refinery identities unresolved | Two crude-oil datasets; exchanger counts not established from accessible preview | Sample counts, spans and cadence unresolved | Hybrid deposition/removal + TCN-BiGRU; cleaning-triggered online adaptation | Full-text dataset references [39]/[40] not resolved; public raw data not verified | **Unresolved two-dataset claim.** Do not attribute to Tehran/Japan/Rijeka/Apio/Dologlu without identifying refs [39]/[40] |
| Ren et al. 2026 | One industrial exchanger dataset reported; plant identity unresolved | One exchanger | Span, sample count and cadence undisclosed | Multi-period ConvBiLSTM with cleaning-triggered adaptation | Public raw data not verified | **Possible overlap with Ren 2025** due shared lead authors; case-level match absent. Do not count as a new independent site |
| Patil et al. 2022/2023 | HEN-2 benchmark derived from Smaïli et al. (2002), not a newly acquired refinery historian case | Ten-exchanger benchmark network | Simulated scenarios; 5% measurement noise in 2023 extension | Excess thermal and hydraulic load monitoring | Published benchmark/simulation information, not refinery raw historian | **Exclude from industrial-site count.** One methodological benchmark lineage |

## 3. Data usability matrix for this project

Legend: **Yes** = directly supported by the reviewed source; **Limited** = only partial published values/plots or model-derived indicators; **No** = not supported by accessible source material; **Unverified** = source detail not established.

| Lineage | Reproduce selected heat/energy calculations | Rebuild temporal fouling series | Independent temporal validation | Independent refinery replication |
|---|---|---|---|---|
| Tehran / Bayat–Fukumoto | Limited — geometry and selected average operating conditions | Limited — plotted derived curve only; digitization would be approximate | No | No; one case lineage |
| Japan / Kansha–Mei | Limited — selected plant data and U/Rf methodology, no raw row-level stream tables | No — timestamps/rows unavailable | No | Limited — four sites documented in source, but raw independent series unavailable |
| Anonymous Japan / Fukumoto | Limited — selected average operating values for A/B | Limited — only small plotted subset | No | Unverified — possible overlap with Kansha sites |
| Rijeka | Limited — detailed exchanger and selected operating/lab information | No from public direct download; request-based data access reported | No until data acquired and independently audited | No additional site from the related publications |
| Apio | Limited — five-exchanger case and dissertation-level operating description | No raw historian export | No | No additional site from 2023 publication |
| Lozano 2020/2022 | Limited — detailed model/case parameters and published outputs | No public row-level series located | No | No additional site between the two papers |
| Dologlu | Limited — eight-exchanger topology and model inputs described at high level | No | No | Unverified anonymous site |
| Ren 2025/2026 | No for auditable independent reconstruction from accessible preview alone | No | No | Unverified |
| Patil benchmark | Yes for reproducing the published benchmark scenarios if exact benchmark inputs are recovered | Not applicable — synthetic/benchmark monitoring, not refinery historian | No industrial validation | No |

## 4. Rules for data classification in the repository

Use these labels consistently:

- `raw_historian`: original timestamped plant export with provenance and permission.
- `published_tabular`: numerical tables printed in a publication; not automatically raw historian data.
- `figure_digitized_estimate`: values extracted from a plotted figure; retain pixel/calibration uncertainty and never relabel as raw data.
- `derived_published_indicator`: published Rf, U, duty or other indicator computed by the authors from underlying measurements.
- `synthetic_benchmark`: generated or benchmark scenarios, including injected measurement noise.
- `metadata_only`: article describes a dataset but does not expose a usable numerical series.

A derived Rf curve is not an independent sensor channel. A published average operating point is not a time series. A paper's data-availability statement is not proof that the project has obtained the data.

## 5. Implications for manuscript claims

Permitted:
- The manuscript audits published refinery heat-integration and fouling case evidence.
- Several publications share underlying refinery/site lineages; publication counts overstate independent replications.
- The project reconstructs only those numerical calculations for which published stream/property data are sufficiently specified.
- Industrial temporal validation remains a future requirement pending acquisition of permissioned raw historian data.

Not permitted without new evidence:
- A precise global count of independent refinery fouling datasets.
- Claiming Bayat 2012 and Fukumoto Tehran as separate industrial cases.
- Claiming Kansha 2022, Mei 2023 and anonymous Fukumoto Japan are three independent Japanese sources.
- Claiming the Rijeka publications are three independent refinery validations.
- Claiming Apio dissertation and 2023 paper are separate sites.
- Claiming Lozano 2020 and 2022 are separate industrial cases.
- Calling digitized plots raw historian data or independent validation.
- Claiming any source has been acquired by the project merely because it is described as available on request.

## 6. Highest-priority unresolved evidence tasks

1. Obtain the complete Ren et al. (2025) reference list and identify references [39] and [40]; then match each source to plant, exchanger, date span, sampling interval and raw-data statement.
2. Seek case-level provenance for Fukumoto's anonymous Japanese supplier without guessing which Kansha company it is.
3. Compare exact exchanger identifiers, data windows and variable definitions across the three Rijeka publications.
4. Compare the Apio dissertation and 2023 article directly before upgrading the article-level data details.
5. Identify whether the Dologlu anonymous refinery case appears in any other paper by matching equipment count, input variables, time span and target definition.
6. For every candidate raw-data request, record permission, requester, date, response and received file checksum before classifying it as acquired.

## 7. Primary references and source records

- Bayat et al. (2012), DOI: https://doi.org/10.1016/j.enconman.2012.05.003
- Kansha et al. (2022), DOI: https://doi.org/10.3303/CET2294156
- Mei et al. (2023), DOI: https://doi.org/10.1109/JSEN.2023.3317936
- Fukumoto et al. (2025), DOI: https://doi.org/10.1016/j.applthermaleng.2024.124614
- Ujević Andrijić & Rimac (2025), DOI: https://doi.org/10.3390/s25164936
- Rimac & Ujević Andrijić (2024 online / 2025 issue), DOI: https://doi.org/10.1080/10916466.2024.2399738
- Apio et al. (2023), DOI: https://doi.org/10.1080/00986445.2023.2202316
- Lozano Santamaria & Macchietto (2020), DOI: https://doi.org/10.3390/pr8121623
- Lozano-Santamaria & Macchietto (2022), DOI: https://doi.org/10.1080/01457632.2021.1963537
- Dologlu et al. (2023), DOI: https://doi.org/10.1016/B978-0-443-15274-0.50109-8
- Ren et al. (2025), DOI: https://doi.org/10.1016/j.energy.2025.138367
- Ren et al. (2026), DOI: https://doi.org/10.1016/j.jtice.2025.106481
- Patil et al. (2023), DOI: https://doi.org/10.1016/j.cherd.2023.10.031

**Review limitation:** This is a lineage and accessibility audit of the sources already represented in the repository and prior source review. It is not proof that no additional refinery datasets exist. Unresolved identities remain unresolved until primary-source evidence is obtained.
