# Azzawiya Oil Refining Company — CDU crude preheat train and exergy analysis (2026)

**Dataset ID:** `AZZAWIYA-CDU-EXERGY-2026`  
**Classification:** real industrial refinery case study using published steady-state/design operating data.  
**Disposition:** accepted for HEN/exergy case-study comparison and method-level reproduction with the source limitations and audit residuals disclosed. Not a raw historian/time-series dataset.

## Primary source

Shuhaimi Mahadzir and Mohamed A. Ali Maghtuf (2026), “Exergy-Based Rematching of a Crude Preheat-Train Heat Exchanger Network: An Industrial Refinery Case Study,” *Platform: A Journal of Engineering*, 10(2), Article 2, pp. 12–21.
- DOI: https://doi.org/10.61762/pajevol10iss2art002
- Publisher landing page: https://journal.utp.edu.my/paje/vol10/iss2/2/
- Searchable full-text copy reviewed: https://www.academia.edu/172255751/EXERGY_BASED_REMATCHING_OF_A_CRUDE_PREHEAT_TRAIN_HEAT_EXCHANGER_NETWORK_AN_INDUSTRIAL_REFINERY_CASE_STUDY
- Published: 30 June 2026.
- Article licence: CC BY 4.0; see `LICENSE-AND-ATTRIBUTION.txt`.

## Industrial context

The case is a real crude distillation unit at Azzawiya Oil Refining Company (ARC), Libya. The paper describes approximately 312,500 kg/h of mixed crude, heated from 15°C to approximately 223°C through a six-exchanger crude preheat train, then to about 330°C in the fired heater.

The study compares the existing base network with two feasible rematching scenarios:
- S1 keeps the fired-heater inlet at 223°C and focuses on reducing HEN irreversibility.
- S2 rematches the E-4/E-5 service region, permits heater-inlet temperature to respond and evaluates the integrated HEN-and-heater effect.
- Neither scenario adds heat exchangers or external utilities.

This folder records the study's published steady-state data and results. The source Historian export, full sensor time series, complete crude composition, exchanger area, U-values, pressure drops and fouling histories are not published here.

## Files and purpose

| Path | Purpose |
|---|---|
| `processed/exchanger-streams.csv` | Six source-reported stream temperature intervals; crude-side heat duties calculated from rounded crude CP; hot-side CP calculated and labelled derived; explicit E-3/E-4 source duty fields retained where legible |
| `processed/exergy-destruction-by-exchanger.csv` | Source-reported Table 4 exergy destruction for E-1–E-6 and Base/S1/S2 |
| `processed/scenario-performance.csv` | Source-reported Table 5 integrated HEN/heater performance metrics only |
| `processed/case-basis.csv` | Case-level throughput, base-case temperatures, crude mCp, fuel LHV, furnace efficiency and T0; excludes values incorrectly repeated as if constant across scenarios |
| `DATA-DERIVATION.txt` | Provenance, derived-field definitions and extraction limits |
| `validation/stream-heat-balance.csv` | Exact aggregate and E-3/E-4 duty consistency checks |
| `validation/exergy-destruction-recalculation.csv` | Independent constant-mCp physical-exergy recalculation for six matches vs Table 4 |
| `validation/scenario-total-exergy-consistency.csv` | Table 5 component-sum consistency audit |
| `validation/scenario-comparison-audit.csv` | Calculated scenario deltas and exchanger exergy-destruction shares |
| `validate_azzawiya_exergy.py` | Standard-library QA validator |
| `SOURCE-REVIEW.md` | Primary-source and industrial provenance review |
| `RELATED-CASE-CROSSWALK.md` | Anti-duplication check against other Zawiya/Azzawiya folders |
| `QA-REPORT.md` | Complete QA, calculations, source discrepancies and final acceptance |
| `REUSE-AND-LICENCE-REVIEW.md` | CC BY 4.0 reuse and attribution review |
| `LICENSE-AND-ATTRIBUTION.txt` | Citation and licence requirements |

## Base-case thermal data

| HX | Hot service | Crude interval (°C) | Hot interval (°C) |
|---|---|---:|---:|
| E-1 | Top pump-around (TPA) | 15→90 | 177→78 |
| E-2 | Residue (1A) | 90→116 | 188→114 |
| E-3 | Light gas oil (LGO) | 116→130 | 215→130 |
| E-4 | Bottom pump-around (BPA) | 130→164 | 265→184 |
| E-5 | Heavy gas oil (HGO) | 164→176 | 277→178 |
| E-6 | Residue (1) | 176→223 | 321→188 |

The crude heat-capacity flowrate used by the paper is 215.49 kW/K. The paper states it is obtained from the steady-state plant heat balance using total HEN heat recovery and the 15→223°C crude temperature rise. It is not treated as an independent measured sensor variable.

