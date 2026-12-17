# Process-unit intensity replication and heat-integration relevance

## Structural finding
- Process-unit crosswalk rows: 1062; unique refinery IDs: 1062.
- Distinct six-field intensity vectors: 52.
- Rows belonging to a vector repeated at least twice: 1052 (99.06%).
- Singleton vectors: 10; largest repeated vector group: 166.
- The ten detailed configurations contain only 3–6 unique six-field vectors each.

## Scientific interpretation
- The six intensity columns are not 1,062 independent plant sensor measurements. Their strong repetition indicates a limited set of configuration/archetype-derived intensity profiles assigned across refinery records.
- The associated 2026 paper describes the baseline process-unit emissions inventory as PRELIM-model-based (Ma et al., Nature Chemical Engineering, 2026, DOI 10.1038/s44286-026-00394-z).
- Do not randomly split refinery rows for ML. A random split can place identical intensity vectors in both train and test. Use grouped splits by six-field vector, raw configuration and region; report the number of unique groups.
- The process-unit emissions data are useful for emissions baseline and decarbonization screening, not for estimating exchanger duty, Cp-flow, heat-transfer coefficient, fouling resistance or transient operation.

## Heat-integration mapping
- Four mature efficiency measures identified in the paper are mapped in PROCESS-UNIT-TECHNOLOGY-MAP.csv: distillation efficiency, flue-gas waste-heat recovery, circulating cooling-water optimization, and furnace/boiler efficiency.
- Each measure requires process-stream temperatures, flows, heat capacities, duties, exchanger mapping and operating constraints that are absent from this dataset.

## Reproducibility
- Raw crosswalk is unchanged; derived vector hashes and counts are stored separately.
- Validation asserts 1,062 unique refinery IDs, 52 vectors, 1,052 rows in repeated vectors, 10 singleton vectors and a largest vector group of 166.
