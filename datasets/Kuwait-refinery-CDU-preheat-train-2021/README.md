# Kuwait refinery CDU crude-oil preheat train (2021)

## Primary source
Ibrahim H. Alhajri, Mamdouh A. Gadalla, Omar Y. Abdelaziz and Fatma H. Ashour (2021), “Retrofit of heat exchanger networks by graphical Pinch Analysis – A case study of a crude oil refinery in Kuwait,” *Case Studies in Thermal Engineering*, 26, 101030. DOI: https://doi.org/10.1016/j.csite.2021.101030.
- Article: https://www.sciencedirect.com/science/article/pii/S2214157X21004439
- Open access under CC BY 4.0.
- Stream table: Appendix Table A3; existing exchanger table: Appendix Table A2.
- Source text confirms the case is a real Kuwait refinery CDU crude preheat train. The current case processes approximately 170,000 bbl/day crude with API 32.

## Archived content
- `processed/streams.csv`: eight hot process streams plus the single crude-oil feed represented in four sequential heating stages (HEN1, HEN2, HEN3 and fired furnace). The four crude rows are **stages of one feed path**, not four independent cold streams.
- `processed/exchanger-matches.csv`: all 19 existing exchanger records from Table A2, including both parallel trains.
- `processed/energy-targets.csv`: Table 1 utility targets at ΔTmin 12.5–30°C.
- `processed/retrofit-results.csv`: current operation and two retrofit alternatives described in Sections 3.4–3.5.

## Stream data and modelling notes
The source reports stream supply/target temperatures and enthalpy changes in MW, but does not publish a direct CP column in Table A3. The `heat_capacity_flow_MW_per_K_derived` column is calculated as |ΔH|/|ΔT| and is explicitly labelled as derived. This is a segment-average CP; the authors state their graphical method can account for variable heat-capacity flow, so a constant-CP approximation should be treated as a simplification for each tabulated interval.

The crude feed is heated from 27°C through three preheat networks to 265°C and then in the furnace to 365°C. The process includes a desalter and flash drum; the flash drum vapour fraction is reported as 7.5 wt%. The crude feed is split into two parallel trains, so Table A2 has paired exchangers with suffix c.

The total hot-stream enthalpy change and total cold-feed heating enthalpy change are not expected to match directly because the stream table covers different equipment/process boundaries, includes furnace duty and the flash separation, and does not enumerate every cooler/utility stream in the same table. Do not treat the sum of Table A3 entries as a single closed HEN balance without reconstructing the full process boundary.

## Source-reported targets and retrofit
At existing ΔTmin=12.5°C, hot and cold utility targets are 68.07 MW and 50.66 MW. The pinch temperatures are 135.8°C (hot) and 123.3°C (cold). For ΔTmin 12.5, 20, 25 and 30°C, targets are recorded in `energy-targets.csv`.

The limited retrofit moves E1 and installs one new exchanger. The furnace duty decreases from 93 to 89 MW, annual operating savings are about $783,360, capital investment $443,763 and payback 0.57 years. The extensive retrofit splits the second crude train (40% and 10% branches), adds New1, New2, E1+ and E1++, and relocates E1. Reported furnace savings are 10.38 MW (11.2%), annual operating savings about $2,032,819, capital $1,774,598 and payback 0.87 years.

## Appropriate use
This is one of the most relevant refinery datasets in the repository because it contains real CDU process-stream temperatures, enthalpy changes, existing exchanger matches/areas, utility targets and retrofit economics. It is particularly suitable for retrofit optimization and network-reconfiguration studies. It is not a full raw historian export, and stream CP values in this repository are derived segment averages.

## Licence and citation
The paper is open access under Creative Commons Attribution 4.0. Attribute Alhajri et al. (2021) and retain DOI/source links when redistributing derived transcriptions. See `LICENSE-AND-ATTRIBUTION.txt`.
