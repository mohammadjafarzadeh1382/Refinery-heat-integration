# Literature screening log — 2026-12-18

## Scope of this screening
Targeted search for recent work (2023–2025) on refinery heat-exchanger-network fouling monitoring, data-driven fouling estimation, temporal models, and heat-exchanger-network synthesis under fouling/uncertainty. This is a focused novelty screen, not a systematic review and not a PRISMA-compliant search.

## Sources screened and what they establish

1. **Apio et al. (2023), Chemical Engineering Communications, DOI: 10.1080/00986445.2023.2202316.** The publisher/index abstract describes constrained extended Kalman filtering with smoothing applied to an actual refinery crude-oil distillation preheat train, including estimation of unavailable measurements and fouling resistance. This establishes prior art for refinery HEN fouling monitoring and soft-sensor estimation. It does not establish that the raw historian data are public.
2. **Ujević Andrijić and Rimac (2025), Sensors, DOI: 10.3390/s25164936.** The publisher article describes LSTM, XGBoost and epsilon-NTU comparisons for refinery CDU preheat-train fouling detection using predicted versus actual outlet temperatures. Generic AI-based refinery fouling detection is therefore not a defensible novelty claim. The article page exposes a data-availability section, but the availability and reproducibility of the underlying operational dataset still require direct audit.
3. **Ren et al. (2025), Energy, DOI: 10.1016/j.energy.2025.138367.** The publisher abstract describes a deposition–removal-informed physics-based/temporal model, online adaptation, nonstationarity and cleaning-induced discontinuities, evaluated on three real-world fouling datasets. Generic novelty claims around hybrid temporal fouling estimation, online adaptation, or cleaning-event discontinuities are not defensible without a more specific distinction.
4. **Dologlu et al. (2023), Computer Aided Chemical Engineering, DOI: 10.1016/B978-0-443-15274-0.50109-8.** The abstract describes a real-refinery crude-oil exchanger model using planning, online sensor and laboratory data, with predictions used for cleaning scheduling. This is relevant prior art for operational data-driven fouling models; public raw data access has not been demonstrated.
5. **Performance monitoring of heat exchanger networks using excess thermal and hydraulic loads (2023), Chemical Engineering Research and Design, DOI: 10.1016/j.cherd.2023.10.031.** The publisher abstract describes a network-level fouling-monitoring method accounting for upstream/downstream interactions and inlet-condition changes. Author metadata must be completed from the publisher record before final citation.

6. **Patil, Srinivasan and Srinivasan (2023), Chemical Engineering Research and Design 200, 225–243, DOI: 10.1016/j.cherd.2023.10.031.** Publisher metadata confirms the author list. The abstract describes network-level excess thermal/hydraulic load monitoring that accounts for upstream exchanger interactions and inlet-condition changes. This is relevant prior art; its two case studies do not establish that raw operating records are publicly available.

## Important primary-source finding: Rijeka 2025 data access

The full publisher article for Ujević Andrijić and Rimac (2025) was inspected beyond the abstract. It reports one year of historian coverage, with the selected post-overhaul cycle comprising **61,170 samples at five-minute cadence**, slightly more than seven months, and six process channels (four temperatures and two mass-flow rates). The paper's Data Availability Statement explicitly says the data are available **on request from the corresponding authors**. Therefore, the 61,170-row series is not an open downloadable dataset in the paper; it remains an author-request acquisition lead. The article acknowledges experts from INA/MOL–Refinery Rijeka, consistent with the existing Rijeka evidence-lineage audit. Do not count this publication as a new independent dataset separate from the already tracked Rijeka lineage.

The full text also reports local-window mean imputation for short missing segments and uses the first 5,000 samples as the initiation/clean phase, with the following 1,000 observations as a subsequent blind phase. These design choices are methodological details to audit if the data are obtained; they are not independent validation evidence for our PTA study.

## Consequences for our manuscript

The manuscript must not claim as novel:
- the first use of AI/ML for refinery exchanger fouling;
- the first real-time/online estimation of refinery fouling resistance;
- the first hybrid physics/data temporal model for fouling;
- the first cleaning-aware or nonstationary temporal fouling model;
- the first network-level thermal/hydraulic monitoring framework.

A narrower potential contribution remains plausible but unproven: a source-preserving, evidence-classified, reproducible audit workflow that quantifies how publication-version conflicts, transcription precision, derived-versus-measured inputs, and data lineage affect the reproducibility and interpretation of published refinery heat-integration targets.

That contribution must be tested rather than asserted. The next research task is to design a pre-specified source-perturbation experiment: preserve each source version as a separate input, rerun PTA only where the input basis is internally coherent, quantify target deltas and energy-balance residuals, and report when discrepancies are unresolved rather than silently harmonized. Include a decision-relevance threshold only if it can be justified independently; otherwise report absolute and relative differences without calling them economically material.

## Source verification policy
Publisher landing pages/authoritative bibliographic records were checked on 2026-12-18 for the records above. The review performed here is primarily metadata and abstract-level. It is not a full-text audit, and it does not verify raw-data availability. See `references.csv` for record-level status.


## Additional primary and prior-art bibliography verification

The manuscript bibliography was reconciled against publisher records for the following items and added to the central BibTeX/CSV register:

- **Lozano Santamaria & Macchietto (2020), Processes 8(12), 1623, DOI 10.3390/pr8121623.** Publisher metadata confirms the article title *Stability of Optimal Closed-Loop Cleaning Scheduling and Control with Application to Heat Exchanger Networks under Fouling*. This is prior art for closed-loop cleaning scheduling/control.
- **Lozano-Santamaria & Macchietto (2022), Heat Transfer Engineering 43(15–16), 1349–1364, DOI 10.1080/01457632.2021.1963537.** Publisher record confirms *Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling*. It compares dynamic thermo-hydraulic models and reports an industrial preheat-train application. This rules out broad novelty claims for dynamic refinery preheat-train modelling and cleaning/flow-distribution optimization.
- **Patil, Srinivasan & Srinivasan (2022), Chemical Engineering Research and Design 181, 41–54, DOI 10.1016/j.cherd.2022.02.032.** Publisher record confirms the xTH monitoring method for standalone exchangers under temperature control.
- **Patil, Srinivasan & Srinivasan (2023), Chemical Engineering Research and Design 200, 225–243, DOI 10.1016/j.cherd.2023.10.031.** Publisher record confirms the network-level extension accounting for upstream exchanger interactions and input changes.
- **Apio et al. (2023), Chemical Engineering Communications 210(12), 2229–2248, DOI 10.1080/00986445.2023.2202316.** Publisher metadata confirms all five authors and the refinery CDU/HEN constrained-EKF application.
- **Dologlu et al. (2023), Computer Aided Chemical Engineering 52, 685–690, DOI 10.1016/B978-0-443-15274-0.50109-8.** ScienceDirect metadata confirms the book-series volume and pages and describes modelling from crude planning, online sensor and laboratory data.
- **Ren et al. (2025), Energy 337, 138367, DOI 10.1016/j.energy.2025.138367.** Bibliographic record retained for the deposition–removal-informed hybrid temporal model; full-text/data-availability review remains outstanding.

These are prior-art records, not independent refinery datasets for the present PTA experiments. The 2020/2022 Lozano papers and 2022/2023 Patil papers must be cited to bound novelty around cleaning scheduling, dynamic refinery fouling models, and thermal/hydraulic monitoring.
