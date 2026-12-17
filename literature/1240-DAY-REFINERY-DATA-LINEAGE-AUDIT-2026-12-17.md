# 1,240-day refinery preheat-train measurements — source-lineage audit

**Audit date:** 2026-12-17  
**Question:** Is the frequently referenced 1,240-day refinery fouling series an acquired, reusable raw dataset, or a published description of industrial measurements used in model studies?

## 1. Confirmed public evidence

### Primary accessible record

Lozano Santamaria, F. & Macchietto, S. (2020). *Stability of Optimal Closed-Loop Cleaning Scheduling and Control with Application to Heat Exchanger Networks under Fouling*. Processes 8(12), 1623. DOI: https://doi.org/10.3390/pr8121623

The industrial case-study description explicitly reports:
- five heat exchangers in the network, four of which are double-shell units, represented as nine exchanger shells;
- a hot-end section of a real refinery preheat train;
- measured plant flow rates and stream temperatures as daily averages over 1,240 days;
- crude and recycle-stream inlet conditions used to characterize plant variability;
- a closed-loop cleaning and flow-distribution optimization study over the same 1,240-day horizon.

The paper's figure plots actual inlet-flow and temperature histories over approximately 1,240 days. Its Appendix A provides exchanger geometry and model/cleaning parameters, including deposition and removal constants, activation energies, cleaning duration and costs.

### Underlying model lineage

The 2020 article states that its industrial case is based on the network and operating conditions in:
- Coletti, F. (2010), *Multi-scale Modelling of Refinery Pre-Heat Trains Undergoing Fouling for Improved Energy Efficiency*, PhD thesis, Imperial College London. DOI: https://doi.org/10.25560/10952.
- Lanchas-Fuentes, L., Diaz-Bejarano, E., Coletti, F. & Macchietto, S. (2016), *Management of cleaning types and schedules in refinery heat exchangers*, HEFAT 2016 conference paper.

The 2010 thesis publicly documents validation of exchanger models against plant data from four units in two refineries, with outlet-temperature predictions over 4–16 months. The thesis is openly accessible under CC BY-ND, but this licence applies to the thesis document; it does not establish that confidential underlying refinery historian exports are openly licensed or included as downloadable data.

The 2020 paper also cites the earlier online integration study:
- Lozano Santamaria, F. & Macchietto, S. (2020 issue; online 2019), *Online Integration of Optimal Cleaning Scheduling and Control of Heat Exchanger Networks under Fouling*, Industrial & Engineering Chemistry Research 59, 2471–2490. DOI: https://doi.org/10.1021/acs.iecr.9b04531.

A related dynamic-model assessment is:
- Lozano Santamaria, F., Coletti, F. & Macchietto, S. (2022 issue; online 2021), *Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling*, Heat Transfer Engineering 43(15–16), 1349–1364. DOI: https://doi.org/10.1080/01457632.2021.1963537.

This later assessment also describes daily-average flow and temperature measurements over 1,240 days. It uses a five-exchanger network with four double shells (nine shell-level model units) and evaluates the model using actual plant data.

## 2. Data access determination

| Question | Audit result |
|---|---|
| Does a real refinery data record exist? | Yes. Multiple peer-reviewed model studies explicitly describe measured plant flow and temperature data. |
| Is the time coverage stated? | Yes: 1,240 daily averages (approximately 3.4 years). |
| Are the measurement types stated? | Yes: flow rates and stream temperatures; the 2020 paper's figure describes five inlet streams (crude and recycle streams). |
| Is a network boundary described? | Yes: five exchanger units, four double-shell units, modeled as nine shells, in the hot end of a refinery preheat train. |
| Are equipment and model parameters available? | Partly. The 2020 article's Appendix A provides exchanger geometry, fouling/ageing parameters and cleaning/cost specifications. |
| Is the complete raw 1,240-row historian CSV publicly downloadable from these papers? | Not identified in the publisher/repository records inspected. The papers publish plots, descriptions and model parameters, not a confirmed raw historian file. |
| Is the refinery identity confirmed in the accessible records? | No. The accessible descriptions call it a real/industrial refinery preheat train but do not disclose the refinery name. |
| Is independent redistribution permission established? | No. No data-use licence for the underlying plant historian export was located. |

## 3. Critical interpretation

The 1,240-day series should no longer be described simply as an unverified or nonexistent dataset. Its existence as a published industrial measurement history is confirmed.

However, it must be classified as:

**Published industrial measurement evidence — raw file not acquired / redistribution permission not established.**

Do not:
- claim the complete 1,240-row source data have been acquired;
- reconstruct a full-resolution dataset from plotted figures and call it raw data;
- treat model-generated deposition constants or simulated fouling trajectories as measured historian channels;
- infer exchanger-level measurements that the paper does not disclose;
- assume that the openly available thesis or article grants redistribution rights to confidential plant data.

A digitized copy of a plotted curve, if later produced, must be stored as a separate figure-derived approximation with digitization method, axis calibration, uncertainty and source figure reference. It must never overwrite or replace the source-data status.

## 4. Recommended acquisition path

1. Request the 1,240 daily records, tag dictionary, units, timestamps and missingness/quality flags from the corresponding author(s) of the 2019/2020/2022 studies.
2. Request the refinery identity only if disclosure is permitted; otherwise retain an anonymized asset/site identifier.
3. Request cleaning-event dates, shell-level maintenance scope, cleaning method and post-cleaning measurements.
4. Ask whether the 1,240-day measurements are identical across the three papers or whether later papers use revised/filtered versions. Require version and row-count confirmation.
5. Obtain explicit written permission and a data licence before archiving or redistributing any raw data.
6. If permission is denied, archive only lawful bibliographic metadata, publisher figures/links as permitted, extracted published summary values and this access limitation.

## 5. Separate 26-exchanger dataset

The three-year, 26-exchanger refinery dataset reported by Trafczynski, Markowski & Urbaniec (2023), DOI https://doi.org/10.1016/j.rser.2022.113072, is a distinct industrial evidence stream. It must not be conflated with the 1,240-day, nine-shell model case. The publisher abstract confirms three years of historical operating records and measurement-aided fouling-resistance histories for a real CDU-connected 26-exchanger network, but the raw historian export was not located in the inspected public records.

## 6. Sources

- 2020 Processes article: https://www.mdpi.com/2227-9717/8/12/1623
- 2010 Imperial College thesis record: https://spiral.imperial.ac.uk/entities/publication/1b43543f-7b82-43a2-b12c-96430f8931bf
- 2021/2022 dynamic-model assessment: https://doi.org/10.1080/01457632.2021.1963537
- 2019/2020 online scheduling and control: https://doi.org/10.1021/acs.iecr.9b04531
- 2023 26-exchanger cleaning optimization: https://doi.org/10.1016/j.rser.2022.113072

## 7. Audit conclusion

**Existence of published industrial measurements: confirmed. Raw downloadable 1,240-day historian file: not confirmed. Reuse/redistribution permission: not confirmed.**

The next evidence-gathering action is an author data-and-permission request, not synthetic reconstruction.
