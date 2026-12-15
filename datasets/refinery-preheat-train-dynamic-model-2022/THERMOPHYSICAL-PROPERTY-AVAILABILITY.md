# Published thermophysical-property coverage — REF-X dynamic fouling case (2022)

## Primary source
Federico Lozano-Santamaria and Sandro Macchietto (2022), *Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling*, Heat Transfer Engineering 43(15–16), 1349–1364. DOI: https://doi.org/10.1080/01457632.2021.1963537.

Publisher HTML: https://www.tandfonline.com/doi/full/10.1080/01457632.2021.1963537

Licence: Creative Commons Attribution–NonCommercial–NoDerivatives 4.0 (CC BY-NC-ND 4.0).

## What the public Table 4 contains
The publisher displays Table 4 as an HTML table for five named fluid streams: Crude, SS4, BPA, RS and SS5. It reports:
- mass flow rate and inlet temperature for each of the five fluids;
- temperature-dependent density relation;
- temperature-dependent thermal-conductivity relation;
- temperature-dependent heat-capacity relation;
- temperature-dependent viscosity relation.

The published correlation forms are:
`rho(T) = k1_rho * T + k0_rho`,
`lambda(T) = k1_lambda * T + k0_lambda`,
`Cp(T) = k1_Cp * T + k0_Cp`,
and
`mu(T) = k0_mu * exp(k1_mu / T)`.

The paper does not supply a complete stream-by-stream absolute pressure data set, full chemical composition, or specific enthalpy/reference-state data in this table. It must not be used to claim that all thermophysical fields requested for the full refinery cases have been obtained.

## Why the coefficient table is not duplicated here
The article is CC BY-NC-ND 4.0. The repository records the schema and field coverage but does not transcribe/reformat the numerical Table 4 coefficients into a new CSV. The publisher page has a CSV download control for Table 3; Table 4 is displayed as HTML and a separate CSV export was not verified. The article PDF download attempt returned HTTP 403 to the repository acquisition runner, so it is indexed but not included in the binary mirror.

## Relationship to the 1,240-day REF-X series
The same publication describes 1,240 daily-average plant measurements, but does not provide those timestamped rows as a public download. The 2020 Imperial College PhD thesis gives the expanded measurement structure: five flow indicators and seventeen temperature indicators (22 channels, 27,280 point-values). The raw/filtered/imputed historian data remain author/refinery-owner access items.

## Data-quality and use notes
- Table 4's five-fluid property correlations are published source data, not independent laboratory measurements reproduced here.
- Modelled/soft-sensed pressure-drop profiles must not be re-labelled as direct measured plant pressure.
- Any later licensed data delivery must retain source values, units, temperature validity range, coefficient provenance and licence.
- Missing pressure, composition and enthalpy remain blank in the canonical stream table unless a primary source provides them.

## Repository location
See `datasets/normalized/THERMOPHYSICAL-PROPERTY-COVERAGE-MATRIX.csv` for the cross-source field-level coverage matrix.
