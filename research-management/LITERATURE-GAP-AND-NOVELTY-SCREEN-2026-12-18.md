# Preliminary literature-gap and novelty screen — 18 December 2026

**Status:** Preliminary targeted screen only. This is not a systematic review, PRISMA-compliant search, exhaustive database search, or final novelty determination.

## 1. Purpose

Test whether the proposed contribution — evidence-aware, source-provenance-controlled reproduction of refinery heat-integration targets, with documented source-version conflicts — is already substantially covered by recent process-integration, HEN uncertainty, and refinery fouling literature.

The search emphasized 2022–2026 publications and direct refinery/preheat-train relevance. It is a targeted screen to prevent an overbroad novelty claim, not a complete literature census.

## 2. Recent and directly relevant prior work

| Work | What it already addresses | Consequence for this study |
|---|---|---|
| Li et al. (2022), *Heat exchanger network synthesis considering detailed thermal-hydraulic performance: Methods and perspectives*, Renewable and Sustainable Energy Reviews 168, 112810. DOI: https://doi.org/10.1016/j.rser.2022.112810 | Review of HEN synthesis with exchanger-level thermal-hydraulic performance, including fouling and pressure-drop considerations. | Generic claims that fouling or exchanger performance is insufficiently integrated into HEN synthesis are not novel. |
| Sudhanshu & Chaturvedi (2023), *Utility Targeting in Heat Exchanger Network with Parametric Uncertainties*, Cleaner Energy Systems 4, 100054. DOI: https://doi.org/10.1016/j.cles.2023.100054 | Robust utility targeting under uncertainty in heat-capacity flow rates and stream supply temperatures; deterministic robust counterparts and uncertainty-budget analysis. | Generic uncertainty-aware utility targeting is already published. A new paper cannot claim to be the first to include uncertainty in pinch/utility targeting. |
| Trafczynski, Markowski & Urbaniec (2023), *Energy saving and pollution reduction through optimal scheduling of cleaning actions in a heat exchanger network*, Renewable and Sustainable Energy Reviews 173, 113072. DOI: https://doi.org/10.1016/j.rser.2022.113072 | Measurement-aided fouling monitoring and cleaning-schedule optimization using three years of operating records from a real 26-exchanger crude-distillation HEN. | Refinery fouling-to-network-energy and cleaning-schedule integration is already demonstrated with real plant data. This study must not present that integration as new. |
| Patil, Srinivasan & Srinivasan (2023), *Performance monitoring of heat exchanger networks using excess thermal and hydraulic loads*, Chemical Engineering Research and Design 200, 225–243. DOI: https://doi.org/10.1016/j.cherd.2023.10.031 | Network-level fouling monitoring with thermal/hydraulic indicators and upstream exchanger interactions. | Network-level fouling monitoring is established prior art. |
| *Data-driven fouling modeling in crude oil heat exchanger* (2023), Computer Aided Chemical Engineering 52, 685–690. DOI: https://doi.org/10.1016/B978-0-443-15274-0.50109-8 | Data-driven heat-transfer-rate prediction for a crude-oil preheat exchanger in a real refinery using online sensor and laboratory data. | Real-refinery data-driven fouling monitoring predates the present work; a generic ML/fouling claim is not defensible. |
| *Monitoring of heat exchangers in preheat trains using neural networks* (2024). DOI: https://doi.org/10.1080/10916466.2024.2399738 | Neural-network prediction of clean exchanger outlet temperatures using continuous process measurements and laboratory crude-property data, then fouling-resistance/effectiveness tracking. | Neural-network preheat-train monitoring and the clean-baseline approach are already present in recent literature. |
| Cui, Cui & Wang (2025), *Heat exchanger network synthesis considering detailed heat exchanger design under fouling*, Chemical Engineering Research and Design 218, 525–538. DOI: https://doi.org/10.1016/j.cherd.2025.05.027 | Joint HEN and detailed exchanger design with flow-rate uncertainty, threshold fouling models, chance-constrained programming, and scenario/economic sensitivity analysis. | Even the combination of HEN design, fouling and operating uncertainty is already directly addressed. Novelty cannot rest on merely combining those topics. |
| Ujević Andrijić & Rimac (2025), *Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting*, Sensors 25(16), 4936. DOI: https://doi.org/10.3390/s25164936 | LSTM, XGBoost and epsilon-NTU virtual-sensor comparison for refinery CDU preheat-train fouling detection using operational data. | A 2025 refinery-specific data-driven fouling paper is a close comparator. Any distinction must be explicit and evidence-based. |

## 3. Preliminary synthesis

The following broad contributions are already occupied and must not be claimed as novel:

1. Generic Pinch/utility targeting under uncertain stream temperatures or heat-capacity flow rates.
2. Generic HEN synthesis or retrofit that includes fouling, flow uncertainty, exchanger design, or economic scenarios.
3. Refinery preheat-train fouling detection using neural networks, gradient boosting, virtual sensors, or continuously measured operating data.
4. Fouling-aware cleaning scheduling or the translation of fouling into network energy/cost consequences.

The narrow candidate contribution that remains worth testing is:

> A traceable evidence-admissibility and source-lineage workflow for reproducing published refinery heat-integration targets, in which calculation dependency, source-table arithmetic conflicts, publication-version differences, and unresolved exchanger-side balances are preserved as explicit evidence states rather than silently reconciled; the effect of each admissible source choice is then quantified only where the published inputs support recalculation.

This is a candidate contribution, not an established novelty claim. The literature screen so far does not prove that no equivalent data-provenance/data-quality workflow exists in process integration or refinery energy studies.

## 4. Gap-to-evidence fit in the current repository

