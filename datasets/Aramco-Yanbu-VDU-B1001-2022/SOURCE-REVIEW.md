# Aramco / Luberef Yanbu VDU B-1001 — source and provenance review

**Review date:** 2026-12-16  
**Dataset ID:** `ARAMCO-YANBU-VDU-B1001-2022`  
**Classification:** real industrial refinery case; published aggregate targets and narrative temperature observations; not a public raw historian dataset.

## 1. Source lineage

The case is documented in two complementary Oil & Gas Journal articles by Zeeshan Farooq and Sami Almutairi:

1. **Part 1 — 3 January 2022:** “Low-cost retrofits to improve efficiency at Aramco refinery.”  
   https://www.ogj.com/refining-processing/article/14223162/low-cost-retrofits-to-improve-efficiency-at-aramco-refinery  
   This article provides the Yanbu VDU process configuration, the existing HEN flow narrative, several exchanger-side temperatures, the pinch-analysis method and the role of the plant historian in model construction.

2. **Part 2 — 7 February 2022:** “Pinch analysis spots design retrofits to support Aramco unit upgrades.”  
   https://www.ogj.com/refining-processing/article/14233848/pinch-analysis-spots-design-retrofits-to-support-aramco-unit-upgrades  
   This article provides the selected hot/cold stream Table 1 as an embedded image, aggregate base-case utility targets, retrofit targets, modifications and project economics.

The articles describe the same Yanbu VDU study and must be treated as one industrial case, not two independent refinery datasets.

## 2. Industrial provenance and data generation

Part 2 states that the primary simulation model was built from operating data supplied by the Yanbu plant historian, including flow rates, temperatures and pressures across different time intervals and annual average production/processing rates. It also says the study extracted specific hot and cold stream data for the B-1001 fired-heater HEN.

Part 1 describes comparing model material/heat balances with actual plant data, lab data and product specifications, then replacing equipment models with rating models based on actual exchanger and pump rating data before extracting streams for pinch analysis.

This establishes that the underlying study was plant-data-based. It does **not** mean the raw historian records, the complete simulation model, or all Table 1 stream values are publicly available in this repository.

## 3. Source material available and transcribed

### Part 1 narrative temperature observations

The following source-reported operating temperatures are transcribed into `processed/process-temperature-observations.csv`:

- E-1003: atmospheric residue feed 65→85°C; VGO 119→99°C.
- E-1001 A/B and E-1012 A/B: atmospheric residue feed 85→106°C; 100 SN 243→107°C in E-1001 A/B and 107→66°C in E-1012 A/B.
- E-1002 A/B and E-1013 A/B: feed 106→132°C; 300 SN 276→145°C and then 145→67°C.
- E-1004 A/B: feed 132→151°C; first pumparound 257→240°C.
- E-1005 A/B: feed 151→179°C; 700 SN is reported at 315°C, but the article does not explicitly state its outlet temperature at this exchanger.
- E-1006 A/B: feed 179→212°C; second pumparound 292→252°C.
- E-1007 A/B: feed 212→258°C; excess overflash 365→265°C.
- E-1008 A/B/C: feed 258→329°C; residue 370→262°C.
- E-1009 A/B/C: second feed branch 212→311°C; third pumparound 335→262°C.
- E-1014 A/B: 700 SN 161→69°C.
- B-1001: combined feed to the fired heater 318→418°C.

These are temperature observations copied from the article narrative. They are **not** the hot/cold Table 1 pinch streams and do not contain the associated mass flow, heat capacity, heat duty or pressure for each stream. The single 700 SN value of 315°C at E-1005 is deliberately kept as a reported temperature point, not converted into an invented exchanger outlet.

### Part 2 aggregate targets and economic results

The source-reported quantitative values are stored in `processed/aggregate-results.csv`, with explicit configuration and source-type labels. These include the base case, the selected retrofit case, steam-generation estimates and combined project economics.

The unit-level context is stored separately in `processed/unit-context.csv`. The 40,000 b/d figure refers to the VDU capacity in Part 1; it is not the capacity of the entire refinery.

## 4. Missing primary stream table

Part 2 Table 1 is embedded in the OGJ HTML article as an image. The image representation exposed in the accessible page was not readable at sufficient resolution for reliable extraction of stream IDs and numeric values. No row-level Table 1 CSV, workbook or historian export was found in the repository or the source material reviewed for this pass.

Consequently:
- No hot/cold stream IDs, duties, mCp/Cp or flow rates have been inferred from the aggregate targets.
- No composite curves, heat cascade or pinch temperature has been recreated from the temperature narrative alone.
- The 13 original aggregate entries and the additional source-reported values remain aggregate case-study evidence, not stream-level HEN inputs.
- A formal author/data-owner request is drafted in `requests/08_ARAMCO_YANBU_B1001_STREAM_DATA_REQUEST.md`; it is **not sent**.

## 5. Scope cautions and metric separation

Keep the following quantities separate:

- Existing ΔTmin = 34°C.
- Economic range-analysis optimum ΔTmin = 25°C.
- Selected retrofit design ΔTmin = 22°C.
- Existing utility targets: hot 21.53 and cold 17.13 Gcal/h.
- Selected retrofit utility targets: hot 19.5 and cold 15.1 Gcal/h.
- The 6.6 Gcal/h figure is described as potential HEN heating-duty reduction from recovery of rejected/wasted heat.
- The 2.0 Gcal/h figure is the reported furnace-duty reduction associated with selected modifications and the 21.2°C feed-temperature increase.
- The 4.6 Gcal/h figure is heat available from vacuum residue for MP/LP steam generation; Part 2 separately states 2.5 Gcal/h MP and 2.1 Gcal/h LP steam-generation heat.
- The 9.2 MMBtu/h fuel reduction is attributed to the steam-generation modification; 21.7 MMBtu/h (0.54 MMcfd) is the combined estimate for all three retrofit projects. Do not add these two values.
- NPV USD 9.1 million and average IRR 11% are source-reported economic estimates; the public article does not expose all cash-flow assumptions required for independent economic reproduction.

The 6.6, 2.0 and 4.6 Gcal/h figures have different descriptions/scopes. They are not forced into an inferred balance in the QA code.

## 6. Unit-capacity wording

Part 1 identifies the Yanbu VDU as 40,000 b/d and describes the feed heating sequence from 65°C at storage to 318°C after the HEN and 418°C after fired heater B-1001. These unit-specific values are used in `unit-context.csv`. A broader refinery description in Part 2 is not used as the VDU capacity.

## 7. Review conclusion

The source material is sufficient to preserve a useful industrial case record with verified article provenance, aggregate energy targets, project-level retrofit estimates and selected narrative temperature observations.

It is **not sufficient** to make a fully reproducible stream-level Pinch/HEN benchmark. The folder can be closed for aggregate case-study/context use, but any algorithm test that requires the original Table 1 stream inputs must remain blocked until the source table is obtained at readable quality or supplied by the authors/data owner.
