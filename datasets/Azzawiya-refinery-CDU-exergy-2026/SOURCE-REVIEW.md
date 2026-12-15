# Azzawiya Oil Refining Company — CDU preheat-train exergy case (2026)
 
**Review date:** 2026-12-16  
**Dataset ID:** `AZZAWIYA-CDU-EXERGY-2026`  
**Classification:** real industrial refinery case study; published steady-state/design operating data; a mixture of source-reported results and transparently derived exchanger quantities.  
**Disposition:** accepted for industrial HEN/exergy case-study comparison and method-level reproduction with explicit source precision limits; not a raw historian/time-series dataset.

## 1. Primary source and provenance

Mahadzir, Shuhaimi and Maghtuf, Mohamed A Ali (2026), “Exergy-Based Rematching of a Crude Preheat-Train Heat Exchanger Network: An Industrial Refinery Case Study,” *Platform: A Journal of Engineering*, Volume 10, Issue 2, Article 2, pp. 12–21.
- DOI: https://doi.org/10.61762/pajevol10iss2art002
- Publisher landing page: https://journal.utp.edu.my/paje/vol10/iss2/2/
- Searchable full-text copy reviewed: https://www.academia.edu/172255751/EXERGY_BASED_REMATCHING_OF_A_CRUDE_PREHEAT_TRAIN_HEAT_EXCHANGER_NETWORK_AN_INDUSTRIAL_REFINERY_CASE_STUDY
- Published: 30 June 2026.
- Authors: Shuhaimi Mahadzir (Universiti Teknologi PETRONAS) and Mohamed A Ali Maghtuf (Technical Department, Azzawiya Oil Refining Company, ARC, Libya).

The article states that the selected CDU at ARC processes approximately 312,500 kg/h of mixed crude. The crude is heated from 15°C to about 223°C in the HEN, then to about 330°C by the fired heater. The base HEN contains six process-to-process exchangers. The article states that the operating dataset was checked using steady-state heat balances before component-level physical-exergy calculations.

This is an industrial case based on refinery operating/design information. The article does not publish the raw Historian export, full sensor histories, complete stream flow/composition table, exchanger areas, U-values, pressure drops or fouling histories.

## 2. Source fields and provenance classes

### Directly reported or source-preserved
- Crude throughput: approximately 312,500 kg/h.
- Base-case crude HEN interval: 15→223°C.
- Approximate fired-heater outlet/column feed: 330°C.
- Base HEN heat recovery: 44.823 MW.
- Crude heat-capacity flow used by the paper: 215.49 kW/K. The paper says this was obtained from the steady-state plant heat balance using total heat recovery and the crude temperature interval; it is therefore a balance-derived case parameter rather than an independent measurement.
- Table 1 hot stream assignments and hot-/cold-side temperature intervals for E-1 through E-6.
- E-3 duty (3.017 MW) and E-4 duty (7.327 MW) are visible in the searchable Table 1 text and are separately retained in the CSV as source-reported values.
- Table 4 exchanger-level exergy destruction for Base, S1 and S2.
- Table 5 integrated HEN/heater scenario performance.
- Reference temperature T0 = 298.15 K, fuel LHV = 11,850 kcal/kg and furnace thermal efficiency = 0.76.

### Derived, not measured
- Per-exchanger Q values in `processed/exchanger-streams.csv` are recalculated as (Q_i=CP_{crude}(T_{c,out}-T_{c,in})). The six calculated duties sum to 44.82192 MW.
- Individual hot-side heat-capacity flowrates are calculated from (CP_{hot,i}=Q_i/(T_{hot,in}-T_{hot,out})). These values are not separately reported as independent hot-side measurements.
- Exchanger-level exergy destruction is recalculated independently in `validation/exergy-destruction-recalculation.csv` from the paper's constant-mCp physical-exergy equation and compared with Table 4. The recalculation uses the rounded published temperatures and derived CP values; it is not raw meter validation.

The four source duties not separately readable in the text extraction are deliberately left as derived quantities. No missing stream duties are guessed or imputed.

## 3. Base-case exchanger data

The six hot services are TPA, Residue (1A), LGO, BPA, HGO and Residue (1). The crude stream is the cold side in all six matches. The archived intervals are:

| Exchanger | Hot service | Crude interval (°C) | Hot interval (°C) |
|---|---|---:|---:|
| E-1 | Top pump-around (TPA) | 15→90 | 177→78 |
| E-2 | Residue (1A) | 90→116 | 188→114 |
| E-3 | Light gas oil (LGO) | 116→130 | 215→130 |
| E-4 | Bottom pump-around (BPA) | 130→164 | 265→184 |
| E-5 | Heavy gas oil (HGO) | 164→176 | 277→178 |
| E-6 | Residue (1) | 176→223 | 321→188 |

The published base HEN recovers 44.823 MW. Recalculation with the paper's rounded crude CP (215.49 kW/K) and each crude-side interval gives 44.82192 MW, a 0.00108 MW (0.00241%) difference from the published total. The source CP is itself calculated from the overall heat balance, so this is a consistency check rather than an independent plant energy-balance validation.

## 4. Exergy formulation and independent recalculation

