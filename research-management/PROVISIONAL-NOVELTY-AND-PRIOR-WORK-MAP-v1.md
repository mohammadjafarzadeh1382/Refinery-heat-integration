# Provisional novelty map and prior-work boundary — v1

**Date:** 2026-12-17  
**Purpose:** prevent duplication and unsupported novelty claims at the research-design stage. This is a focused initial map, not a completed PRISMA/systematic review.

## 1. What is already established

| Prior work | Established contribution | Consequence for this project |
|---|---|---|
| Bergamini, Nguyen & Elmegaard (2019), DOI 10.3389/fenrg.2019.00108 | Uses Monte Carlo uncertainty estimation and sensitivity methods to simplify data acquisition for process-integration retrofit studies. | We cannot claim that uncertainty/sensitivity in process integration is new. Our candidate distinction must be the explicit treatment of source provenance, formula dependency, source-version conflict and evidence admissibility as inputs to the engineering decision process. |
| Al Ismaili et al. (2019), DOI 10.1016/j.compchemeng.2018.11.009 | Robust multi-scenario HEN cleaning-schedule optimization under uncertainty in fouling/cleaning model parameters; refinery preheat-train cases. | We cannot claim the first uncertainty-aware fouling or cleaning-schedule optimization. Avoid developing another schedule optimizer unless a genuinely different objective or evidence basis emerges. |
| Lozano Santamaria & Macchietto (2020), DOI 10.3390/pr8121623 | Closed-loop integration of cleaning scheduling and flow control for refinery preheat trains; industrial case and schedule-stability treatment. | We cannot claim the first integrated fouling/cleaning/control framework. REF-X lineage must be treated as one industrial case family, not multiple independent datasets. |
| Dekebo, Oh & Lee (2023), DOI 10.3390/app13010604 | Moving-window decision-making for multi-period refinery preheat-train cleaning scheduling. | A moving-window scheduling contribution would need a specific, demonstrated improvement beyond this existing method. |
| Performance monitoring using excess thermal and hydraulic loads (2023), DOI 10.1016/j.cherd.2023.10.031 | Fouling monitoring in exchanger networks while accounting for inlet-condition changes and upstream exchanger interactions. | Do not claim a new general HEN fouling-monitoring method on the basis of simple heat-duty deviations alone. |
| Dologlu et al. (2023), DOI 10.1016/B978-0-443-15274-0.50109-8 | Data-driven heat-transfer/fouling-rate modeling for a real refinery crude-oil exchanger using operating, planning and laboratory data. | Do not claim the first data-driven refinery exchanger fouling model. The raw operational evidence in that study is not the same as the public data currently archived here. |
| de Cesaro et al. (2025), DOI 10.3390/en18010071 | Integer-PSO cleaning scheduling with tube- and shell-side fouling and multiple HEN configurations. | Do not claim that inclusion of both shell- and tube-side fouling or metaheuristic cleaning scheduling is new. |
| Ichsan et al. (2026), DOI 10.1016/j.rineng.2026.112383 | Systematic review of 43 ML/DL fouling-prediction studies (2016–2026), including hybrid-model categories, dataset-source classes and generalization/transparency gaps. | A generic ML-versus-hybrid model comparison is not a suitable primary contribution. The review also reinforces that data transparency and industrial generalization remain unresolved. Our project should not promise ML prediction without raw data. |

## 2. Candidate gap to test

The candidate gap is the **traceable propagation of evidence quality into process-integration conclusions**.

The target chain is:

`source field and lineage → evidence/dependency classification → arithmetic and boundary QA → admissible calculation set → Pinch/utility targets → source-bounded sensitivity → decision robustness and claim limits`

Existing work has considered uncertainty in process-integration inputs and uncertainty in fouling parameters. The proposed study asks a more specific question: when public refinery case evidence contains formula-derived values, aggregates, missing fields, publication-lineage overlap and unresolved source conflicts, how should those issues alter which calculations are admissible and how stable the resulting engineering decisions are?

