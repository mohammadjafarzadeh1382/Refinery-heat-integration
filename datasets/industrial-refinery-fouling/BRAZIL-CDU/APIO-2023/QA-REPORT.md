# QA report — Apio et al. (2023) Brazilian CDU evidence

**Scope:** source metadata and abstract-level review; no raw measurements.

## Checks
- Publisher page, DOI, title, authors, journal and online publication date identified.
- Abstract confirms a real refinery CDU preheat-train case.
- Constrained extended Kalman filter with smoothing is identified as the method.
- Missing temperature/flow measurements and incomplete oil-property knowledge are source-reported challenges.
- ANP/Petrobras funding acknowledgement is recorded without inferring plant ownership or operator identity.
- Ten source-attributed evidence rows are stored and structurally validated.

## Limits
The accessible source record does not disclose plant name, exchanger count, tags, raw record count, time span, sampling cadence, data dictionary, maintenance/cleaning events, or raw historian data. It does not prove identity or row overlap with Soares et al. (2025), which is a separate publication describing 25 exchangers and 57,225 records in southeastern Brazil.

## Acceptance
**PASS — source-level evidence only.**  
**NOT ACCEPTED AS — raw Historian, reproducible HEN dataset, or independent time-series validation.**

For any future data acquisition, preserve measured inputs, missingness masks, Kalman estimates and smoothed outputs separately. Request model equations, constraints, covariance matrices, initialization and all preprocessing details.

## Cross-publication separation check (2026-12-17)

The Apio et al. (2023) case remains separate from Soares et al. (2025). No shared refinery identity, exchanger tags, historian export or row-level overlap is established by the public sources reviewed. Do not infer Apio's undisclosed plant boundary or record count from the Soares 25-exchanger / 57,225-record article.

Comparative audit: `literature/ALGIERS-BRAZIL-FOULING-CROSSCASE-AUDIT-2026-12-17.md`.