The paper uses the constant-heat-capacity physical-exergy relation:

[
Delta dot E_x = dot m C_pleft[(T_2-T_1)-T_0lnleft(rac{T_2}{T_1}ight)ight]
]

Temperatures are in kelvin. For each adiabatic exchanger without shaft work:

[
dot E_{D,HX} = dot E_{x,mathrm{lost,hot}}-dot E_{x,mathrm{gained,crude}}
]

The recalculation in this repository uses:
- crude CP = 215.49 kW/K;
- hot-side CP derived from calculated Q and the hot-side temperature drop;
- T0 = 298.15 K;
- source hot-/cold-side inlet/outlet temperatures.

The recalculated HEN destruction is 5.15297 MW versus 5.154 MW in Table 4. Five individual matches differ from the printed Table 4 values by no more than 0.001 MW. E-2 differs by about −0.001697 MW (−0.342% relative to the published E-2 value). This small residual is retained as a review item because the exact unrounded stream CP and original calculation workbook are not public. The printed source values are not overwritten.

## 5. Source-reported scenario results

| Metric | Base | S1 | S2 |
|---|---:|---:|---:|
| HEN exergy destruction (MW) | 5.154 | 4.987 | 5.201 |
| HEN exergy efficiency (%) | 66 | 67 | 66 |
| Fired-heater duty (MW) | 23.10 | 23.10 | 22.09 |
| Heater exergy destruction (MW) | 19.800 | 19.800 | 18.946 |
| Total system exergy destruction (MW) | 24.980 | 24.820 | 24.147 |
| Overall system exergy efficiency (%) | 44.98 | 45.14 | 45.82 |

S1 holds the heater inlet at 223°C and reduces HEN destruction by 0.167 MW, but does not reduce heater duty. S2 rematches the E-4/E-5 service region, permits heater-inlet temperature to respond, and reduces heater duty by 1.01 MW. S2 therefore has a higher HEN destruction than the base case by 0.047 MW, while the article reports a lower total system destruction and higher integrated system efficiency.

### Internal arithmetic mismatch in the source's Table 5

The source-reported Table 5 system total does not equal the sum of its listed HEN and fired-heater component destructions for Base and S1:

| Scenario | HEN + heater (MW) | Reported system total (MW) | Difference (MW) |
|---|---:|---:|---:|
| Base | 24.954 | 24.980 | +0.026 |
| S1 | 24.787 | 24.820 | +0.033 |
| S2 | 24.147 | 24.147 | 0.000 |

The article does not explain the Base/S1 residuals. The repository records them as unresolved source-internal arithmetic differences; it preserves the source's Table 5 totals and does not replace them with recalculated sums. The Table 4 exchanger rows, by contrast, sum exactly to their reported HEN totals in all three scenarios.

## 6. Exergy-destruction concentration

In the base HEN:
- E-1 contributes 2.774 MW, or about 53.86% of the HEN destruction.
- E-1, E-4 and E-6 together contribute 4.217 MW, or about 81.82%.

These are source-reported Table 4 values with percentages recalculated here. They are useful for screening where exergy destruction is concentrated; they are not proof that these exchangers have the greatest fouling resistance, pressure-drop penalty or retrofit economics. The source explicitly identifies the need for future area verification, hydraulic checks and fouling analysis.

## 7. Relationship to other Zawiya/Azzawiya cases in this repository

- `datasets/Zawiya-refinery-CDU-2022-Rahouma/` contains a separate nine-stream published CDU stream-table version (six hot, three cold) for the Zawia Oil Refining Plant. The facility naming may overlap with ARC/Azzawiya, but the reviewed sources do not establish that the 2022 stream data and the 2026 six-exchanger exergy case are the same CDU or same operating campaign. Keep both records separate; do not merge stream rows or count them as independently verified refinery sites without an author/owner crosswalk.
- `datasets/Zawia-refinery-2026/` is a catalytic naphtha reforming unit, not this CDU preheat train. It is a different process unit and must remain separate.
- Azzawiya/Zawiya spelling variants alone are not sufficient proof of asset identity.

## 8. Source extraction and QA limitations

The publisher landing page and searchable full-text rendering were reviewed. The publisher PDF's direct content endpoint did not load through the available retrieval path, so this pass did not include a PDF page-image screenshot or a second-person visual transcription of every Table 1 cell. Source locations, DOI, tables and equations are recorded, and the script checks the preserved transcription and calculations. The source PDF is not mirrored in this folder.

The study is steady-state/design-based. The article assumes constant heat-capacity flowrates, negligible heat loss and negligible pressure-drop effects. It does not contain time-series measurements, fouling resistance, cleaning events, exchanger area, U-values or full crude composition.

## 9. Final disposition

**ACCEPTED FOR INDUSTRIAL CDU HEN/EXERGY CASE-STUDY COMPARISON AND METHOD-LEVEL REPRODUCTION WITH LIMITATIONS.**

Do not label this dataset as raw historian, full-stream property database, fouling time series or independently validated post-retrofit operating performance. Retain the derived-vs-source distinctions and unresolved Table 4/Table 5 residuals in every subsequent analysis.
