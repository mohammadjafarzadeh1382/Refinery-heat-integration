# German refinery thermal cracking unit — E1–E9 industrial fouling data audit (2015)

**Audit date:** 2026-12-17  
**Primary source:** Ishiyama, E. M., Kennedy, J., Pugh, S. J., & Wilson, D. I. (2015). “Fouling Management of Thermal Cracking Units.” *Proceedings of the International Conference on Heat Exchanger Fouling and Cleaning 2015* (peer-reviewed conference paper). PDF: https://heatexchanger-fouling.com/wp-content/uploads/2021/09/06_Ishiyama_Fouling-management_F.pdf

## 1. Executive conclusion

The paper reports a practical industrial fouling analysis in a **German refinery thermal cracking / visbreaker-related process** using monitoring data for nine numbered exchanger positions (E1–E9). The plant provided about **one year of temperature and volumetric-flow measurements**. The analysis uses SmartPM data reconciliation to infer heat-transfer coefficients, wall temperatures, shear stress, duty, effectiveness and fouling resistance on the relevant sides.

The authors use operating history and cleaning marks to compare fouling behavior across E1–E9. The source indicates different mechanisms and side-specific patterns across groups:
- E1–E4: higher-turbulence operation, with shell-side vacuum-residue chemical fouling and tube-side visbreaker-residue particulate fouling considered;
- E5: fouling primarily attributed to the visbreaker-residue side;
- E6–E9: particulate fouling associated with visbreaker residue / tar, with both sides relevant for some exchangers.

The source does not give the raw row count, exact sampling cadence, calendar date boundaries, plant identity or downloadable historian series. A 0–400-day axis in selected plots must not be converted into a precise row count or asserted as exact acquisition duration for every exchanger.

## 2. Plant/process and asset boundary

The publication concerns one anonymized German refinery thermal cracking process and its exchanger train:
- nine exchanger positions, E1–E9;
- vacuum residue (VR), visbreaker residue (VBR) and tar process streams;
- multiple shell/tube-side fouling mechanisms;
- operating temperature and volumetric-flow measurements for approximately one year;
- SmartPM data-reconciliation and simulation framework.

The paper also mentions related crude preheat-train work and the SmartPM technology; however, the existence of other SmartPM/PHT papers does not prove that the cracking-unit E1–E9 data are the same series as a separate preheat train. Keep the E1–E9 thermal-cracking application as its own process evidence family until an asset/time crosswalk is available.

## 3. Measured inputs and derived variables

### 3.1 Measured plant inputs (M)
- stream temperatures;
- volumetric flow rates;
- available plant operating information and crude/residue stream composition data.

The article says temperature and volumetric-flow measurements were imported to SmartPM for a one-year period. It does not provide a complete tag-by-tag signal dictionary, exact units for every historian column, timestamp timezone, cadence or row count.

### 3.2 Reconciled/estimated variables (R)
SmartPM data reconciliation uses process balances and exchanger models to generate/estimate:
- heat-transfer coefficients;
- wall temperatures;
- wall shear stress;
- foulant concentration or process-relevant fouling inputs;
- exchanger heat duty and effectiveness.

These values are model/reconciliation outputs. They must be distinguished from plant sensors.

### 3.3 Derived fouling indicators (D)
- shell-side and tube-side fouling resistance;
- calculated heat-transfer resistance;
- thermal/hydraulic performance evolution;
- cleaning-related drops in plotted fouling-resistance trajectories.

The paper's overall thermal resistance includes shell- and tube-side convective and fouling contributions. It models separate mechanisms using stream composition and process conditions; deposit properties are not directly measured in the paper.

## 4. Fouling mechanisms and cleaning history

The paper describes:
- E1–E4: turbulent flow and a combination of shell-side chemical fouling of vacuum residue and tube-side particulate fouling of VBR;
- E5: only VBR-side fouling is treated as significant in the illustrated analysis;
- E6–E9: laminar/low-velocity behavior and particulate deposition from VBR/tar streams, with multiple exchanger-side fouling contributions;
- cleaning interventions marked by “D” in the time-series plots.

The cleaning marks are visible evidence in the plots, but a full work-order table with exact date, cleaning method, side cleaned, downtime and post-cleaning inspection result is not supplied. Scattered/unstable points around offline and bring-online periods are noted and should not be naively treated as smooth process data.

The authors exclude the first 100 days of E1–E4 profiles from analysis because visbreaker operating data were unstable. This is an important data-selection decision and should remain documented as a source-defined exclusion, not removed from any future raw archive.

## 5. Time coverage and data lineage

| Item | Reported by article | What remains unknown |
|---|---|---|
| Measurement period | One year | Exact start/end calendar dates |
| Plot horizon | Selected figures show approximately 0–400 days | Whether all exchanger series use identical start/end |
| Signals | Temperatures and volumetric flow | Full tag list, units, sample interval |
| Asset scope | E1–E9 | Full exchanger design/geometry and tag crosswalk |
| Cleaning events | Plots show events marked D | Work-order dates, method and side scope |
| Row count | Not given | Exact total / per-exchanger rows |
| Raw data | Not supplied | Original historian export / permission |

## 6. Interpretation constraints

- The data are real industrial measurements, but most physical fouling states are inferred through SmartPM, not direct deposit probes or lab material analysis.
- Do not treat reconstructed (h_i,h_o), surface temperature, shear stress or (R_f) as measured values.
- The one-year period is the source-stated dataset duration; selected plots extending to 400 days do not license a stronger claim about exact per-asset time coverage.
- The first 100 days of E1–E4 profiles are specifically excluded due to unstable operating data; a reproduction should preserve this flag.
- Cleaning marks in the figures are not a complete cleaning log.
- The German thermal-cracking E1–E9 application should not be deduplicated against a separate crude PHT dataset solely because both papers use SmartPM or share authors.

## 7. Acquisition checklist

Request:
- raw one-year historian series for E1–E9;
- exact timestamps, cadence and timezone;
- all temperature and flow tag IDs, units, calibration and quality flags;
- full stream composition/assay data for VR, VBR and tar;
- exchanger geometry and side/stream mapping;
- detailed cleaning work orders and exact “D” event mapping;
- original raw vs reconciled outputs and reconciliation residuals;
- reason and row IDs for the first 100-day E1–E4 exclusion;
- equations and model parameters used to infer fouling resistance, surface temperature and shear stress;
- rights for research use, publication and redistribution.

No author/refinery contact has been made by this audit. No raw German refinery data were downloaded or committed.

## 8. Audit status

**Completed:** one-year temperature/volumetric-flow evidence; E1–E9 asset scope; stream composition/mechanism descriptions; data-reconciliation outputs; side-specific fouling patterns; cleaning markers; first-100-day E1–E4 instability exclusion; missing raw-data metadata.

**Open:** raw export, row counts, exact dates/cadence, asset geometry, full tag dictionary, maintenance work orders and use permissions.