Per-exchanger duties in the main CSV are calculated using (Q_i=CP_{crude}Delta T_{crude,i}). The six calculated duties sum to **44.82192 MW**, compared with the source-reported **44.823 MW** total; the difference is **0.00108 MW (0.00241%)**. E-3 = 3.017 MW and E-4 = 7.327 MW are separately visible in the searchable Table 1 text and match the calculated values at 0.001 MW precision. The other four duties remain marked derived rather than being represented as independently transcribed values.

Individual hot-side heat-capacity flowrates are calculated from each duty divided by the hot-side temperature drop. They are derived fields, not independent source measurements.

## Exergy method

For a constant heat-capacity-flow stream, the article uses:

[
Delta dot E_x=dot m C_p[(T_2-T_1)-T_0ln(T_2/T_1)]
]

with temperatures in kelvin and (T_0=298.15 K). For each adiabatic exchanger without shaft work:

[
dot E_{D,HX}=dot E_{x,mathrm{lost,hot}}-dot E_{x,mathrm{gained,crude}}
]

The repository independently recalculates the six exchanger values from source temperatures, crude mCp and derived hot-side mCp. The calculated total is 5.15297 MW versus Table 4's 5.154 MW. E-2 retains a small residual of −0.001697 MW (−0.342% relative); it is disclosed rather than forced to match.

## Source-reported scenario results

| Metric | Base | S1 | S2 |
|---|---:|---:|---:|
| HEN exergy destruction (MW) | 5.154 | 4.987 | 5.201 |
| HEN exergy efficiency (%) | 66 | 67 | 66 |
| Fired-heater duty (MW) | 23.10 | 23.10 | 22.09 |
| Heater exergy destruction (MW) | 19.800 | 19.800 | 18.946 |
| Total system exergy destruction (MW) | 24.980 | 24.820 | 24.147 |
| Overall system exergy efficiency (%) | 44.98 | 45.14 | 45.82 |

S1 decreases HEN destruction by 0.167 MW but does not reduce fired-heater duty. S2 raises HEN destruction by 0.047 MW, but lowers heater duty by 1.01 MW and raises the reported overall system exergy efficiency by 0.84 percentage points. The integrated HEN/heater result is therefore not ranked solely by HEN exergy destruction.

### Disclosed source arithmetic issue

For Base and S1, Table 5's total system exergy destruction is not equal to the sum of the HEN and fired-heater component entries:
- Base: 5.154 + 19.800 = 24.954 MW, while the article reports 24.980 MW (difference +0.026 MW).
- S1: 4.987 + 19.800 = 24.787 MW, while the article reports 24.820 MW (difference +0.033 MW).
- S2: 5.201 + 18.946 = 24.147 MW, matching the article.

No correction is imposed. All original Table 5 values are preserved and the unresolved differences are included in the QA output.

## Relationship to other refinery cases

`datasets/Zawiya-refinery-CDU-2022-Rahouma/` contains a separate nine-stream 2022 CDU table under the Zawia Oil Refining Plant name. It may belong to the same broader refinery as ARC/Azzawiya, but the reviewed sources do not confirm the same CDU asset or operating campaign. Keep both records separate and do not count them as independently confirmed refinery sites until an asset/unit/date crosswalk is obtained.

`datasets/Zawia-refinery-2026/` covers a catalytic naphtha reforming unit and is a different process unit; it must not be merged into this CDU dataset.

## QA and CI

Dedicated workflow: `.github/workflows/validate-azzawiya-exergy.yml`  
Successful run: [49675694865](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49675070984)  
Tested commit: `564c839257f184d5a18abab0745d402583e0251b`; archived log artifact: `16944295645`.

The validator checks source schemas, six exchanger rows, heat-duty and hot-side CP derivation, E-3/E-4 source-value comparisons, physical exergy recalculation, Table 4 row sums, Table 5 consistency residuals, case-basis provenance and scenario deltas.

## Restrictions and limitations

- CC BY 4.0 attribution is required; see `LICENSE-AND-ATTRIBUTION.txt`.
- Publisher PDF binary is not mirrored in this folder; the PDF content endpoint was unavailable in the current retrieval path. Source metadata and searchable full-text are retained as the reviewed basis.
- No raw Historian time series, pressure-drop measurements, fouling resistance, cleaning history, exchanger areas or U-values.
- The model assumes constant CP, negligible heat loss and negligible pressure-drop effects.
- The source PDF's Table 1 was not independently page-image re-transcribed during this pass; all source-extraction limits are recorded in `SOURCE-REVIEW.md`.

**Use in this project:** industrial CDU HEN/exergy case-study comparison and method-level reproduction with the above limitations. Do not call it raw historian, a fouling time series or independently verified post-retrofit field performance.
