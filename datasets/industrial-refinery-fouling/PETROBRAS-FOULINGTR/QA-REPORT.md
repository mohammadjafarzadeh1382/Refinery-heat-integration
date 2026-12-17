# QA report — Petrobras FoulingTR 18-year monitoring programme

**Review date:** 2026-12-17  
**Source:** Gonçalves de Assis et al. (2024), PSE-BR 2024 proceedings, keynote, p. 11.

## Verified source facts
- The source is a keynote in the III Brazilian Congress on Process Systems Engineering proceedings.
- Authors are affiliated with Petrobras R&D Center (CENPES).
- FoulingTR has been used for 18 years to evaluate distillation preheat-train performance.
- It uses real-time flow and temperature inputs and runs a rigorous digital twin of preheat trains and exchangers.
- It has been implemented across more than 20 distillation units.
- Reported outputs include global preheat-train efficiency and, per exchanger, efficiency, operational/clean global heat-transfer coefficient and fouling factor Rf.
- The system simulates counterfactual cleaning effects on energy recovery and incorporates dynamic fouling equations.

## Critical data boundary
The 18-year programme duration and 20+ unit coverage do not establish that one continuous, complete 18-year row-level dataset is publicly available. The proceedings keynote does not provide raw data, timestamps, sampling cadence, unit-by-unit tags, data dictionary, cleaning event table, or numerical time-series values.

Operational flow and temperature are described as inputs. Efficiency, clean/operational U and Rf are FoulingTR digital-twin outputs and must be kept separate from direct sensor measurements.

## Acceptance
**PASS:** 15-row source-evidence ledger and source metadata checks.  
**ACCEPTED AS:** industrial programme evidence and a high-value data-acquisition lead.  
**NOT ACCEPTED AS:** a downloadable 18-year dataset, independent validation set, or reproducible HEN benchmark.

## Open acquisition requests
Request an anonymized unit-level dataset with:
1. raw flow and temperature tags, timestamps, cadence and quality flags;
2. exchanger and shell identifiers, geometry and stream properties;
3. FoulingTR model outputs in separate tables with versioned equations;
4. cleaning and maintenance event records;
5. data-use and publication permission.

Do not mix model-derived KPIs with measured process tags.
