# Energy-balance exception and method-applicability review — 2026-12-17

## Revised global screening result

The global audit contains 223 source stream records:
- 207 pass the arithmetic screen within 1%;
- 10 remain review flags;
- 2 have major source-level discrepancies;
- 4 are not testable with a constant-Cp sensible-heat equation.

This is an arithmetic consistency screen, not independent validation of measured plant performance.

## Excluded from constant-Cp screening

Nynas streams 5B, 10B and 11B are source-described condensing / phase-change segments. Nynas stream 8 is a multicomponent condensing stream whose heat-capacity representation is derived from a process energy balance. They remain preserved in the canonical table but are marked `not_testable` for the simple (m C_p \Delta T) check. This follows the dataset-specific scientific suitability review.

## Simulation-derived review flags

Nynas streams 10C, 11A and 11C are simulation-derived segments of condensing streams. Their arithmetic differences are retained as review flags, including differences above 5%, rather than being represented as failures of independent measured data. The source review explicitly notes that row-level measured/estimated flags and uncertainty are unavailable.

## Major source-level discrepancies

| Dataset / stream | Published duty | Recomputed (C_p\Delta T) | Difference | Disposition |
|---|---:|---:|---:|---|
| PINCHCO Case 23 / C10 | 4,594.3 kW | 3,995.0 kW | 13.0444% | Source-level inconsistency confirmed in primary Table 23.1 and repeated network diagrams; preserve and exclude from validated benchmark claims. |
| Zawiya 2022 / C-1 | 17,296.8 kW | 19,308.096 kW | 11.6281% | 2022 source value conflicts with 2024/2026 versions, which report approximately 19,308.09 kW; preserve version lineage, do not overwrite 2022. |

Zawiya C-2 is a further version conflict: the 2022 source reports 53,915.2 kW while the 2024/2026 versions report approximately 51,529.60 kW. Its 4.4247% arithmetic difference is retained as a review flag, while the cross-version conflict remains documented in the dataset-specific reconciliation.

## Interpretation and handling

- The source values are immutable; no automatic correction is made.
- A pass means only that the arithmetic screen is within tolerance.
- A fail means a material discrepancy is present in the published source values, not necessarily that the repository transcription is wrong.
- A review flag means the source basis, precision, simulation status or version lineage requires qualified interpretation.
- A not-testable row is not silently assigned zero or forced through a physically inappropriate equation.

## Reproduction

```bash
python scripts/profile_normalize_and_validate_datasets.py
python scripts/validate_refinery_stream_energy_balance_audit.py
```

## Automated verification

The 223-row audit and source-specific applicability assertions passed in canonical CI run [50075442783](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/50075442783). The result validates reproducibility of the arithmetic screen and exception classifications, not independent plant-data validation.
