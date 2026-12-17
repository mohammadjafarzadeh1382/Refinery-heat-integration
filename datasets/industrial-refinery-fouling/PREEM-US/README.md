# Preem Sweden and US refinery — deposit-aging case studies

## Status
Underlying plant monitoring records are not publicly linked as raw CSV/XLSX. However, the open 2017 conference paper (precursor to the 2019/2020 journal paper) discloses a three-year period for the US case, explicit cleaning-event dates, and operating-condition summaries for Preem. Those published values are stored in the companion CSVs.

## Source
Ishiyama, E.M., Falkeman, E., Wilson, D.I. & Pugh, S.J. (2017 conference paper; journal version published online 2019 and issue 2020), “Quantifying Implications of Deposit Aging from Crude Refinery Preheat Train Data.” Heat Transfer Engineering 41(2), 115–126. DOI https://doi.org/10.1080/01457632.2018.1522072
- Open conference paper: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/02_Ishiyama_Quantifying-Implications-of-Deposit-Aging-from-Crude.pdf
- Journal record: https://www.tandfonline.com/doi/abs/10.1080/01457632.2018.1522072
- Corresponding author: Edward M. Ishiyama, edward.ishiyama@htri.net
- Preem co-author: Erik Falkeman, Preem Raffinaderi AB.

## Case A — Preem Göteborg refinery, Sweden
Reported monitoring variables include stream temperatures, flow rates and gauge pressures. Pressure-drop measurements were taken across groups E45, E5AB and E50ABC. The paper states that monitoring data supplied by Preem were used.

Published Table 2 summary stored in preem-2017-published-operating-summary.csv:
- E45: effective area 730 m² per shell; clean U 150–300 W/m²K; crude-side surface temperature 220–260 °C; shear stress 5–15 Pa.
- E5AB: 405 m²; clean U 80–200 W/m²K; temperature 180–240 °C; shear stress 0.1–5 Pa.
- E50ABC: 260 m²; clean U 100–500 W/m²K; temperature 160–235 °C; shear stress 0.1–4 Pa.

For E45, the article reports time period A from 9 August 2015 to 3 September 2015 and time period B from 25 September 2015 to 7 October 2015. Figures 3–5 show derived fouling resistance, deposit thickness and thermal conductivity, not the underlying raw Historian channels. The plotted quantities are calculated from monitoring measurements and include uncertainty from pressure-drop measurement.

## Case B — unnamed US refinery
The full conference paper states that the exchanger was downstream of the desalter and that monitoring data were collected over **three years**. Data reconciliation generated the exchanger performance plots. The paper identifies a plant shutdown at the end of 2008 and notes some bypass actions were not recorded.

Published cleaning events stored in us-refinery-cleaning-events.csv:
- A: 17–22 March 2006, hydro blasting.
- B: 22 July–9 August 2006, gas-oil wash.
- C: 25 March–5 April 2007, gas-oil wash.
- D: 8–17 January 2008, gas-oil wash.
- E: 28 October 2008–2 January 2009, hydro blasting.

The figure shows derived overall heat-transfer coefficient and fouling-resistance histories. It is not the raw temperature/flow Historian series.

## Data acquisition
Request separate anonymized time-series exports for the Preem and US cases:
- original temperatures, flows, gauge pressures and tag names;
- timestamps and sampling cadence;
- raw and reconciled/cleaned versions separately;
- cleaning events, shutdowns, bypasses and process changes;
- data-quality flags and data dictionary;
- permissions for research use and redistribution.

No email has been sent by this repository update.

## Additional audit notes (2026-12-17)

- The 2017 HEFC paper and journal version (online 2019; issue 2020) are publication versions of the same Preem and US case studies, not independent datasets.
- US event E remains transcribed as 2008-10-28 through 2009-01-02. The Figure 6 axis is described as ending around 2008-11-06 and the text notes a shutdown at end-2008. This boundary discrepancy is unresolved; do not infer post-clean recovery from the figure.
- The 2020 deposit-ageing visualization paper is a modelled generic 22-shell network, not an additional measured refinery data source.
- See the [cross-publication lineage and ageing audit](../../../literature/RIJEKA-PREEM-FOULING-LINEAGE-AND-AGEING-AUDIT-2026-12-17.md).


## Comprehensive primary-source audit closeout (2026-12-17)

See literature/PREEM-REFX-COMPREHENSIVE-PRIMARY-SOURCE-AUDIT-2026-12-17.md for the full audit.

- The 2017 HEFC paper and 2019-online/2020-issue journal article are the same two case studies, not independent datasets.
- Preem and unnamed US refinery are distinct sites. Preem monitoring inputs are temperatures, flow and gauge pressure/pressure-drop where available; the three groups are E45, E5AB and E50ABC.
- Table 2 ranges remain distinct from period-specific E45 values: Table 2 E45 surface temperature 220–260 °C; period A analysis 220–240 °C and 7–15 Pa shear.
- E45 period A: 2015-08-09 to 2015-09-03; period B: 2015-09-25 to 2015-10-07. They are selected observation windows, not a continuous full-train series.
- Pressure-drop uncertainty ±10% is an assumed analysis uncertainty; roughness 43/200 μm are sensitivity bounds, not measurements.
- Rf, deposit thickness, conductivity, deposit age and ageing constants are inferred/fitted. The authors state deposits were not analyzed in a laboratory.
- US event E date remains 2008-10-28 to 2009-01-02, but Figure 6 boundary near 2008-11-06 and end-2008 shutdown prevent assuming full event/post-clean recovery. Some bypass actions were not recorded.
- Available-source audit is closed. Raw Historian, complete cleaning/bypass logs, tags/cadence and permissions remain acquisition gaps.