The novelty candidate is therefore a **provenance- and consistency-aware evidence-to-decision workflow**, tested across a controlled set of published refinery cases, with a separate and conditional fouling layer. Whether this is sufficiently novel and sufficiently useful for a high-impact journal remains to be demonstrated.

## 3. What the paper must demonstrate to support this contribution

At minimum, the final study must provide:

1. A reproducible and machine-readable evidence taxonomy for every input used in the numerical study.
2. A transparent case-lineage map that prevents repeated publications of the same refinery or underlying cohort from being counted as independent.
3. A quantified comparison between literal-source calculations and quality-screened calculations, including the impact of quarantined source values.
4. A defensible separation of measurement variability, source/epistemic ambiguity and model-parameter uncertainty.
5. A sensitivity or robustness result that changes, qualifies or strengthens an engineering interpretation—not merely a larger data inventory.
6. A claim-to-evidence map showing exactly which conclusions are supported by published source tables, model calculations, aggregates or simulations.
7. Reproducible scripts and tests sufficient for another researcher to regenerate the reported tables and figures.

If the final calculations show that evidence screening has no material effect on targets or decisions, that is still a valid result, but the article's contribution must be framed as a reproducibility/assurance assessment rather than as an improved optimization method.

## 4. Explicit non-novelty claims

The manuscript must not use claims such as:
- "the first uncertainty-aware refinery HEN model";
- "the first hybrid AI/physics fouling predictor";
- "the first integrated fouling and cleaning optimization";
- "validated across multiple refineries";
- "real-time industrial prediction" or "unseen refinery generalization";
- "all public refinery historian data have been collected".

Each of these is either contradicted by prior literature or unsupported by the current evidence archive.

## 5. Remaining novelty verification work

The following work is required before freezing the introduction:
- Search multiple bibliographic databases independently (Scopus/Web of Science or institutionally available indexes, Crossref/OpenAlex, Google Scholar and publisher sites).
- Use query families covering process integration + provenance/data quality; pinch targeting + uncertainty; refinery HEN + data reconciliation; fouling monitoring + data availability; evidence grading + engineering decision; and robust decision-making under source-data ambiguity.
- Search backward and forward from the papers listed above.
- Deduplicate DOI, title and preprint/published versions.
- Record date range, database, query, hits, screening decisions, inclusion/exclusion reasons and full-text access.
- Compare the final study against the closest 5–10 papers at the level of data, equations, uncertainty treatment, case studies, endpoints and claims.

Do not mark novelty as confirmed until this review is complete.

## 6. Sources reviewed in this initial map

- Bergamini et al. (2019), *Frontiers in Energy Research* 7, 108. https://doi.org/10.3389/fenrg.2019.00108
- Al Ismaili et al. (2019), *Computers & Chemical Engineering* 121, 409–421. https://doi.org/10.1016/j.compchemeng.2018.11.009
- Lozano Santamaria & Macchietto (2020), *Processes* 8(12), 1623. https://doi.org/10.3390/pr8121623
- Dekebo et al. (2023), *Applied Sciences* 13(1), 604. https://doi.org/10.3390/app13010604
- *Performance monitoring of heat exchanger networks using excess thermal and hydraulic loads* (2023), *Chemical Engineering Research and Design* 200, 225–243. https://doi.org/10.1016/j.cherd.2023.10.031
- Dologlu et al. (2023), *Computer Aided Chemical Engineering* 52, 685–690. https://doi.org/10.1016/B978-0-443-15274-0.50109-8
- de Cesaro et al. (2025), *Energies* 18(1), 71. https://doi.org/10.3390/en18010071
- Ichsan et al. (2026), *Results in Engineering* 32, 112383. https://doi.org/10.1016/j.rineng.2026.112383

## 7. Current judgement

**Novelty status: PLAUSIBLE BUT UNCONFIRMED.**  
**Research-design status: PROVISIONAL.**  
**No model results or independent validation are claimed in this document.**
