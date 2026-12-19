# Abstract — Evidence-Aware Refinery Heat Integration

**Version:** 0.1  
**Prepared:** 20 December 2026  
**Status:** Working draft; final numerical, citation, journal-format and independent technical review required.

## Abstract

Published refinery stream tables are often used to estimate heat-integration targets, but reproducible calculations do not establish source-data reliability or exchanger-network feasibility. This study develops an evidence-aware workflow for reproducing published refinery Problem Table Algorithm (PTA) cases, auditing source consistency and screening restricted heat-exchanger-network (HEN) allocations. Three case lineages—Shiraz distillation, a Zawia catalytic reformer and the Zawiya crude-distillation unit (CDU)—were assessed using constant-heat-capacity PTA with provenance-tracked, machine-readable outputs. Verification included independent interval-overlap calculations, two literature HEN benchmark cases, energy identities, source-table arithmetic, a 10,000-draw printed-precision analysis and 54 one-at-a-time perturbations.

At a minimum approach temperature (ΔTmin) of 20 °C, the canonical Zawiya CDU yielded minimum hot and cold utility targets of 23,457.156 and 10,882.814 kW and maximum process heat recovery of 47,800.391 kW. Source audits retained unresolved Shiraz exchanger-side duty discrepancies and C-1/C-2 enthalpy conflicts in the 2022 Zawiya publication. A restricted below-pinch CDU model produced a feasible local allocation with ten exchanger-stage assignments and 17,716.679 kW recovery. The corresponding above-pinch mixed-integer linear program (MILP) produced no primal incumbent within the tested limits (NOT_SOLVED), not proof of infeasibility.

The workflow supports reproducible targeting and evidence qualification from published steady-state inputs, but not independent industrial validation, complete CDU synthesis or temporal fouling validation; raw refinery historian data with verified tags and maintenance records were unavailable.
