# Zawia Oil Refinery – catalytic naphtha reforming unit (2026)

## Primary source
Eltnay et al. (2026), “Heat Exchanger Network Retrofit for Energy Savings in a Catalytic Reforming Naphtha Unit at Zawia Oil Refinery Using Pinch Technology,” *Journal of Technology Research*, 4, 24–33. DOI: https://doi.org/10.26629/jtr.2026.03.
- Article PDF: https://jtr.cit.edu.ly/ojs/index.php/jtr/en/article/download/74/130
- Source stream table: Table 1, printed p.28 (Journal of Technology Research pagination).
- CC BY-NC 4.0; see LICENSE-AND-ATTRIBUTION.txt.

## Industrial provenance and scope
The paper states that actual operational data from the Zawia Oil Refinery catalytic naphtha reforming unit were used. Hot, cold and utility streams were identified from refinery process-flow diagrams; thermal values were extracted from PFDs and plant operational records. The authors report three hot and four cold streams. This is a valuable operating-data refinery case study, but it is a compact seven-stream targeting case, not a full-site refinery dataset or a raw historian export.

## Archived files
- `processed/streams.csv`: exact Table 1 transcription. The original signed hot-stream heat loads are preserved, with separate positive heat-duty magnitudes for computation.
- `validation/energy-balance-check.csv`: independent check of `Q ≈ CP × |Tsource − Ttarget|`.
- `processed/case-results.csv`: before/after network utility, area and economic results from Table 2 and Sections 3.1–3.2.

## Published process data
| Stream | Type | Supply °C | Target °C | CP kW/K | Source heat load kW |
|---|---|---:|---:|---:|---:|
| H1 V-12 OVHD | Hot | 136 | 55 | 7.9636 | -645.003 |
| H2 Stap to storage | Hot | 200 | 60 | 19.9592 | -2794.29 |
| H3 Feed to V-9 | Hot | 300 | 60 | 19.4621 | -4670.9 |
| C1 Feed to compressor | Cold | 34 | 58 | 10.6211 | 254.906 |
| C2 Feed to V-12 | Cold | 34 | 180 | 5.518 | 805.628 |
| C3 Feed to reboiler | Cold | 200 | 345 | 40.7565 | 5909.68 |
| C4 Water | Cold | 20 | 95 | 22.097 | 1657.28 |

All seven process-stream heat duties agree with the reported heat-capacity flow and temperature change to within source rounding. The largest relative discrepancy is 0.00753% (H1).

## Reported energy targets and retrofit results
At ΔTmin = 25°C, the paper reports a pinch temperature of 212.5°C, hot utility target 4450.09 kW and cold utility target 3932.73 kW. Manual area calculation is 1738.04 m²; HINT reports 1623.59 m² (7.04% difference).

Table 2 reports:
- Total utility: 16,736.877 → 8,382.82 kW.
- Hot utility: 8,627.494 → 4,450.09 kW.
- Cold utility: 8,109.383 → 3,932.73 kW.
- Area: 2,730 → 1,738.036 m².
- Total annual cost: $1,278,247.981 → $673,438.414 per year.

**Equipment-count interpretation:** the prose describes eight total network units, including one heater and three coolers. Table 2 separately lists four process heat exchangers, one heater and three coolers; 4+1+3=8. The broad prose wording ('eight heat exchangers') is imprecise because utilities are separately itemized in Table 2, but the arithmetic count reconciles. Do not report this as an unresolved numerical contradiction.

## Use in this project
This dataset is particularly useful as a refinery-specific test case with directly reported CP values, source/target temperatures, duty, pinch temperature, utility targets, area and economics. It can support algorithm reproduction and case-study comparison. It does not by itself establish generalization across refinery configurations.

## Attribution
Cite Eltnay et al. (2026), DOI 10.26629/jtr.2026.03. Do not remove the source attribution or imply that the measurements were collected by this repository's authors.
