# Industrial refinery preheat-train fouling case (2020)

## Source
Federico Lozano Santamaria and Sandro Macchietto (2020), “Stability of Optimal Closed-Loop Cleaning Scheduling and Control with Application to Heat Exchanger Networks under Fouling,” *Processes*, 8(12), 1623. DOI: https://doi.org/10.3390/pr8121623. Article: https://www.mdpi.com/2227-9717/8/12/1623

## Industrial data documented
The article's second case study concerns the hot end of a real refinery preheat train. It represents five physical heat exchangers, four with double shells, as nine modeled exchanger sections. It reports plant measurements of inlet stream flow rates and temperatures as daily averages over 1240 days. Figure 15 plots these operating measurements, but the article text does not offer a row-level CSV time series for download.

## Archived data
- `processed/heat-exchanger-parameters.csv`: transcription of Table A2; nine exchanger sections with shell/tube dimensions, tube counts, flow passes, baffle data, roughness, fouling deposition/removal parameters, activation energy, aging assumptions, cleaning durations and cleaning costs.
- `processed/economic-parameters.csv`: transcription of Table A3; fuel price, production cost, carbon price, emission factor and furnace efficiency.
- `DATA-AVAILABILITY.txt`: documents the limits on obtaining the 1240-day process time series.

## Use and limitations
This is a valuable industrial fouling/HEN case with engineering geometry, fouling kinetics, cleaning and economic parameters. It can support a dynamic fouling model and scenario analysis, but the process time series cannot be reconstructed from the article's figure and is not included. Do not describe the 1240 days as locally archived data. The source article states that its plant model was validated using actual refinery measurements; its case-study optimization then used that model with controlled parameter mismatch.

## Provenance
The tables were transcribed from Appendix A, Tables A2 and A3. The source article is open access under CC BY 4.0; cite the paper and comply with the license/attribution requirements.
