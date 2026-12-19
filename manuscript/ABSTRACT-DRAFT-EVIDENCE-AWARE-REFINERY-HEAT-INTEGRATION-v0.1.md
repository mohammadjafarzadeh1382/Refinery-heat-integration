# Abstract — Evidence-Aware Refinery Heat Integration

**Version:** 0.1  
**Prepared:** 19 December 2026  
**Status:** Working draft; final numerical, citation, journal-format and independent technical review required.

## Abstract

Published refinery stream tables are frequently used to estimate heat-integration targets, but reproducibility of the calculation does not by itself establish the reliability of the source data or the feasibility of a complete exchanger network. This study develops an evidence-aware computational workflow to reproduce selected published refinery Problem Table Algorithm (PTA) cases, audit source consistency and examine restricted heat-exchanger-network (HEN) allocation. Three refinery case lineages were assessed: Shiraz distillation, a Zawia catalytic reformer and the Zawiya crude-distillation unit (CDU). The constant-heat-capacity PTA calculations were archived with source provenance and machine-readable outputs, then checked using an independent interval-overlap implementation, energy-balance identities, source-table arithmetic audits and displayed-precision sensitivity experiments.

The canonical Zawiya CDU calculation at ΔTmin = 20 °C yielded minimum hot and cold utility targets of 23,457.156 and 10,882.814 kW, respectively, and maximum process heat recovery of 47,800.391 kW. The source audit identified unresolved exchanger-side duty discrepancies in the Shiraz case and conflicting C-1/C-2 enthalpy values in the 2022 Zawiya CDU publication lineage. A restricted CDU lower-pinch HEN formulation produced a feasible local allocation with ten exchanger-stage assignments and 17,716.679 kW of local heat recovery. The corresponding above-pinch MILP did not produce a primal incumbent within the tested solver limits and remains NOT_SOLVED; this is not evidence of infeasibility.

The workflow supports reproducible targeting and transparent evidence qualification from published steady-state inputs. It does not constitute independent industrial validation, a complete CDU network synthesis or temporal fouling validation, because raw refinery historian data with verified tags and maintenance-event records were not available.

**Keywords:** refinery heat integration; Problem Table Algorithm; pinch analysis; heat-exchanger network; reproducibility; source-data audit; utility targeting; computational optimization.
