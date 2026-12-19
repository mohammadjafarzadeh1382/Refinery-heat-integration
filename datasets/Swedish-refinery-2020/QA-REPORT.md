# Swedish refinery 2020 — site-wide aggregate evidence QA

**Review date:** 2026-12-17  
**Dataset class:** published industrial refinery aggregate energy-targeting case  
**Disposition:** ACCEPTED FOR AGGREGATE SITE-WIDE ENERGY TARGETING; 212 ROW-LEVEL STREAM TABLE NOT AVAILABLE; NOT RAW HISTORIAN.

## 1. Source and site scope

Svensson, E., Morandin, M., Harvey, S. & Papadokonstantakis, S. (2020), “Studying the Role of System Aggregation in Energy Targeting: A Case Study of a Swedish Oil Refinery,” *Energies*, 13(4), 958. DOI: https://doi.org/10.3390/en13040958. The article is published under CC BY 4.0; attribute the authors and source.

The paper describes the refinery anonymously in the body text, but its reference list (printed p. 28) explicitly cites Andersson et al. (2013), *Pinch analysis at Preem LYR* (ref. 44), and Åsblad et al. (2014), *Pinch analysis at Preem LYR II—Modifications* (ref. 45). This identifies the case as the same Preem LYR site lineage. Section 2.2 (printed pp. 6–7) reports 11.4 million tonnes/year crude-processing capacity, 16 process units and seven process areas.

## 2. Stream inventory boundary

The paper reports 122 hot streams, 90 cold streams and 212 streams in total. Temperatures and heat loads for most refinery heat exchangers were collected in 2008 with process engineers. The accessible paper does not provide a complete machine-readable 212-row table. No individual stream rows have been reconstructed from aggregate totals or targeting tables.

The repository's `processed/published-site-energy-evidence.csv`, `processed/site-summary.csv` and `processed/energy-targets-table1.csv` contain aggregate evidence and scenario transcriptions, not a row-level stream inventory.

## 3. Aggregate energy evidence

| Metric | Published value |
|---|---:|
| Cold-stream heat demand | 1,226 MW |
| Hot-stream cooling demand | 1,372 MW |
| Furnace heat supplied to process | 409 MW |
| Steam-network heat supplied to process | 167 MW |
| Direct process-to-process heat recovery | 650 MW |
| HP steam supplied by utility boilers | 25 MW |
| Current total hot utility | 434 MW |

### Arithmetic checks

1. Non-furnace process heat requirement: 1,226 − 409 = **817 MW**.
2. Reported direct recovery plus process steam: 650 + 167 = **817 MW**.
3. Current hot utility: 409 + 25 = **434 MW**.
4. Difference between aggregate hot-stream cooling demand and cold-stream heat demand: 1,372 − 1,226 = **146 MW**.

The first three identities reconcile the reported aggregate accounting. The 146 MW difference is between totals over distinct hot- and cold-stream inventories; it must not be labelled a network energy-balance residual without the complete system boundary and utility/exchanger mapping.

## 4. Energy-targeting scenario table

The archived Table 1 transcription contains 28 rows across seven integration/aggregation cases and four ΔTmin values (0, 10, 20 and 30°C). The unrestricted site-wide case reports hot-utility targets of 116, 162, 194 and 224 MW, respectively. The complete intra-area plus adjacent-area case reports 117, 162, 194 and 228 MW for the same ΔTmin sequence.

The scenarios demonstrate that energy targets depend on permitted integration boundaries, process-unit restrictions and utility aggregation. Do not interpret these targets as measured operating utility values or stream-level validation observations. Where Table 1 cells are blank/ditto in the source, the transcription retains that source condition rather than inventing values.

## 5. Preem LYR source-lineage cross-check

The 2020 article's reference list (printed p. 28) cites both Andersson et al. (2013), *Pinch Analysis at Preem LYR* (Part I), and Åsblad et al. (2014), *Pinch Analysis at Preem LYR II—Modifications* (Part II). This establishes the same Preem LYR site lineage. The 2014 Part II report explicitly uses the Part I stream inventory and includes 19 ICR 810 rows and 12 MHC 240 rows in Tables 5 and 6. Those 31 published rows are transcribed in `datasets/Preem-LYR-2013/part-ii-2014/`. A separate crosswalk shows the 19 ICR rows share the 2015 HCU thesis Table 9.1 lineage: all 19 IDs/temperatures align after rounding, while 18/19 duties match at 0.1 MW precision and 810-5B differs (23.3 vs 23.36435 MW).

However, the 2020 paper (Section 2.2, printed p. 7) says most of its 212 streams were collected in 2008, while the cited Part I report describes process-computer screenshots dated 23 April 2010 and inventory work in November–December 2011. The citations establish the same site and a connected source lineage, but do not prove that the 212-row table and the Part I workbook are identical or refer to the same snapshot. No verified crosswalk maps the 212 streams to the 2013/2014 rows. Therefore do not merge the 212-stream aggregate cohort with the 31 Part II rows or count it as a separate site/campaign. Record the relationship as **same Preem LYR site lineage; row-level/time-snapshot overlap unproven**.

## 6. Scientific suitability

**Suitable:** site-wide energy targeting; aggregation-boundary comparisons; steam-network/process integration context; aggregate utility-target comparisons across ΔTmin and process-unit restrictions.

**Not suitable:** individual stream-level CP/Q reconciliation or composite curves from this repository alone; exchanger-level fouling resistance or pressure-drop modelling; cleaning-event analysis; chronological forecasting; independent refinery Historian validation.

No timestamps, tag dictionary, row-level flows, Cp values, exchanger fouling resistance, pressure-drop histories or cleaning events are present in this aggregate package.

## 7. Reproducibility and acceptance

The aggregate arithmetic checks are recorded in `validation/aggregate-reconciliation.csv`. This is a deterministic check of published totals and source transcriptions; it is not an independent measurement campaign and does not recreate the missing 212-row stream table.

**Open items:** acquire the detailed 212-row stream inventory only through an authorized source; preserve date, tag, unit and process-area provenance; conduct a row-level crosswalk before asserting overlap or independence with Preem LYR.

## 8. Final classification

`CLOSED_FOR_AGGREGATE_EVIDENCE_QA; 212_ROW_STREAM_TABLE_NOT_AVAILABLE; PREEM_SITE_LINEAGE_ESTABLISHED;_212_ROW_OVERLAP_UNPROVEN; NOT_STREAM_LEVEL_HEN; NOT_RAW_HISTORIAN; NOT_FOULING_VALIDATION`.
