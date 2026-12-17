# Research Questions and Testable Hypotheses — v1

**Date:** 2026-12-17  
**Linked charter:** [RESEARCH-DESIGN-CHARTER-v1.md](RESEARCH-DESIGN-CHARTER-v1.md)  
**Status:** PROVISIONAL; hypotheses will be locked before the main numerical experiment.

## 1. Central research question

How do data provenance, source-table consistency and fouling-model uncertainty affect the reproducibility and robustness of heat-integration decisions in published refinery preheat and process units?

## 2. Research questions

### RQ1 — Evidence quality and admissibility
How do source provenance, calculation dependency, missing fields, publication lineage and unresolved inconsistencies change which published refinery stream records can be admitted to a defensible heat-integration calculation?

**Required outputs:** case-level evidence matrix; field-level provenance labels; independent versus non-independent Q/CP checks; quarantined rows; lineage crosswalk.

### RQ2 — Heat-target sensitivity
How sensitive are minimum hot/cold utility targets, heat recovery and pinch location to source-supported variation and documented alternative values in the eligible refinery stream cases?

**Required outputs:** source-reported baseline; common-ΔTmin comparison; quality-screened result; bounded or probabilistic sensitivity only where justified; target and pinch movement.

### RQ3 — Fouling impact under limited public evidence
For a refinery preheat-train case with sufficient published geometry, fluid and fouling-model inputs, how do fouling resistance and model-parameter scenarios affect thermal performance, utility penalty and source-supported economic/environmental indicators?

**Required outputs:** input sufficiency audit; model equation and unit verification; nominal and sensitivity trajectories; explicit comparison with source-published outputs; limitation statement where validation is unavailable.

### RQ4 — Decision robustness
Do intervention rankings or estimated benefits change when source-conflict cases are screened and the admissible input ranges are varied?

**Required outputs:** rank reversals; scenario dominance; bounded savings; worst-case regret where the decision model is sufficiently specified; conditions under which no ranking is supportable.

### RQ5 — Minimum data requirements
What minimum set of stream, exchanger, property, operating and maintenance information is required before a public refinery case can support (a) steady-state Pinch targeting, (b) exchanger-level fouling analysis, or (c) temporal model validation?

**Required outputs:** tiered data-readiness checklist and an explicit distinction between case-study reproduction and industrial validation.

## 3. Hypotheses

The hypotheses are directional and falsifiable. They are not presumed to be true.

| ID | Hypothesis | Operational test | Evidence needed | Falsification / rejection condition |
|---|---|---|---|---|
| H1 | Published refinery datasets with derived or ambiguous fields provide less independent evidence for thermal-balance validation than datasets with separately reported Q, CP and endpoints. | Classify each row by dependency and compare the number/fraction of truly independent checks across cases. | Source tables and field-level provenance. | No material difference in independent-check availability across the admitted cases. |
| H2 | Screening unresolved source inconsistencies can change the admissible heat-target result and/or its uncertainty range in at least one case. | Compare literal-source, quarantined-row and documented-alternative scenarios; never replace source values silently. | Case 23 C10, Zawiya 2022/2026 lineage, Shiraz segment diagnostics and other source exceptions. | All changes are negligible for every reported target and decision under predeclared engineering tolerances. |
| H3 | Heat-target sensitivity is case-dependent and is concentrated in streams/parameters that control the active pinch region rather than being proportional only to total stream duty. | Use local and global sensitivity on the same defined input bounds; record pinch migration and utility changes. | Complete eligible stream tables and documented parameter ranges. | Sensitivity is uniform or unrelated to active pinch constraints across eligible cases. |
| H4 | A source-aware or bounded-scenario decision can produce a different preferred intervention from a deterministic point-estimate decision. | Compare point-estimate and scenario-based rankings; calculate regret only where objective functions and cost inputs are complete. | Complete case-specific energy/economic boundary and scenario set. | Rankings remain invariant and regret is negligible across all admissible scenarios. |
| H5 | A fouling-impact calculation is only reproducible for cases whose geometry, process conditions, physical properties and fouling-model parameters jointly satisfy the model input requirements. | Complete a variable-by-variable sufficiency audit before running the fouling model; record all assumptions and missing values. | REF-X source tables and equations; any supporting property/operating tables. | The published case lacks essential inputs; in that event H5 is not tested and the dynamic fouling component is removed or narrowed. |

## 4. Primary and secondary endpoints

### Primary
- Count and percentage of data rows in each provenance/dependency class.
- Number of independent source-Q/CP consistency checks versus source-calculated or derived checks.
- Minimum hot and cold utility by case and ΔTmin.
- Heat-recovery target and pinch temperature/location.
- Difference between literal-source and quality-screened outputs.
- Target range and rank stability under admissible uncertainty scenarios.

### Secondary
- Fouling resistance and thermal-duty/utility penalty for an eligible fouling case.
- Annualized energy, cleaning and carbon cost only where all required source inputs are available and boundary-consistent.
- Minimum data requirements for moving from steady-state case reproduction to temporal industrial validation.

## 5. Analysis safeguards

1. No p-values or statistical significance claims for a small selected case set unless a defensible sampling design exists.
2. Do not equate 223 normalized stream rows with 223 independent measurements or independent plants.
3. Do not treat repeated publications of the same Zawiya CDU as independent cases.
4. Do not use summary statistics to generate a pseudo-Historian sequence.
5. Do not use scenario counts as probabilities without justified probability weights.
6. Do not label formula back-calculation as an independent validation.
7. Predefine engineering materiality thresholds before viewing final sensitivity results; otherwise report continuous effect sizes and avoid binary claims.
8. Treat fouling model outputs as simulations unless an independent measured reference is available.

## 6. Decision rule for the study scope

- If at least three eligible refinery stream cases support consistent baseline targeting, proceed with the multi-case heat-integration analysis.
- If the REF-X input audit is incomplete, retain a published-parameter sensitivity review only or remove the dynamic fouling simulation; do not infer missing inputs.
- If the full literature review reveals a near-identical provenance-aware uncertainty framework, revise the contribution before implementing the final experiment.
- If the evidence does not support a robust economic comparison, report energy targets only and move economics to a clearly labelled illustrative sensitivity.

