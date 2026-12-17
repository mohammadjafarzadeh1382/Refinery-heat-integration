# REF-X / Imperial hot-end refinery preheat train

## Status
No original 1,240-day or 1,174-day time-series file was located for public download in this audit.

## Sources
1. Lozano-Santamaria & Macchietto, “Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling,” Heat Transfer Engineering 43 (2022), DOI https://doi.org/10.1080/01457632.2021.1963537
   - Five-exchanger hot-end network, four double-shell exchangers.
   - Plant flow and stream temperatures as daily averages over 1,240 days.
   - Table 3 exchanger/fouling/cleaning parameters; Table 4 stream inlet conditions.
2. Diaz-Bejarano, Coletti & Macchietto, “Modeling and Prediction of Shell-Side Fouling in Shell-and-Tube Heat Exchangers,” Heat Transfer Engineering 40 (2019), DOI https://doi.org/10.1080/01457632.2018.1446814
   - E04 at the hot end; E02AB and E05AB also identified in the same network.
   - Measured inlet/outlet temperatures and both-side flow rates.
   - 445-day estimation period plus 729-day prediction period (1,174 days total) in the published analysis.
   - Open full text: https://bura.brunel.ac.uk/bitstream/2438/15884/1/FullText.pdf
   - BURA record: https://bura.brunel.ac.uk/handle/2438/15884
3. Lozano-Santamaria PhD thesis, Imperial College London (2020), DOI https://doi.org/10.25560/96766
   - Official record: https://spiral.imperial.ac.uk/entities/publication/e2d38b5f-6e52-4843-a9ac-bca50ef99244
   - PDF endpoint: https://files.core.ac.uk/download/511316852.pdf

## De-duplication warning
The 1,240-day network case and 1,174-day E04 case share the same hot-end refinery-network context and E04/E02AB/E05AB equipment identifiers. They may be different data windows or versions of the same plant history. Do not count as independent refinery datasets until authors confirm lineage and overlap.

## Contact route
- Federico Lozano-Santamaria: f.lozano-santamaria16@imperial.ac.uk
- Sandro Macchietto: s.macchietto@imperial.ac.uk
- Francesco Coletti: f.coletti@hexxcell.com

Request original daily records, channel tags, units, timestamps, raw and cleaned versions, event logs, cleaning history and permission conditions. Do not digitize plots and call the results raw Historian data.


## Source re-check and temporal-validation classification (2026-12-17)

The 2019 E04 article confirms 1,174 daily-average operating days, with 445 days for parameter estimation and the next 729 days for forward prediction. It reports gross-error filtering and remaining heat-balance residuals within ±10%; the duty used for fouling analysis is the average of tube-side and shell-side calculations. This is a valuable same-site temporal prediction test, not independent validation on another refinery.

The 2022 five-exchanger network reports daily-average plant flow and stream temperatures over 1,240 days. Its 37-exchanger / eight-network model comparison is not 37 separate raw plant datasets. The five-exchanger industrial schedule optimization compares Model B with Model A under the same simulated decisions; the reported 1.4% cost difference is model-to-model, not measured plant outcome validation.

The two papers share hot-end network context and identifiers E04/E02AB/E05AB, but exact row/timestamp overlap between the 1,240-day and 1,174-day histories is not established. Do not concatenate the windows.

The 2022 article is CC BY-NC-ND 4.0. Preserve attribution; no altered figures or derived graph datasets are added. See QA-REPORT.md for the full source audit and open acquisition actions.


### Additional same-network publication (2020)

Lozano Santamaria & Macchietto (2020), *Processes* 8(12), 1623, DOI 10.3390/pr8121623, describes the same hot-end refinery preheat-train case: five physical exchangers represented by nine model sections and daily-average plant flow/temperature measurements over 1,240 days. Its Table A2/A3 geometry, fouling, cleaning and economic parameters are transcribed in `datasets/refinery-preheat-train-2020/` under CC BY 4.0. The 2022 dynamic-model paper is a related publication, not an independent plant dataset. The 2019 E04 1,174-day paper shares the hot-end E04/E02AB/E05AB context; exact row overlap remains unverified.
