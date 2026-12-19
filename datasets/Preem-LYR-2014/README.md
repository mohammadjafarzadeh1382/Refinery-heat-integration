# Preem Lysekil — selected published stream tables

## Contents
`selected-streams-ICR810-MHC240.csv` contains a source-faithful transcription of the 31 stream rows published in Åsblad et al. (2014), *Pinch analysis at Preem LYR II: Modifications*:
- Table 5, ICR 810: 19 streams (12 hot, 7 cold).
- Table 6, MHC 240: 12 streams (8 hot, 4 cold).

Source PDF: https://publications.lib.chalmers.se/records/fulltext/198580/198580.pdf

## Columns
- `Tin_C`, `Ttarget_C`, `reported_duty_MW`: values as printed in the source tables.
- `abs_deltaT_K`: absolute difference between the two published temperatures.
- `apparent_Cp_flow_MW_per_K_derived`: calculated as reported duty divided by absolute temperature span. This is an apparent heat-capacity flow inferred from the table, not a measured Cp, mass flow, or independently measured enthalpy flow.
- `data_status`: explicitly marks the records as published steady-state table transcriptions.

## Important scope and limitations
1. These are selected unit-level tables, not the complete Preem refinery stream inventory.
2. The source states that the ICR table excludes heat in flue gases leaving the stack and excludes stripper steam as a heat demand. The MHC table includes H-2401 flue-gas heat, with the caveat that it is partly used for combustion-air preheating; stripper steam is not included as a heat demand.
3. Do not combine these rows with the separate 212-stream Swedish refinery case. The reviewed primary sources do not establish that both cases describe the same refinery.
4. The 2013 Preem report explains that some stream data were estimated where flow or physical-property information was missing; the underlying stream-extraction workbook is administered by CIT Industriell Energi and was not located as a public download.
5. The published duties and temperatures do not provide a complete per-stream flow/composition/pressure/property matrix. This transcription alone cannot support independent measured energy-balance closure.
6. Preserve the source's stream descriptions exactly, including the printed label `R-1802 to V-8102`.

## Recommended use
Use these 31 rows as a partial published-data benchmark for PTA and source-reconstruction tests, with the apparent Cp-flow clearly labelled as derived. Do not present them as raw historian data or as an independently validated refinery dataset.

## Citation
Åsblad, A., Andersson, E., Eriksson, K., Franck, P.-Å., Svensson, E. and Harvey, S. (2014). *Pinch analysis at Preem LYR II: Modifications*. Chalmers University of Technology.

## Related Preem Lysekil source
A separate 2015 Chalmers thesis publishes an HCU appendix (19 stream records including split entries, and 32 temperature variables). It is archived separately under `datasets/Preem-HCU-2015/`; do not merge these rows with the 2014 ICR/MHC tables until overlap is mapped.
