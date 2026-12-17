# REF-X 1,240-day refinery preheat-train dataset — acquisition dossier

**Status: the exact raw/processed 1,240-day time series has NOT been obtained.** This folder records verified public evidence, source figures, related papers, and the acquisition route. It deliberately does not fabricate a CSV from plotted curves or label model outputs as plant measurements.

## What is actually known

The industrial case is the hot end of a real refinery preheat train: five exchanger units, four double-shell exchangers, represented as nine shells/units (E01A, E01B, E02A, E02B, E03A, E03B, E04, E05A, E05B). Published papers state that plant measurements of flow rates and stream temperatures are available as daily averages over **1,240 days**.

The 2020 *Processes* paper explicitly states this and publishes **Figure 15**, a plot of actual measured inlet flow rates and inlet temperatures for the five inlet streams. The plotted figure is useful for visual reconstruction only; it is not the underlying tabular data. No openly downloadable CSV/Excel containing all 1,240 daily records was found in the cited papers, thesis record, or searches performed for this dossier.

## Primary sources

1. Lozano Santamaría, F. & Macchietto, S. (2020). “Stability of Optimal Closed-Loop Cleaning Scheduling and Control with Application to Heat Exchanger Networks under Fouling.” *Processes*, 8(12), 1623. DOI: https://doi.org/10.3390/pr8121623
   - Industrial case: Section 6.1.
   - 1,240-day daily averages: Section 6.1.
   - Actual inlet stream profiles: Figure 15.
   - Figure 15 image: https://mdpi-res.com/processes/processes-08-01623/article_deploy/html/images/processes-08-01623-g015-550.jpg
   - Full article: https://www.mdpi.com/2227-9717/8/12/1623
   - PDF: https://www.mdpi.com/2227-9717/8/12/1623/pdf

2. Lozano-Santamaria, F. & Macchietto, S. (2021 online / 2022 issue). “Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling.” *Heat Transfer Engineering*, 43, 1349–1364. DOI: https://doi.org/10.1080/01457632.2021.1963537
   - Section “Network optimization and validation” confirms the five-exchanger network and 1,240 daily averages.
   - Table 3: exchanger/fouling/cleaning specifications.
   - Table 4: stream inlet conditions and physical properties.
   - Full article: https://www.tandfonline.com/doi/full/10.1080/01457632.2021.1963537

3. Lozano Santamaria, F. (2020). PhD thesis, “Optimization of refinery preheat trains undergoing fouling: control, cleaning scheduling, retrofit and their integration.” Imperial College London. DOI: https://doi.org/10.25560/96766
   - Institutional record and PDF metadata: https://spiral.imperial.ac.uk/entities/publication/e2d38b5f-6e52-4843-a9ac-bca50ef99244
   - Direct PDF endpoint: https://files.core.ac.uk/download/511316852.pdf
   - Chapter 4 includes REF-X and discusses predictions against plant measurements over a 1,240-day horizon. The thesis is not confirmed to include the raw CSV.

## Related publications — same research group / related refinery evidence

- Coletti, Lozano Santamaría, Díaz-Bejarano & Macchietto (2018), “Optimization of refinery preheat trains: predictive maintenance and operations improvement,” AIChE Spring Meeting. Describes the same hot-end five-exchanger industrial network and models fitted/validated against plant data. No public raw data file identified.
- Lozano Santamaría & Macchietto (2020), “Online Optimal Cleaning Scheduling and Control of Heat Exchanger Networks under Fouling with Large Disturbances.” DOI: https://doi.org/10.1016/B978-0-12-823377-1.50201-9. Related industrial application; no data file identified.
- Díaz-Bejarano, Coletti & Macchietto (2017), “Thermo-hydraulic analysis of refinery heat exchangers undergoing fouling.” DOI: https://doi.org/10.1002/aic.15457. Earlier exchanger-level plant-data study; related industrial context, not demonstrated to be the complete REF-X 1,240-day network file.
- Díaz-Bejarano, Coletti & Macchietto (2018), “Modeling and Prediction of Shell-Side Fouling in Shell-and-Tube Heat Exchangers.” DOI: https://doi.org/10.1080/01457632.2018.1446814. Includes E04/E02AB/E05AB fouling history; no raw dataset identified.
- Díaz-Bejarano, Coletti & Macchietto (2020), “A Model-Based Method for Visualization, Monitoring, and Diagnosis of Fouling in Heat Exchangers.” DOI: https://doi.org/10.1021/acs.iecr.9b05490. Uses three real refining case studies, including measured inlet variables for E05AB; not established as the full REF-X dataset.
- Díaz-Bejarano et al. (2017), “Organic and inorganic fouling in heat exchangers – Industrial case study: Analysis of fouling state.” DOI: https://doi.org/10.1016/j.apenergy.2017.10.018. A separate 1,256-day E155AB dataset from a different case; do not merge it with REF-X.

## Figure 15 channel inventory

The figure plots five inlet streams (crude oil and recycle streams BPA, SS4, SS5, RS) for:
- Flow rate (kg/s)
- Inlet temperature (K)
- Time axis spanning approximately day 0 to day 1,240

See `figure-15-channel-inventory.csv`. This is a channel inventory, **not** a daily time-series extract. Digitizing the plotted traces would produce approximate values and must be labelled as graph-digitized estimates with uncertainty, never as original historian records.

## Acquisition route

Request the original daily-average data from the authors. Ask for:
- the complete 1,240-row (or more, if sub-daily source data exist) CSV/XLSX;
- timestamps or day index and timezone/reference date;
- every measured inlet flow and temperature channel, plus measured outlet temperatures and pressure drops if available;
- tag/channel names, units, calibration notes and sensor locations;
- missing-value, outlier and imputation logs;
- exchanger cleaning/maintenance events and operating-mode changes;
- a data dictionary and permission/licence for research use and redistribution;
- if confidentiality prevents sharing, an anonymized or normalized copy and permission to publish derived results.

Potential author contacts:
- Federico Lozano-Santamaria: f.lozano-santamaria16@imperial.ac.uk
- Sandro Macchietto: s.macchietto@imperial.ac.uk (corresponding author on related AIChE paper; verify current contact details before use)

**No email has been sent by this repository update.**

## Validation boundary

Until the actual records are received:
- do not claim independent validation against REF-X has been completed;
- do not compute or report MAE/RMSE/bias/energy closure as if calculated from the 1,240-day historian;
- do not fill missing time-series records with simulated/model-generated values;
- keep any later graph-digitized Figure 15 traces in a separate `derived/figure-digitized/` folder, with digitization method and uncertainty.

## Search result

No openly downloadable full 1,240-day REF-X dataset was found in the primary articles, thesis repository record, related publications, or GitHub searches checked for this acquisition pass. The evidence supports existence and repeated use of the plant dataset, not public release of its underlying file.


## Channel-count clarification (2026-12-17)

The thesis reports the complete REF-X measurement scope as five flow indicators plus seventeen temperature indicators (22 channels over 1,240 daily-average time points, if the panel is complete). The Figure 15 CSV in this folder intentionally lists only the ten plotted inlet series: five flow rates and five inlet temperatures for Crude, BPA, SS4, SS5 and RS. It is not the full 22-channel dictionary or a time-series export. The remaining temperature indicators must be obtained from the source tag dictionary; they must not be inferred from Figure 15.
