# QA report — Polish CDU 2018 five-year fouling evidence

**Review date:** 2026-12-17  
**Source:** Trafczynski et al. (2018), DOI 10.3303/CET1870321  
**Scope:** source-level evidence extraction; no raw historian acquisition.

## 1. Confirmed facts

- Industrial Polish refinery CDU; 220 kg/s crude throughput; REBCO crude is named in the article.
- Three selected pre-heaters: E25, E09 and E05.
- Straight-tube, floating-head shell-and-tube construction; located before the CDU desalter.
- Two operating windows: 2006-08-15–2009-05-07 and 2009-06-10–2011-10-04.
- The selected exchangers were cleaned between the two windows.
- Process data needed by the method include mass flow, temperature, stream composition/properties and exchanger geometry.
- The paper explicitly requires gross-error filtering, time averaging to support steady-state models and data reconciliation before calculating heat-transfer coefficients.
- Fouling resistance is calculated as (R_f=1/U_f-1/U_c), not read from a dedicated fouling sensor.

## 2. Source-reported results preserved

| Exchanger | Window | Evidence |
|---|---|---|
| E25 | P1 | Maximum (R_f=0.00100;m^2K/W) |
| E25 | P2 | Maximum (R_f=0.00075;m^2K/W) |
| E09 | P1 | (R_f) described as approximately 0.0005 and nearly flat |
| E09 | P2 | (R_f) growth begins around the middle of the period; authors associate onset with shell-side shear stress dropping below about 50 kg/(m·s²) |
| E05 | P1 | (R_f) increases to approximately 0.009 m²K/W |
| E05 | P2 | Multiple intervals of (R_f) growth followed by reduction |

Figure-derived visual ranges are separately labelled in `source-evidence.csv`. They are not source raw values.

## 3. Methodological QA

The paper's workflow is physically and computationally layered:
- measured process inputs: mass flow, temperatures, composition/property inputs;
- design inputs: exchanger geometry;
- derived thermal values: (Q), (U_f), (U_c), wall temperatures;
- inferred fouling state: (R_f);
- derived hydraulics: tube/shell velocities and shear stresses.

The paper calculates (U_f) from measured heat load and LMTD, while (U_c) is estimated from tube- and shell-side heat-transfer correlations. Consequently, uncertainty in geometry, fluid properties, correlations, sensor bias, flow distribution and reconciliation propagates into (R_f). (R_f) must not be treated as a directly observed label.

## 4. Integrity checks

- Six base evidence rows: three exchanger tags × two production windows represented.
- Additional source evidence rows are permitted for a specific variable/window; the CSV is an evidence register, not a time-series table.
- All date windows use ISO 8601 dates and retain the inter-period cleaning gap.
- All numeric values have units and evidence classes.
- No missing raw observations have been imputed.
- No synthetic samples or fabricated timestamps have been generated.
- No figure points have been converted into a pseudo-historian series.

## 5. Limitations and open items

1. Raw row-level historian data are not published in the paper.
2. Sampling frequency, source row counts, tag dictionary, time zone, quality flags and sensor calibration are unavailable.
3. Complete geometry and time-varying crude assay/property records are not supplied as a machine-readable archive.
4. The article reports cleaning between windows but does not provide a timestamped work order or exact cleaning scope.
5. The 2018 records are strongly linked to the same Polish CDU network family as the 2011 anchor. Exact date/row overlap with the three-year 2021/2023 all-26 data remains unresolved.
6. The 2018 source does not provide the complete 26-stream/26-exchanger historian table.
7. No explicit open licence for redistribution of the underlying industrial data is established.

## 6. Acceptance status

**ACCEPTED AS SOURCE-ATTRIBUTED INDUSTRIAL FOULING EVIDENCE.**  
**NOT ACCEPTED AS RAW HISTORIAN DATA, A COMPLETE 26-EXCHANGER EXPORT, OR INDEPENDENT RAW-DATA VALIDATION.**

The evidence is useful for literature-grounded interpretation and method design. Quantitative model training/validation requires authorized source data and independent timestamped observations.


## 7. Cross-publication source-lineage audit (added 2026-12-17)

A primary-source cross-check supports treating the 2018 case as part of the Polish 26-exchanger CDU network family, rather than as an independent refinery:

- Markowski and Trafczynski (2011), Warsaw University of Technology repository record WUT291647, describes a 220 kg/s crude-distillation installation with 26 shell-and-tube floating-head exchangers. Its network diagram includes E-25, E-05 and E-09, matching the three 2018 selected tags. Source: https://repo.pw.edu.pl/info/article/WUT291647/ and https://repo.pw.edu.pl/docstore/download/WUT291646/PDT2011_Markowski_Trafczynski.pdf.
- The 2018 article independently reports a 220 kg/s REBCO CDU and the same E25/E09/E05 selected exchanger tags.
- Trafczynski et al. (2021), DOI 10.1016/j.applthermaleng.2020.116103, describes a 220 kg/s CDU with 26 shell-and-tube exchangers and three years of historical measurement data.
- Trafczynski et al. (2023), DOI 10.1016/j.rser.2022.113072, describes a 220 kg/s, 26-exchanger network and three-year operating-record basis for cleaning-schedule optimization.

**Decision:** high-confidence common network-family linkage is supported by throughput, equipment count/type and matching exchanger tags. However, the exact timestamp/row overlap between the 2018 two-campaign selected-exchanger evidence and the later three-year all-26 data remains unverified. Keep all publications as related evidence layers; do not sum them as independent refinery cases or concatenate their data.

## 8. Data sufficiency and model-readiness decision

- Source evidence rows: 11; selected assets: 3; operating campaigns: 2; continuous raw observations: 0 in this repository extract.
- The paper states that fouling resistance is derived from dirty and clean overall heat-transfer coefficients. Required process inputs include mass flow, temperatures, composition/property inputs and exchanger geometry. The source also requires gross-error filtering, time averaging and reconciliation before steady-state calculations.
- Consequently, the current evidence register cannot independently reproduce heat duty, dirty/clean U, fouling resistance, or exchanger/system energy balances. Published/figure-derived Rf trends are not direct sensor labels.
- The paper's association between E09 shell-side shear stress falling below approximately 50 kg m^-1 s^-2 and fouling-resistance growth is a source interpretation, not causal identification. Treat it as a hypothesis for future validation.
- The 2011 network paper describes simplifying assumptions including negligible pressure drop and heat loss and no phase change. These assumptions are source-model choices, not validated universal properties of this refinery dataset.

**Final acceptance:** source-attributed industrial fouling evidence only; not raw Historian, not an all-26 exchanger export, not a fully reproducible heat-balance dataset, and not independent temporal validation data.
