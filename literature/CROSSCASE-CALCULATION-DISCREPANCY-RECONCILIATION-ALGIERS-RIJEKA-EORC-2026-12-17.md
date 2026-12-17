# Cross-case calculation discrepancy reconciliation — Algiers, Rijeka and EORC

**Date:** 2026-12-17  
**Repository:** Japharzadeh/Refinery-heat-integration  
**Scope:** Recalculate arithmetic and dimensional checks that can be independently evaluated from published numerical summaries already archived in the repository.  
**Important boundary:** This is not a raw-Historian reconstruction. No missing process rows, Cp values, timestamps, tags, or measured values have been fabricated.

## 1. Executive disposition

| Case | Reconciled | Still unresolved | What is actually established |
|---|---|---|---|
| Algiers E101 CBA 2019 | Reciprocal-U dimensional basis; arithmetic comparison of flow-range ratios | Native flow units/tags and incompatible reported ranges | A single common conversion factor cannot reconcile the two papers |
| Rijeka 2025 | Table-derived percentages and count coverage | XGB narrative-vs-table differences; omitted histogram residuals | Two published narrative percentages conflict with their own displayed bins |
| EORC E155AB | Approximate endpoint duty decline and pressure-drop increase | Pointwise duty/ΔP curve reproduction and uncertainty | Published approximate endpoints are arithmetically consistent with a 66.7–70.0% duty decline and a 2.65-fold ΔP rise |

Detailed arithmetic is in the companion CSV:
`CROSSCASE-CALCULATION-DISCREPANCY-RECONCILIATION-ALGIERS-RIJEKA-EORC-2026-12-17.csv`.

## 2. Algiers E101 CBA — flow basis and reciprocal-U unit audit

### 2.1 Flow-range comparison

The Eng 2025 and SAGE 2025 publications report the following ranges for the nominally same 2019 E101 CBA campaign:

| Flow | Eng 2025 | SAGE 2025 | Eng/SAGE lower bound | Eng/SAGE upper bound |
|---|---:|---:|---:|---:|
| Crude oil | 111.6–439.2 kg/s | 23.50–92.72 kg/s | 4.74894 | 4.73684 |
| Head reflux | 127.73–499 kg/s | 23.22–91.42 kg/s | 5.50086 | 5.45832 |

The crude ratios are internally close to one another (about 4.74), but the head-reflux ratios are about 5.48. Therefore, a single unit-conversion factor cannot reconcile both streams. Even within each stream, lower- and upper-bound ratios are not exactly equal, so a pure scale conversion is not proven.

**Disposition:** unresolved source-basis discrepancy. Keep the two papers' values separately attributed. Do not rescale either dataset, average the ranges, or merge their flow fields. Required evidence: original tag names, native engineering units, transmitter scale factors, data-subset definition, and confirmation of whether reported values are mass flow, volumetric flow converted using density, or another basis.

### 2.2 Reciprocal-U dimensional check

The SAGE paper reports (U) in kW/(m²·°C) and calculates fouling resistance using:

[
R_f = rac{1}{U_s} - rac{1}{U_p}
]

On the stated U basis, reciprocal U has units m²·°C/kW. The article labels its fouling-resistance distribution/target in m²·°C/W. Those units differ by a factor of 1,000:

[
1;rac{m^2,°C}{kW}=1000;rac{m^2,°C}{W}
]

This is a dimensional conversion, not authorization to multiply the article's target values by 1,000. The article's numerical target and printed units are retained as published until the authors confirm whether U was actually used in W/(m²·°C), whether a conversion was applied, and which scale was used for model training.

**Disposition:** unit-label/basis conflict identified; numerical target remains unresolved. Do not silently relabel or rescale the target.

### 2.3 Boundary limitation

The same article family contains an E101/E102 narrative ambiguity and the 2019 campaign appears in two 2025 publications. These are not solved by arithmetic. The two publications remain one likely overlapping campaign, not two independent datasets. Full reconciliation requires tag-to-equipment mapping and author-confirmed provenance.

## 3. Rijeka 2025 — exact table arithmetic

The following calculations use the counts and denominators already transcribed from the publisher tables.

### 3.1 XGB cold-side Table 9

[
4924/5000	imes100=98.48%
]

The narrative reports 95.1% within ±0.3 K. The table-derived value exceeds the narrative by **3.38 percentage points**.

**Disposition:** unresolved publication-internal discrepancy. Do not choose one as corrected ground truth. Report both the table-derived 98.48% and the narrative 95.1% with the discrepancy.

