# Saudi Aramco / Luberef Yanbu VDU B-1001 fired-heater HEN case (2022)

## Source
Farooq and Almutairi (2022), “Pinch analysis spots design retrofits to support Aramco unit upgrades,” *Oil & Gas Journal*, 7 February 2022.
Article: https://www.ogj.com/refining-processing/article/14233848/pinch-analysis-spots-design-retrofits-to-support-aramco-unit-upgrades

## Industrial provenance
The article describes a real vacuum distillation unit at Yanbu, Saudi Arabia, operated by Luberef / Saudi Aramco. The authors report that Aramco extracted specific VDU hot-stream and cold-stream data from plant information to evaluate the B-1001 fired-heater heat-exchanger network. The material balance was checked against actual plant data, with a reported 1–2% maximum engineering tolerance.

## Published quantitative information
- Existing VDU HEN ΔTmin: 34°C.
- Existing hot and cold utility target loads: 21.53 and 17.13 Gcal/h, respectively.
- Existing crude heating requirement from storage to VDU column T-1001: approximately 57.3 Gcal/h.
- B-1001 feed preheater share: about 35.8 Gcal/h (62.5%); furnace supplies approximately 21.5 Gcal/h (37.5%).
- Proposed modifications identify about 6.6 Gcal/h of potential heating-duty reduction from recovery of previously rejected/wasted heat.
- Furnace duty reduction of about 2 Gcal/h is associated with a 21.2°C rise in feed temperature to B-1001 and selected modifications, including four new exchangers.
- Approximately 4.6 Gcal/h from vacuum residue is considered for medium-/low-pressure steam generation.
- The combined retrofit programme is reported to reduce fuel-gas demand by 21.7 MMBtu/h; NPV about USD 9.1 million and average IRR about 11%.

## Why no stream CSV is included
The article's Table 1 contains the VDU hot/cold stream data as an embedded image. The low-resolution version accessible in this acquisition could not be read reliably enough to transcribe temperatures, duties and stream IDs. The source stream table is therefore **not** represented as downloaded or extracted here. This directory stores only the source and verified aggregate results. No individual stream values are guessed.

To make this a full numerical HEN case, obtain the source's full-resolution Table 1 from the publisher or Aramco/Luberef and verify the stream rows before adding CSVs.

## Research use
This is a high-value additional industrial refinery case for HEN retrofit, steam integration, furnace duty reduction and staged retrofit planning. It is not yet a reproducible stream-level benchmark in this repository because Table 1 remains unavailable at readable resolution.

## Data handling
The values in `processed/aggregate-results.csv` are transcribed from the article narrative. They are aggregate targets and should not be mixed with individual process stream rows. Source article attribution is required.
