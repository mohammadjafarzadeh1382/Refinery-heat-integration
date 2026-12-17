# Static code audit — refinery decarbonization model archive

**Scope:** text-only inspection of extracted R/MATLAB source. No source code, macros, binaries or archived workspace was executed.

- Source files reviewed: 14 (13 R, 1 MATLAB).
- Absolute Windows drive-path occurrences: 378.
- Packages referenced by library()/require(): dplyr, parallel, tidyverse, triangle.
- Stochastic scripts detected: 4; scripts without set.seed(): 4.
- Read-path references not found by exact basename in the ZIP inventory or any extracted write.csv() output: 5.

## Unresolved read paths

| Source file | Line | Referenced file | Similar archived filename(s) |
|---|---:|---|---|
| data_processing_for_oil_refining_costs.R | 263 | ealynewresultCCShydrogen.csv | CCS and clean hydrogen scenario.csv |
| data_processing_for_oil_refining_costs.R | 349 | newresultearlybiorefinery.csv | bio-refinery scenario.csv, accelerated deployment with bio-refinery scenario.csv, CCS retrofitting scenario.csv |
| data_processing_for_oil_refining_costs.R | 436 | increase of oil refinery cost for newresultCCShydrogen.csv | Bio-refinery scenario for Stated Policy Scenario.csv |
| data_processing_for_oil_refining_costs.R | 466 | increase of oil refinery cost for newresultbiorefinery.csv | bio-refinery scenario.csv, Uncertainty and sensitivity of bio-refinery scenario.R |
| decarbonization_pathway_model_for_stated_policy_scenario.R | 3055 | accelerated deployment with bio-refinery scenario for Stated Policy Scenariocsv | Accelerated deployment with bio-refinery scenario for Stated Policy Scenario.csv, Accelerated deployment scenario for Stated Policy Scenario.csv, accelerated deployment with bio-refinery scenario.csv |

Absence from the archive and extracted producer calls does not prove that a file was never generated; it means the supplied archive does not provide a reproducible provenance chain for that input.

## Per-script static metrics

| Source file | Lines | Absolute paths | set.seed() | Random/parallel calls |
|---|---:|---:|---:|---|
| Accelerated_deployment_scenario.R | 518 | 2 | 0 | — |
| Accelerated_deployment_with_bio-refinery_scenario.R | 548 | 2 | 0 | — |
| Bio-refinery_scenario.R | 546 | 2 | 0 | — |
| CCS_and_clean_hydrogen_scenario.R | 515 | 2 | 0 | — |
| CCS_retrofitting_scenario.R | 477 | 2 | 0 | — |
| Moore_s_Law_with_the_Stochastic_Exponent_Method.m | 63 | 4 | 0 | — |
| Uncertainty_and_sensitivity_of_Accelerated_deployment_scenario.R | 3344 | 51 | 0 | rtriangle=74, sample=5, makeCluster=5, parLapply=5 |
| Uncertainty_and_sensitivity_of_Accelerated_deployment_with_bio-refinery_scenario.R | 3491 | 51 | 0 | rtriangle=74, sample=5, makeCluster=5, parLapply=5 |
| Uncertainty_and_sensitivity_of_CCS_and_clean_hydrogen_scenario.R | 3313 | 51 | 0 | rtriangle=74, sample=5, makeCluster=5, parLapply=5 |
| Uncertainty_and_sensitivity_of_bio-refinery_scenario.R | 3476 | 51 | 0 | rtriangle=74, sample=5, makeCluster=5, parLapply=5 |
| data_processing_for_oil_refining_costs.R | 495 | 32 | 0 | — |
| decarbonization_pathway_model_for_stated_policy_scenario.R | 3555 | 75 | 0 | — |
| mitigation_cost_and_mitigation_potential_of_oil_refineries.R | 381 | 45 | 0 | — |
| retirement_and_new_refinery_model.R | 274 | 8 | 0 | — |

## Reproducibility disposition

Resolve the file-path mismatches, identify missing intermediate inputs, replace absolute workstation paths in a separate reproduction copy, pin package versions and add a documented RNG seed policy before attempting execution. See MODEL-CODE-REVIEW.md for the scientific interpretation and safe next steps.