### 3.2 XGB hot-side Table 10

[
4495/5000	imes100=89.90%
]

The narrative reports 83.6% within ±1 K. The table-derived value exceeds the narrative by **6.30 percentage points**.

The displayed histogram bins sum to 4,834, leaving:

[
5000-4834=166
]

or **3.32%** of the reference count unrepresented in the displayed bins.

**Disposition:** unresolved. The 89.90% is a calculation from the displayed central count and stated 5,000 denominator; it is not a corrected model score. The 166 unrepresented residuals must be explained by the authors or underlying residual file.

### 3.3 LSTM hot-side Table 8

[
4533/4989	imes100=90.8599%approx90.9%
]

This reproduces the narrative value after rounding. However, the displayed bins sum to 4,875, leaving **114** residuals unrepresented (2.284% of 4,989).

**Disposition:** central percentage reconciled; full histogram coverage remains open.

### 3.4 LSTM cold-side Table 6

[
4759/4989	imes100=95.3903%
]

This supports the narrative statement “more than 95% within ±0.3 K.” The count and percentage are arithmetically consistent.

### 3.5 Interpretation

These are table arithmetic checks, not a model rerun. The 61,170-row underlying process dataset and model residual arrays are not available in the repository. No independent prediction metrics, confidence intervals, or new residual distributions have been generated.

## 4. EORC E155AB — endpoint thermohydraulic arithmetic

The published study describes an approximate tube-side duty decline from 30 MW after the first shutdown to about 9–10 MW after around 700 days.

For the 10 MW endpoint:

[
rac{30-10}{30}	imes100=66.67%
]

For the 9 MW endpoint:

[
rac{30-9}{30}	imes100=70.00%
]

Thus the published “about 70%” decline is consistent with the lower end (9 MW) of the stated final range. If the endpoint is 10 MW, the decline is 66.67%. The defensible result is therefore an approximate **66.7–70.0%** decline, not a single exact percentage.

The reported tube-side pressure-drop endpoints are approximately 1.7 bar and nearly 4.5 bar:

[
Delta P_{mathrm{rise}}=4.5-1.7=2.8;bar
]

[
rac{4.5-1.7}{1.7}	imes100=164.71%
]

[
4.5/1.7=2.647
]

The endpoints therefore imply an increase of approximately **2.8 bar**, **164.7%**, or **2.65-fold**.

**Disposition:** endpoint arithmetic reconciled at the precision of the published approximate values. This does not reproduce the 1,256-day time series, establish the exact day of maximum ΔP, or validate the pressure-drop curve. The paper's approximately 9% gross-error removal, intermittent shell-side temperature interpolation, and heat-balance reconciliation must remain distinct processing stages. No inferred deposit thickness or conductivity is reclassified as measured.

## 5. Cross-case implications and controls

1. **Algiers:** exclude cross-publication pooling of flow variables until tag and unit basis are confirmed. Keep the reported Rf target scale unresolved.
2. **Rijeka:** cite the table-derived and narrative values side-by-side; request the underlying residual arrays and the denominator definitions. Do not train or validate against a reconstructed histogram.
3. **EORC:** use the endpoint interval only for a published-summary benchmark. Do not digitize the curves into pseudo-Historian rows or claim time-resolved reproduction.
4. For all cases, retain source values and recalculated values in separate fields. Every transformation must be reversible and source-attributed.
5. None of these checks supplies an independent cross-refinery raw-data validation set.

## 6. Sources

- Algiers E101 CBA, Eng 2025, DOI: https://doi.org/10.3390/eng6050085
- Algiers E101 CBA, SAGE 2025, DOI: https://doi.org/10.1177/16878132251344071
- Rijeka 2025, Sensors 25(16), 4936, DOI: https://doi.org/10.3390/s25164936
- EORC E155AB, Díaz-Bejarano et al. (2017), Applied Energy, DOI: https://doi.org/10.1016/j.apenergy.2017.10.018

## 7. Acceptance

**PARTIALLY RECONCILED.** The calculations that can be recomputed from published summary values have been recomputed and recorded. Algiers flow-basis and Rf-scale discrepancies, Rijeka XGB table/narrative conflicts and omitted histogram residuals, and EORC pointwise time-series reproduction remain open pending primary row-level data or author clarification.

No raw historian data were acquired. No process rows were synthesized. No CI success is claimed by this report.
