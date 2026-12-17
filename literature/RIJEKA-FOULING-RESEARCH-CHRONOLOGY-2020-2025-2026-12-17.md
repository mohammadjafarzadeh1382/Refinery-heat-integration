# Rijeka / CDU preheat-train fouling research chronology (2020–2025)

**Prepared:** 2026-12-17  
**Purpose:** Track the evolution of the University of Zagreb research group's work on refinery fouling monitoring, while distinguishing method development, conference abstracts, a thesis, journal papers and potentially different asset scopes.

## 1. Chronology of located records

| Year | Record | Technical contribution | Asset/data scope | Evidence strength |
|---|---|---|---|---|
| 2020 | Rimac & Ujević Andrijić, conference abstract: “A Review of Methods and Model Development in Python for Fouling Detection and Prediction in Industrial Heat Exchangers” | Early review and Python model-development direction for industrial fouling monitoring. | Broad industrial heat exchanger context; no specific historian dataset established in the abstract. | Conference abstract; background only. |
| 2022 | Rimac & Ujević Andrijić, conference abstract: “Fouling Deposition Monitoring Using Neural Network Models with Estimated Unmeasured Process Variables in Crude Oil Pre-Heat Heat Exchangers” | Neural networks used to estimate unmeasured hot-stream inlet temperatures from surrounding known variables, exchanger design equations and crude-oil physicochemical properties; then infer fouling factor/trend. | Diagram identifies two series exchangers E005A and E005B. Graph spans approximately 0–60,000 minutes. The abstract does not establish exact refinery, historian row count or sampling cadence. | Conference abstract with schematic and trend plots; not a raw dataset release. |
| 2022 | Ujević Andrijić, Bolf, Rimac & Brzović, *Heat Transfer Engineering* 43(21), 1852–1866. DOI 10.1080/01457632.2021.2016149 | Semi-empirical NTU, neural networks and dynamic NFIR compared for fouling detection; residual monitoring. | Continuous temperature and flow measurements from a refinery historian; acknowledgement identifies INA/MOL Rijeka. Exact tag/cycle details unavailable in accessible publisher abstract. | Peer-reviewed journal paper; publisher full text inaccessible in this review. |
| 2023 | Ujević Andrijić & Rimac, conference abstract: “Comparison of NTU and Neural Network Models for Fouling Monitoring of Heat Exchangers in the Preheat Train Section of a CDU” | Direct comparison of NTU and NN. Abstract says NTU is less accurate but shows gradual fouling-factor increase from overhaul to process stop. | CDU preheat train; likely related to the 2022 journal work because the abstract cites that paper. Exact exchanger and row-level identity not stated. | Conference abstract; supplementary method evidence. |
| 2024 | Vretenar, *Prediction of Fouling Formation in an Industrial Heat Exchanger Using Machine Learning Methods* (master's thesis, University of Zagreb, 69 pages; defended 2024-11-29). | Thesis title/keywords identify neural networks and Extreme Gradient Boosting. Supervisor: Željka Ujević Andrijić; immediate supervisor: Nikola Rimac. | Industrial heat exchanger; accessible repository record does not expose thesis body or dataset metadata. | Thesis metadata/abstract only; full text not yet acquired. |
| 2024 online / 2025 issue | Rimac & Ujević Andrijić, *Petroleum Science and Technology* 43(19), 2609–2627. DOI 10.1080/10916466.2024.2399738 | Neural-network outlet-temperature prediction, shell-and-tube models and moving-window NN; derived fouling resistance/effectiveness decline. Abstract reports ~97% correlation and MSE ~0.002 / 0.003. | CDU preheat train; continuous process and crude laboratory data; acknowledges INA/MOL Rijeka. Exact exchanger count/tags, row count and time period not established from abstract. | Peer-reviewed journal abstract; publisher full text not accessible here. |
| 2025 | Ujević Andrijić & Rimac, *Sensors* 25(16), 4936. DOI 10.3390/s25164936 | LSTM and XGBoost clean-state virtual sensing compared with ε-NTU; fouling inferred from divergence between predicted clean and measured outlet temperatures. | One TEMA AES exchanger; 61,170 rows at 5-minute cadence; slightly over seven months; six process channels; four crude categories and six lab properties. | Full text reviewed; detailed asset and data profile available. |

## 2. Important distinction: multi-exchanger work versus the 2025 single-exchanger case

The 2022 conference abstract explicitly depicts two exchangers in series, E005A and E005B, and describes neural-network estimation of unmeasured process temperatures. The 2023 conference abstract discusses a CDU preheat-train comparison of NTU and NN and describes a trend from overhaul to process stop.

The 2025 Sensors paper, in contrast, provides a detailed profile for one TEMA AES exchanger and a 61,170-row, 5-minute historian series. It is not safe to silently equate the E005A/E005B conference case with the specific 2025 exchanger. They may be related plant studies, but exact tag mapping and overlap have not been verified.

## 3. What the timeline suggests technically

1. **Soft sensing of unavailable temperatures:** The 2022 conference abstract uses neighboring process variables, design equations and crude properties to estimate missing/unmeasured inlet temperatures. This is a separate problem from detecting fouling using only measured outlet-temperature prediction residuals.
2. **Physics/data-driven comparison:** The 2022 journal paper and 2023 conference abstract place NTU alongside neural networks, with NFIR as a dynamic model in the journal paper.
3. **Adaptation to changing process dynamics:** The Petroleum Science and Technology abstract adds moving-window neural networks.
4. **Modern model comparison:** The 2024 thesis metadata and 2025 Sensors paper show a later NN/XGBoost/LSTM development direction. The thesis should be obtained before claiming it is the direct source of the 2025 paper.
5. **Evidence independence:** Multiple papers and abstracts from the same group do not equal multiple independent industrial datasets. Asset identity, historian tags, date ranges and cleaning events must be compared before counting independent cases.

## 4. Implications for the independent refinery-fouling project

Keep separate model tasks:
- **Soft sensor:** estimate unavailable or failed process measurements, with uncertainty and physical consistency checks.
- **Clean-state virtual sensor:** estimate what outlet temperatures should be under clean operation.
- **Fouling inference:** calculate residual-based alarms and derived thermal resistance, preserving that Rf is not an independent measured label.
- **Adaptive monitoring:** use controlled moving-window or online adaptation with a frozen reference model and rollback.
- **Train-level monitoring:** aggregate exchanger indicators across a preheat train only after tag mapping, flow topology and process boundaries are known.

Do not combine all these tasks into one target or one training dataset. Use separate validation criteria for measurement estimation, clean-state temperature prediction, fouling detection and cleaning decisions.

## 5. Outstanding source acquisition

- Obtain the full text of the 2022 Heat Transfer Engineering paper.
- Obtain the full text of the Petroleum Science and Technology paper.
- Obtain the 69-page 2024 master's thesis from the University of Zagreb repository.
- Extract the full 2022 and 2023 conference abstracts' references and verify the identity of E005A/E005B.
- Request the authors' asset/tag crosswalk, operating-cycle dates and statement on reuse of historian records across publications.
- Until then, preserve a conservative overlap classification and do not fabricate raw historian data.

## 6. Sources

- 2020 conference abstract: https://www.fkit.unizg.hr/images/50012885/KNJIGA_SAZETAKA_XIII_SMLKI_2020.pdf
- 2022 conference abstract: https://www.fkit.unizg.hr/images/50011342/KNJIGA_SAZETAKA_XIV_SMLKI_2022.pdf
- 2022 journal paper: https://doi.org/10.1080/01457632.2021.2016149
- 2023 conference abstract: https://projects.pmfst.unist.hr/qacbioact/wp-content/uploads/sites/8/2024/02/28hskiki_book_of_abstracts.pdf
- 2024 thesis repository record: https://www.croris.hr/crosbi/publikacija/ocjenski-rad/864676
- 2024-online/2025-issue paper: https://doi.org/10.1080/10916466.2024.2399738
- 2025 full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC12390047/


## 7. Additional full-abstract extraction: 2022 E005A/E005B poster

The complete abstract and graphical summary are available in the official 2022 conference Book of Abstracts (printed page 43; PDF text lines 1953–2009). This enables a more specific extraction than the initial metadata-only entry:

- Title: “Fouling Deposition Monitoring Using Neural Network Models with Estimated Unmeasured Process Variables in Crude Oil Pre-Heat Heat Exchangers”.
- Authors: Nikola Rimac and Željka Ujević Andrijić, University of Zagreb, Faculty of Chemical Engineering and Technology.
- The abstract describes an exchanger set in the crude-oil preheat section. The process schematic explicitly labels two serial exchangers E005A and E005B.
- The measured variables include hot-stream inlet temperatures; the authors state these were estimated from known surrounding variables, exchanger design equations and crude-oil physicochemical properties.
- The neural-network procedure estimates the fouling factor and provides information about fouling rate/trend for cleaning planning.
- The plotted timeline spans approximately 0–60,000 minutes (about 41.7 days). This is only the graph's displayed time axis; it is **not** a confirmed raw row count, sampling interval or exact data-period length.
- The abstract does not name the refinery, provide an asset tag crosswalk beyond E005A/E005B, identify exact predictor variables, report dataset row count or describe train/test validation. It cites Kashani et al. (2012) and Jafari Nasr & Majidi Givi (2006).

**Important boundary:** This is a multi-exchanger soft-sensor/fouling-monitoring poster. It cannot yet be identified with the single exchanger / 61,170-row Sensors 2025 case. It may represent a separate asset configuration or an earlier/related analysis; tag and historian lineage remain unverified.

Official source: https://www.fkit.unizg.hr/images/50011342/KNJIGA_SAZETAKA_XIV_SMLKI_2022.pdf (printed page 43).
