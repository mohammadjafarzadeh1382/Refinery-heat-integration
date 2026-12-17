# Staging data dictionary and field-level interpretation

**Applies to:** `datasets/processed/quality-and-normalization/normalized-observations-long-part-*.csv.gz`  
**Schema version:** staging schema as recorded in `normalized-observations-manifest.json`  
**Record grain:** one retained nonempty source cell.

## A. Staging schema

| Field | Type in CSV | Required | Definition | Validation / interpretation |
|---|---|---:|---|---|
| `dataset_class` | string | yes | Broad source family label assigned by the ingestion configuration | Controlled by pipeline source list; not a physical-domain equivalence |
| `source_file` | string | yes | Source repository path; ZIP members include `::member/path` | Must resolve to a tracked source artifact or a documented source object |
| `sheet` | string | yes | Excel sheet name or `CSV` | Not an equipment tag |
| `source_row` | integer-like string | yes | One-based row index in source sheet/table | Retains source locator; not a timestamp or observation ID |
| `source_column` | string | yes | Original/detected header; duplicate names are suffixed | Not yet a canonical variable name |
| `variable_class` | string | yes | Header-keyword heuristic category | Values currently include temperature, pressure, mass_flow, volume_flow, heat_duty_or_power, energy, time, speed_or_frequency, valve_or_control, thermophysical_property and unclassified |
| `unit_from_header` | string | yes | Explicit token found in column header | `not_stated_in_header` means unknown; no inference/conversion |
| `raw_value` | string | yes | Text serialization of a nonempty source cell | The original source file, not this text field, is the archival authority |
| `normalization_status` | string | yes | Processing provenance marker | `raw_value_preserved_unit_unverified` or `canonical_source_value_preserved`; neither certifies physical harmonization |

## B. Provenance vocabulary

The canonical metadata contract at `research-management/CANONICAL-DATA-INTEGRATION-CONTRACT-v1.json` defines:

- `measured`: direct plant sensor/instrument measurement.
- `laboratory_measured`: laboratory instrument measurement.
- `derived`: calculated from other source values.
- `digitized`: recovered from a published plot or image.
- `simulated`: numerical/process-model output.
- `synthetic`: generated or augmented data.
- `reported_summary`: aggregate/statistical value reported by a source.
- `reconstructed`: researcher reconstruction from published inputs/equations.
- `unknown`: source does not establish origin.

These values belong to the canonical record envelope and must be assigned only when supported by source evidence. Do not infer `measured` from the existence of an Excel file.

## C. Unit policy

1. Preserve original value and unit independently.
2. Use `not_reported` or null for unknown units; do not substitute a guessed unit.
3. Do not convert temperatures, pressures, flow rates, duties, heat capacities or fouling resistance until the source basis is verified.
4. Absolute temperature and temperature difference are different quantities.
5. A header token is a discovery hint, not proof of unit correctness.
6. For Rf, require the equation/method, unit, side/basis, area basis, clean reference, derivation and uncertainty before cross-source comparison.

## D. Key distinctions

- Source-cell record ≠ process observation.
- Sheet row ≠ equipment event.
- Dataset class ≠ validated physical domain.
- Header name ≠ canonical variable.
- Unit hint ≠ verified unit.
- Article-reported row count ≠ raw file present.
- Arithmetic Cp·ΔT pass ≠ independent process validation.
- Repository availability ≠ permission to redistribute.

## E. Recommended future canonical observation envelope

The minimum canonical envelope is specified in `CANONICAL-DATASET-SCHEMA-AND-INTEGRATION-v1.md`. It includes dataset/site/unit/equipment identity, timestamp or source locator, variable ID, immutable original value/unit, separately computed canonical value/unit, origin/status, source reference/location, transformation ID, quality flags, missing reason, uncertainty and licence status.

The current nine-column staging schema intentionally remains a loss-minimizing provenance layer. Do not add guessed physical semantics to it merely to make tables appear uniform.
