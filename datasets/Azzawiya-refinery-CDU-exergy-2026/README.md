# Azzawiya Oil Refining Company – CDU crude preheat train and exergy analysis (2026)

## Primary source
Shuhaimi Mahadzir and Mohamed A. Ali Maghtuf (2026), “Exergy-Based Rematching of a Crude Preheat-Train Heat Exchanger Network: An Industrial Refinery Case Study,” *Platform: A Journal of Engineering*, 10(2), Article 2, pp.12–21.
- DOI: https://doi.org/10.61762/pajevol10iss2art002
- Publisher landing page: https://journal.utp.edu.my/paje/vol10/iss2/2/
- Full-text copy inspected: https://www.academia.edu/172255751/EXERGY_BASED_REMATCHING_OF_A_CRUDE_PREHEAT_TRAIN_HEAT_EXCHANGER_NETWORK_AN_INDUSTRIAL_REFINERY_CASE_STUDY
- Published 30 June 2026.
- Article states Creative Commons Attribution 4.0 International (CC BY 4.0).

## Industrial provenance
The case is a real crude distillation unit at Azzawiya Oil Refining Company (ARC), Libya. One of the authors is affiliated with ARC's Technical Department and collected/analysed the industrial operating data. The CDU processes approximately 312,500 kg/h of mixed crude; crude is heated from 15°C to 223°C in the preheat train, then to 330°C in the fired heater. The base HEN contains six process-to-process exchangers.

## Archived data
- `processed/exchanger-streams.csv`: six matches from Table 1, including hot-stream name, crude-side and hot-side temperature intervals, crude heat-capacity flow, and per-exchanger heat duty/CP fields.
- `processed/scenario-performance.csv`: integrated HEN/fired-heater performance for base, S1 and S2 from Table 5.
- `processed/exergy-destruction-by-exchanger.csv`: exchanger-level exergy destruction across three cases from Table 4.
- `validation/stream-heat-balance.csv`: consistency check of the total crude-side sensible heat.
- `DATA-DERIVATION.txt`: documents which fields are reported and which are derived.

## Stream and duty interpretation
The article reports crude-side intervals and hot-stream intervals in Table 1. It reports crude heat-capacity flow as approximately 215.49 kW/K and total HEN heat recovery as 44.823 MW. Individual exchanger duties are derived here from the crude-side CP and temperature rise, (Q_i=215.49,(T_{c,out}-T_{c,in})). The source's extracted text explicitly shows some of the per-match heat duties (E-3 = 3.017 MW and E-4 = 7.327 MW), which agree with the derived values. The six derived duties sum to 44.82192 MW, within 0.0011 MW of the article's rounded 44.823 MW total.

The hot-side heat-capacity flowrates in the CSV are also derived from each duty divided by the hot-side temperature drop. They are **not directly reported** as individual CP values in Table 1 and must remain labelled derived. No exchanger area, U-value, pressure drop or fouling factor is reported for the six E-1–E-6 matches in the retrieved table.

## Exergy and scenario data
The source reports base heat recovery 44.823 MW and HEN exergy destruction 5.154 MW. The dominant exchanger is E-1 (TPA/crude) at 2.774 MW, or 53.8% of HEN destruction. E-4 (BPA/crude) contributes 0.802 MW and E-6 (residue/crude) 0.641 MW; together the three are over 80%.

- S1 keeps the crude heater inlet at 223°C. It reduces HEN exergy destruction to 4.987 MW but does not reduce fired-heater duty (23.10 MW).
- S2 rematches the E-4/E-5 service region with no added exchangers or utilities. HEN destruction rises to 5.201 MW, but heater duty falls to 22.09 MW; total system exergy destruction falls from 24.980 to 24.147 MW and system exergy efficiency rises from 44.98% to 45.82%.
- Furnace thermal efficiency is 0.76; fuel-gas LHV is 11,850 kcal/kg; environmental reference temperature is 298.15 K.

## Validation and limitations
The total crude heat-capacity flow calculation gives (215.49	imes(223-15)=44.822 MW), consistent with the paper's 44.823 MW rounded HEN recovery. The individually derived match duties sum to 44.82192 MW. This is a consistency check based on the article's rounded CP, not an independent validation of six separate hot-side measurements.

The paper assumes constant heat-capacity flowrates, negligible heat losses and negligible pressure-drop effects. It explicitly identifies future need for exchanger-area verification, hydraulic/pressure-drop analysis, fouling effects, furnace control, economics and crude-blend variability. These are possible gaps for a new paper, but do not claim the 2026 case already contains these data.

## Use in this project
This is a valuable real-refinery CDU case for rematching and integrated HEN/fired-heater exergy analysis. It is not a full historian export and does not provide complete raw time series, exchanger areas, U-values, fouling histories or detailed stream compositions. It should be used as an industrial validation/case study, with derived per-exchanger CP columns identified as calculated.

## Citation and licence
Cite Mahadzir and Maghtuf (2026), DOI 10.61762/pajevol10iss2art002. The article states CC BY 4.0. Preserve author attribution and source DOI for all redistributed transcriptions.
