# Dynamic refinery preheat-train model under fouling (2022)

## Primary source
Federico Lozano-Santamaria and Sandro Macchietto, “Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling,” *Heat Transfer Engineering*, 43(15–16), 1349–1364 (2022). DOI: https://doi.org/10.1080/01457632.2021.1963537.
- Full-text article: https://www.tandfonline.com/doi/full/10.1080/01457632.2021.1963537
- Publisher PDF: https://www.tandfonline.com/doi/pdf/10.1080/01457632.2021.1963537?needAccess=true
- Accepted author version posted online: 9 August 2021; published online: 27 August 2021.
- Contact author listed by the paper: Federico Lozano-Santamaria.

## What the paper provides
1. A network optimization case corresponding to the hot end of a real refinery preheat train. It contains five heat exchangers, four of which are double-shell units, represented by nine exchanger sections.
2. **Table 3** – exchanger configuration/geometry, fouling model and cleaning parameters. The publisher page shows a “Download CSV” control for this table.
3. **Table 4** – stream inlet conditions and physical property parameters. The publisher page shows a “Display Table” control; a separate CSV download was not verified.
4. Daily-average plant measurements of flow rates and stream temperatures over 1,240 days are described as available to the authors. The paper does not provide a public row-level CSV link for the complete 1,240-day measurement series.
5. The article also evaluates a simpler dynamic model against a high-fidelity model for 37 exchangers across eight networks. These are model-comparison cases, not 37 additional measured refinery exchangers.

## Reported modelling result
The article uses the simpler dynamic model to optimize cleaning schedules and crude-flow distribution over a one-year horizon. The resulting operation is then simulated with the high-fidelity model. Predicted operating cost differs by 1.4% over the year. This is model validation, not a 1.4% measurement error against a fully published historian data file.

## Relationship to the earlier 2020 dataset in this repository
The equipment IDs and shell diameters in the 2022 article match the nine exchanger sections already documented in `datasets/refinery-preheat-train-2020/`. The two articles appear to describe the same hot-end refinery preheat-train case from complementary modelling perspectives. Do **not** count them as two independent refinery datasets. The 2020 article provides additional geometry/fouling/cleaning information; the 2022 article provides the dynamic model comparison, stream-property table and operational optimization discussion.

## Why Tables 3 and 4 are not copied into this repository
The article is open access under the **Creative Commons Attribution–NonCommercial–NoDerivatives 4.0** licence (CC BY-NC-ND 4.0). The licence permits non-commercial redistribution of the unaltered work with attribution, but does not permit modified, transformed or adapted versions. To avoid violating the NoDerivatives condition, the source tables have not been transcribed into new CSVs or edited for this public repository.

The publisher page shows a “Download CSV” control for Table 3. Table 4 is displayed as an HTML table in the retrieved page; a separate CSV download for Table 4 was not verified. Do not treat either table as a substitute for the 1,240-day historian series:
https://www.tandfonline.com/doi/full/10.1080/01457632.2021.1963537

## Data availability and limitations
- The original Table 3 CSV is linked through the publisher page. Table 4 is displayed as an HTML table; a separate CSV export was not verified. Preserve any obtained source files unchanged under the CC BY-NC-ND 4.0 licence.
- The 1,240-day row-level measurement time series is not publicly provided as a downloadable file in the article. Request it from the authors and clarify reuse permission before adding it.
- Do not reconstruct the time series from figures, means or summary statistics.
- The model-generated operation data used for the 37-exchanger model comparison are synthetic/model outputs and must not be described as plant measurements.
- The industrial case is based on the hot end of a real refinery preheat train; it is not a full refinery-wide stream dataset.

## Citation and licence
Cite Lozano-Santamaria and Macchietto (2022), DOI 10.1080/01457632.2021.1963537. Licence: CC BY-NC-ND 4.0. Preserve author attribution and the unmodified source. No modified table transcription is redistributed in this folder.

## Additional primary-source measurement documentation
The repository also archives `1240-DAY-PRIMARY-SOURCE-EVIDENCE.md`, based on Lozano-Santamaria's 2020 Imperial College PhD thesis and the 2022 journal article. It records the source-reported 1,240 daily averages, five flow indicators, seventeen temperature indicators, preprocessing/QC approach, and the limitation that the row-level historian panel is not publicly provided as a download. The thesis PDF is being acquired unchanged under its CC BY-NC-ND 4.0 licence.
