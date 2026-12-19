# Swedish oil refinery – site-wide heat integration case (2020)

## Source
Elin Svensson, Matteo Morandin, Simon Harvey and Stavros Papadokonstantakis (2020), "Studying the Role of System Aggregation in Energy Targeting: A Case Study of a Swedish Oil Refinery," Energies, 13(4), 958.
- DOI: https://doi.org/10.3390/en13040958
- Article: https://www.mdpi.com/1996-1073/13/4/958
- Open-access article; cite the source paper and comply with the publisher's CC BY terms.

## Industrial site
The paper studies a complex refinery on the west coast of Sweden with a crude-processing capacity of 11.4 million tonnes per year. It comprises 16 process units in seven process areas.

## Thermal stream information
The authors report 212 thermal streams in total: 122 hot and 90 cold. Temperatures and heat loads for most refinery heat exchangers were collected in 2008 with help from process engineers. The detailed 212-row stream table is not supplied as a machine-readable supplementary data file in the accessible article. No individual stream rows have been reconstructed or fabricated here.

## Archived data
- processed/site-summary.csv: site-level measured/reported heat totals and existing utilities.\n- processed/published-site-energy-evidence.csv: structured machine-readable aggregate figures for stream counts, heat totals, furnace/steam contributions and current hot utility. This is aggregate evidence, not the 212 individual stream records.
- processed/energy-targets-table1.csv: transcription of the article's Table 1, including 28 aggregation / DeltaTmin scenarios and four utility configurations where reported.
- DATA-AVAILABILITY.txt: documents the missing machine-readable 212-stream file.

## Source-reported site totals
- Total cold-stream heat demand: 1,226 MW.
- Total hot-stream cooling demand: 1,372 MW.
- Current hot utility demand: 434 MW, comprising 409 MW furnace heat and 25 MW high-pressure steam utility boiler input.
- Steam network delivers 167 MW to process heating.
- Direct process-to-process recovery is estimated at 650 MW.
- The paper also discusses steam required for direct injection, tracing, tank heating and turbine drives, which is not included in the stated process heat demand.

## Interpretation and limitations
This is the strongest site-wide refinery case currently identified in the repository, but it is an energy-targeting/system-aggregation case rather than a fully published stream-level HEN design benchmark. It is suitable for validating aggregate energy targeting, process-unit restrictions, total-site integration and steam-system interactions. It is not suitable for reconstructing or independently validating each of the 212 stream-level balances without access to the underlying stream table.

The paper finds that theoretical hot utility targets depend strongly on permitted process-to-process heat exchange and utility aggregation. It reports unrestricted complete-site targeting between 116 and 224 MW across the considered DeltaTmin range of 0–30°C; practical scenarios with restrictions yield higher targets. See the archived Table 1 transcription.

## Citation and reproducibility
Always cite Svensson et al. (2020). Keep the site-level aggregate results separate from stream-level CSV benchmark inputs. A public paper summary does not establish that the 212 detailed stream values are publicly available.


## Detailed stream-level data acquisition
The article reports 212 streams (122 hot and 90 cold) and says temperatures/heat loads for most exchangers were collected in 2008, but the accessible article does not provide the complete 212-row machine-readable source table. A targeted author request is prepared in `requests/06_SWEDISH_212_STREAM_DATA_REQUEST.md`. Until the source is supplied with permission, no stream rows are inferred from the aggregate site totals or targeting table.

## Additional public utility-system metadata
Two additional CSVs were extracted from the article's Figure 2 legend and Section 2.3.2:
- `processed/process-unit-abbreviation-legend.csv`: process-unit abbreviations and descriptions as printed in the article. TGTU is retained as part of the SRU description, consistent with the paper's legend. The paper reports 16 process units in seven areas; the legend is an abbreviation list and should not be used to infer missing stream-to-unit assignments.
- `processed/utility-system-conditions.csv`: four existing steam-header pressure levels (HP 40, IP 22.4, MP 11.6, LP 4.6 bar(a)); HP/IP turbine admission superheat temperatures (390/300 °C); and the saturated steam condition for process generation/heating. Blank/not-reported superheat values for MP and LP are not inferred.

These utility conditions are useful for total-site integration context, but they are not the missing 212 process-stream records. The article states that 122 hot and 90 cold streams were identified and that most exchanger temperatures/loads were collected in 2008; it does not provide the full row-level stream table as a machine-readable supplement.


## Preem LYR source-lineage cross-check (17 December 2026)

The 2020 paper's reference list (printed p. 28) cites both:
- Andersson et al. (2013), *Pinch Analysis at Preem LYR* (reference 44).
- Åsblad et al. (2014), *Pinch Analysis at Preem LYR II — Modifications* (reference 45).

This identifies the refinery in the 2020 case study as the same Preem LYR site lineage, not a separate anonymous Swedish refinery. Section 2.2 (printed pp. 6–7) reports 16 process units in seven areas and 212 streams (122 hot, 90 cold). The 2014 report explicitly says it is Part II and uses the Part I stream inventory. It publishes 19 ICR 810 rows and 12 MHC 240 rows in Tables 5 and 6; these 31 rows are transcribed under `datasets/Preem-LYR-2013/part-ii-2014/`.

A date conflict remains: the 2020 paper says most stream temperatures/loads were collected in 2008, while the cited 2013 Part I report describes process-computer screenshots dated 23 April 2010 and inventory work in November–December 2011. Site identity is established; row-level identity and time-snapshot overlap are not. Record the relation as **same refinery/site lineage; 212-row overlap and exact date basis unproven**. Do not merge the 212-stream aggregate cohort with the 31 Part II rows or count the 2020 study as an independent refinery site/campaign until a row-level crosswalk is available.


## Engineering QA update — 17 December 2026

- Detailed aggregate and source-lineage review: [QA-REPORT.md](QA-REPORT.md).
- Arithmetic checks: [validation/aggregate-reconciliation.csv](validation/aggregate-reconciliation.csv).
- Aggregate identities verified: 1,226−409=817 MW; 650+167=817 MW; 409+25=434 MW.
- The 146 MW difference between total hot- and cold-stream duties is a diagnostic difference between separate inventories, not a closed network imbalance.
- The article cites Preem LYR Parts I and II, but its 2008 collection period and the 2010-04-23 screenshots described in Part II do not establish row-level identity. No dataset merge or independent-campaign claim is allowed.
- The 212 individual stream rows and raw Historian time series remain unavailable.
