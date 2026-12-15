# Saudi Aramco / Luberef Yanbu VDU B-1001 HEN case (2022)

**Dataset ID:** `ARAMCO-YANBU-VDU-B1001-2022`  
**Classification:** real industrial refinery case; aggregate retrofit targets and narrative temperature observations transcribed from published articles.  
**Disposition:** accepted for aggregate industrial case-study context and source-backed target comparisons; **not** a reproducible stream-level Pinch/HEN benchmark.

## Source lineage

The case is documented in two articles by Zeeshan Farooq and Sami Almutairi. They describe the same Yanbu VDU study and count as one site/case:

1. Part 1 — 3 January 2022, “Low-cost retrofits to improve efficiency at Aramco refinery,” *Oil & Gas Journal*: https://www.ogj.com/refining-processing/article/14223162/low-cost-retrofits-to-improve-efficiency-at-aramco-refinery
2. Part 2 — 7 February 2022, “Pinch analysis spots design retrofits to support Aramco unit upgrades,” *Oil & Gas Journal*: https://www.ogj.com/refining-processing/article/14233848/pinch-analysis-spots-design-retrofits-to-support-aramco-unit-upgrades

Part 1 describes the VDU and existing HEN configuration and narrates exchanger-side temperatures. Part 2 presents Table 1 with the selected hot/cold stream data as an embedded image, followed by base/retrofit aggregate utility targets and project results.

## Industrial provenance

The published study states that the plant historian supplied flow rates, temperatures and pressures across different time intervals and yearly average production/processing rates. The study also reports comparison of the plant simulation/material and heat balances with actual plant data, lab data and equipment rating information.

The actual source study was industrial and plant-data-based. The repository does **not** contain the source historian export, the original simulation model or the complete stream-level Table 1.

Part 1 identifies the Yanbu VDU capacity as **40,000 b/d**, with feed heating from **65°C** at storage to **318°C** after the HEN and **418°C** after fired heater B-1001. The HEN is described as having 17 heat exchangers in addition to several air coolers.

## Archived data and documentation

| File | Contents |
|---|---|
| `processed/aggregate-results.csv` | 23 source-reported aggregate, retrofit, steam and economic metrics with configuration and provenance labels |
| `processed/unit-context.csv` | 6 source-reported VDU context values: throughput, temperatures, exchanger count and column pressure |
| `processed/process-temperature-observations.csv` | 43 temperature observations transcribed from the Part 1 narrative; no inferred duties or flow rates |
| `validate_aramco_yanbu.py` | Standard-library QA validator for aggregate identities, unit context and hot/cold temperature directions |
| `SOURCE-REVIEW.md` | Two-article source review, provenance, scope and missing Table 1 assessment |
| `QA-REPORT.md` | Numerical checks, interpretation, acceptance and limitations |
| `REUSE-AND-LICENCE-REVIEW.md` | Source reuse and redistribution restrictions |
| `DATA-AVAILABILITY.txt` | Exact statement of accessible and missing data |

A request draft for the missing stream table is stored at `requests/08_ARAMCO_YANBU_B1001_STREAM_DATA_REQUEST.md`. **It has not been sent.**

## Published base and retrofit targets

The aggregate table preserves three different operating/design cases. Do not merge them:

| Case | ΔTmin | Hot utility target | Cold utility target |
|---|---:|---:|---:|
| Existing VDU HEN | 34°C | 21.53 Gcal/h | 17.13 Gcal/h |
| Economic range-analysis optimum | 25°C | — | — |
| Selected retrofit target | 22°C | 19.5 Gcal/h | 15.1 Gcal/h |

The reported crude heating requirement from storage to column T-1001 is 57.3 Gcal/h: about 35.8 Gcal/h is assigned to B-1001 feed preheating and 21.5 Gcal/h to furnace heating. Their reported shares (62.5% and 37.5%) are reproduced by calculation from these values.

Other published estimates are kept separately by scope:
- 6.6 Gcal/h potential reduction in heating duty from recovering rejected/wasted heat.
- 2.0 Gcal/h reduction in furnace duty associated with selected modifications and a 21.2°C feed-temperature increase.
- 4.6 Gcal/h of vacuum-residue heat available for MP/LP steam generation; the article reports 2.5 Gcal/h for MP and 2.1 Gcal/h for LP steam.
- 9.2 MMBtu/h fuel reduction for the steam-generation modification; 21.7 MMBtu/h (0.54 MMcfd) for all three proposed retrofits.
- NPV of about USD 9.1 million and average IRR about 11%, as source-reported economic estimates.

These values have different scopes. The QA script does not force the 6.6, 2.0 and 4.6 Gcal/h values into an invented balance, and it does not add the 9.2 MMBtu/h component to the 21.7 MMBtu/h all-project estimate.

## QA summary

- 23 aggregate metric records are checked for unique identifiers, expected values, units and source provenance.
- The 35.8 + 21.5 Gcal/h base heating split equals 57.3 Gcal/h.
- Calculated shares are 62.478% preheater and 37.522% furnace, consistent with the published 62.5% / 37.5% after rounding.
- Base-to-retrofit hot and cold utility target reductions are both 2.03 Gcal/h.
- MP + LP steam-generation heat is 4.6 Gcal/h, matching the reported vacuum-residue heat available for this purpose.
- The 43 narrative temperature observations are checked for duplicate IDs, provenance, plausible numerical range and hot/cold temperature direction.

These are source transcription and internal consistency checks, not independent historian reconciliation or a plant energy-balance validation.

## Critical limitation — missing Table 1 stream rows

The selected hot/cold stream Table 1 in Part 2 is embedded as an image. The accessible image rendition was not sufficiently legible for safe numeric transcription, and no machine-readable table or raw historian extract is present. The 43 temperature observations in this repository come from the Part 1 prose narrative; they are not a replacement for the Table 1 pinch stream data.

Accordingly, do not claim that this folder enables reproduction of the published composite curves, heat cascade, 34°C pinch target or HEN stream-level model. Stream IDs, full supply/target endpoints, duties, Cp/mCp and flow rates from Table 1 remain unavailable. A formal request draft is recorded but not sent.

## Research use

Use this case for:
- documented industrial context of refinery VDU heat integration;
- verification of published aggregate utility-target comparisons;
- source-backed temperature-path context for the Yanbu HEN;
- discussion of phased retrofit, steam generation and source-reported project economics.

Do not use the present folder as a row-level Pinch/HEN benchmark, raw historian dataset, fouling time series, independent industrial validation set, or proof of achieved energy savings. The cited article reports proposed/studied retrofit estimates, not an independently monitored post-implementation time series.