| Proposed element | Current evidence | Assessment |
|---|---|---|
| Field-level provenance and calculation-dependency classification | Source register, source dossiers, source hashes and published stream transcriptions | Implemented as a reproducibility/audit workflow; independent reviewer still needed. |
| Publication-lineage de-duplication | Zawiya CDU 2024/2026 tables match at displayed precision; three refinery lineages yield seven executions | Demonstrated for the selected records, not a broad refinery population. |
| Source-version inconsistency audit | 2022 Zawiya C-1/C-2 duty conflict with CP×ΔT; reported QHmin difference −374.344 kW | Demonstrated as a descriptive reported-target discrepancy. The 2022 target is not independently reproduced. |
| Exchanger-side arithmetic diagnostics | Shiraz E104 cold-side residual −1,156.900 kW; additional residuals across 12 sides | Demonstrated as calculated-minus-reported diagnostics; physical cause remains unresolved. |
| Propagation into engineering decisions | Current PTA utility targets and source discrepancy comparison | Not yet demonstrated as a change in retrofit selection, economics, or an operational decision. No complete alternative network design/cost basis is available. |
| Fouling-model uncertainty integrated with PTA | REF-X source/model evidence but no raw 1,240-day series; dynamic model not completed | Not demonstrated. Do not retain as a central empirical contribution without completing a source-faithful, fully specified model and its uncertainty analysis. |
| Independent refinery validation | No raw timestamped Historian cohort with verified tags and maintenance events | Not available. |

## 5. Required manuscript repositioning

Until a complete literature review is finished, use a narrow working description such as:

**“Evidence-aware reproducibility and source-version auditing of published refinery heat-integration targets.”**

Avoid title/abstract statements that imply:
- a new generic uncertainty-aware HEN optimization method;
- a new refinery fouling predictor or cleaning optimizer;
- raw-Historian-based validation;
- a statistically representative multi-refinery sample; or
- demonstrated changes to real retrofit decisions.

The current seven executions represent three published source-data lineages. The five Zawia sensitivity runs reuse one table, and the 2024/2026 Zawiya CDU publications are one lineage. The sample size must be described accordingly.

## 6. Concrete next research gate

Before locking the Introduction or claiming novelty:

1. Run a documented multi-database search (at minimum Scopus or Web of Science if available, Crossref/OpenAlex, Google Scholar, and publisher search) with saved query strings, dates, filters and deduplication rules.
2. Screen titles/abstracts and then full text for work combining data provenance/data quality, source-data reconciliation, publication-version conflicts, and process-integration/Pinch target reproduction.
3. Compare the candidate contribution against the closest 2023 uncertainty-targeting paper, 2023 real-refinery cleaning-schedule paper, 2024 neural preheat-train monitoring paper, and 2025 fouling-aware HEN synthesis paper.
4. Either add a defensible, predeclared source-choice scenario analysis that links discrepancies to engineering materiality, or narrow the claims to reproducibility and evidence admissibility.
5. Remove or demote the fouling component from the central research question unless a complete and source-supported model can be built without pretending the unavailable historian observations are accessible.

## 7. Central reference records

The canonical, version-controlled bibliography and source-status register are maintained in [`references/`](../references/README.md). New or revised manuscript text must cite the stable BibTeX keys and must not rely on informal citations copied from search snippets. The following recently checked records are registered there:

- `ApioEtAl2023ConstrainedEKF`
- `UjevicAndrijicRimac2025DataDrivenFouling`
- `RenEtAl2025DepositionRemovalTemporal`
- `DologluEtAl2023DataDrivenCrudeOil`
- `PatilSrinivasanSrinivasan2023xTH`

The metadata and abstract-level review status for each is recorded in [`references.csv`](../references/references.csv). The 2025 synthesis paper cited below remains a screened prior-work item; its full metadata and complete-text audit should be checked before promotion to the central BibTeX register.

## 8. References

1. Li, N., Klemeš, J. J., Sunden, B., Wu, Z., Wang, Q., & Zeng, M. (2022). Heat exchanger network synthesis considering detailed thermal-hydraulic performance: Methods and perspectives. *Renewable and Sustainable Energy Reviews*, 168, 112810. https://doi.org/10.1016/j.rser.2022.112810
2. Sudhanshu, R., & Chaturvedi, N. D. (2023). Utility Targeting in Heat Exchanger Network with Parametric Uncertainties. *Cleaner Energy Systems*, 4, 100054. https://doi.org/10.1016/j.cles.2023.100054
3. Trafczynski, M., Markowski, M., & Urbaniec, K. (2023). Energy saving and pollution reduction through optimal scheduling of cleaning actions in a heat exchanger network. *Renewable and Sustainable Energy Reviews*, 173, 113072. https://doi.org/10.1016/j.rser.2022.113072
4. Data-driven fouling modeling in crude oil heat exchanger. (2023). *Computer Aided Chemical Engineering*, 52, 685–690. https://doi.org/10.1016/B978-0-443-15274-0.50109-8
5. Monitoring of heat exchangers in preheat trains using neural networks. (2024). https://doi.org/10.1080/10916466.2024.2399738
6. Cui, Y., Cui, Z., & Wang, Y. (2025). Heat exchanger network synthesis considering detailed heat exchanger design under fouling. *Chemical Engineering Research and Design*, 218, 525–538. https://doi.org/10.1016/j.cherd.2025.05.027
7. Ujević Andrijić, Ž., & Rimac, N. (2025). Data-Driven Fouling Detection in Refinery Preheat Train Heat Exchangers Using Neural Networks and Gradient Boosting. *Sensors*, 25(16), 4936. https://doi.org/10.3390/s25164936

**Decision:** Novelty remains provisional. The project is not ready for a Q1-readiness claim until the systematic literature screen, stronger evidence-to-decision experiment, and independent technical review are complete.
