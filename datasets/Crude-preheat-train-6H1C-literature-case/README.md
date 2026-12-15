# Crude-oil refinery preheat-train benchmark – 6 hot / 1 cold streams

## Source
Abdelbagi Osman and Mousab Salaheldeen Mirghani (2022), “Energy Savings in the Heat Exchanger Network of an Oil Refinery Pre-Heat Train Unit Using a Path’s Combination at Different HRAT Values,” *Processes*, 10(12), 2541. DOI: https://doi.org/10.3390/pr10122541.
- Article: https://www.mdpi.com/2227-9717/10/12/2541
- Published 29 November 2022; open access under CC BY 4.0.
- Figure 1 provides the stream temperatures, CP values and heat-exchanger duties. Tables 1–2 provide exchanger areas, heat-transfer coefficients and utility data.

## Case interpretation
The article explicitly describes a refinery preheat-train HEN with six hot streams and one cold crude stream, six process-process exchangers (E1–E6), one heater and five coolers. The source says this is a common preheat-train example adopted from prior literature (reference 20); it is not presented as a newly measured independent refinery dataset in the 2022 paper. Keep it as a published literature case and check overlap with its original primary source before claiming refinery independence.

## Archived data
- `processed/streams.csv`: six hot streams, one cold crude stream, directly reported CP from Figure 1, exchanger duty, cooler duty, area and h values from Figures/Tables 1–2.
- `processed/crude-feed-heating-segments.csv`: the seven consecutive cold-feed stages reconstructed from the published Figure 1 temperatures and heat loads. These are calculated endpoints, not separately published stream rows.
- `processed/utilities.csv`: existing heater/cooler duties and prices from Table 2.
- `processed/energy-targets.csv`: baseline and utility loads at different HRAT settings (to be expanded from appendices).
- `validation/energy-balance-check.csv`: checks of exchanger duties from CP×ΔT and overall crude-feed load.

## Directly reported hot-stream data
- Kerosene, 180→79.6°C, CP 59.8 kW/°C, E6 6,000 kW, C1 2,970 kW.
- LGO, 270→138.88°C, CP 114.4 kW/°C, E3 15,000 kW, C2 11,312 kW.
- HGO, 350→128.11°C, CP 33.8 kW/°C, E4 7,500 kW, C3 3,316 kW.
- ATB, 380→228.90°C, CP 145.6 kW/°C, E1 22,000 kW, C4 26,048 kW.
- Naphtha, 150→115.04°C, CP 657.8 kW/°C, E5 23,000 kW, C5 9,890 kW.
- BPA, 290→190°C, CP 384.8 kW/°C, E2 38,480 kW.

The crude feed has CP=520 kW/°C and is heated from 20°C to 390°C. The six process exchangers recover 111,980 kW, and the heater supplies 80,418 kW; the total calculated crude-feed load is 192,400 kW. The source's Figure 1 segment temperatures give a 0.001% difference from the summed reported duties, within rounding.

## Existing exchanger-area and utility data
Table 1: exchanger areas are 280, 800, 280, 1,360, 1,480 and 2,760 m² for E6, E3, E4, E1, E5 and E2 respectively. The shell-side heat-transfer coefficients range from 0.4389 to 0.5615 kW/(m²·°C); the crude tube-side coefficient is 0.343 kW/(m²·°C). Table 2 reports heater 80,418 kW and cooler duties C1–C5 totalling 53,536 kW, with utility prices as stored in `utilities.csv`.

## Limitations
The article reports temperatures and CP in Figure 1, but not a full row-wise stream table in a downloadable supplementary file. The stream and crude-segment files in this repository are transcriptions/reconstructions from the paper's figure and tables. The article itself says the case was adopted from prior literature. It must not be double-counted as a new independent refinery plant if the original source is separately included.

## Reproducibility
The article defines exchanger heat load as Q=CP×(T1−T2). This repository's validation file reports the check. Cite Osman and Mirghani (2022) and the original source paper [20] when the full bibliographic identity is established from the article's reference list.
