# EPA Component 1 — schema-level scientific suitability review

**Review date:** 17 December 2026  
**Source:** U.S. EPA 2011 Petroleum Refinery ICR, public non-CBI Component 1 database  
**Disposition:** SCHEMA INVENTORY VERIFIED; USEFUL FOR FACILITY / UNIT / ENERGY-CONTEXT; NOT A STREAM-LEVEL HEN DATASET; NO RECORD VALUES EXTRACTED.

## 1. Source integrity and inspection method

Source file: `datasets/raw-public-binaries/EPA/Component-1/non-cbi-component1.accdb`

- File size: 59,506,688 bytes.
- SHA-256: `3a0a542b630cab09691b6514e696439e38d476410848d552bbd0cb2542faa171`.
- The hash matches the original-file acquisition manifest.
- The database was opened in read-only mode using Jackcess 5.0.4 on Java 17.
- The inventory enumerated table and field metadata, including table row counts and schema properties.
- No database row values were exported, sampled, displayed or transformed. The original ACCDB was not modified.

The reproducible implementation is in this directory. The dedicated GitHub Actions workflow first reruns the EPA binary archive/integrity validator, then generates and validates the schema inventory.

## 2. Inventory result

| Control | Result |
|---|---:|
| User tables discovered | 209 |
| Field definitions | 1,010 |
| Table inventory errors | 0 |
| Distinct Access field types | 8 |
| Original source hash match | PASS |
| Read-only inspection | PASS |
| Record values exported | No |

Access field-type counts:

| Type | Fields |
|---|---:|
| TEXT | 486 |
| LONG | 318 |
| DOUBLE | 181 |
| MEMO | 16 |
| INT | 5 |
| SHORT_DATE_TIME | 2 |
| BOOLEAN | 1 |
| MONEY | 1 |
| **Total** | **1,010** |

Machine-readable outputs:

- `generated/table-inventory.csv` — table names, row counts, field counts and index counts.
- `generated/field-inventory.csv` — column names, data types, lengths, precision/scale and schema flags.
- `generated/field-type-summary.csv` — Access type distribution.
- `generated/source-integrity.csv` — source size, SHA-256 and read-only / no-row-export declaration.
- `generated/SCHEMA-SUMMARY.md` — generated human-readable summary.

## 3. Selected process and energy-context tables

The following are schema facts from the generated table and field inventories. Row counts are database-level counts; they do not establish completeness, representativeness, measurement quality or a common observation period.

| Table | Rows | Relevant field names | Potential context |
|---|---:|---|---|
| `facility_information` | 146 | `facility_id`, `plant_name`, owner/operator and facility descriptors, energy-management fields | Facility identity/context and possible controlled cross-source joins |
| `process_units` | 5,067 | `throughput_capacity`, `actual_throughput`, `steam_demand_at_capacity` | Unit throughput and steam-demand context |
| `process_heaters` | 3,168 | `rated_heat_input_capacity`, `avg_heat_input_rate`, `total_operating_hours`, `air_preheat_temperature`, primary/secondary fuel fields | Fired-heater capacity, fuel and operating context |
| `generation_units` | 1,774 | `boiler_heat_input_capacity`, `steam_generating_capacity`, `pressure_of_steam`, `air_preheat_temperature`, CHP flag | Boiler / steam-generation context |
| `cooling_water_systems` | 779 | `cooling_water_flow_rate`, `water_make_up_rate`, system descriptors and additive rates | Cooling-system flow and make-up context |
| `cooling_water_system_process_units` | 2,361 | `facility_id`, `cooling_water_system_id`, `process_unit_id` | Cooling-system to process-unit association |
| `fuel_consumption` | 59 | fuel-category consumption fields and purchased electricity/steam | Facility-level energy-source context |
| `hydrogen_plant_vents` | 89 | `hydrogen_production_capacity`, `steam_generation_rate`, `psa_purge_rate`, feedstock fields | Hydrogen-plant and associated steam context |
| `catalytic_cracking_units` | 115 | feed capacity, coke burn rate and feed contaminant fields | FCC unit context |
| `catalytic_reforming_units` | 160 | feed capacity, operating pressure and hydrogen production rate | Reformer unit context |
| `delayed_coking_units` | 75 | feed/coke capacities, cycle and quench-related fields | Delayed-coking unit context |
| `delayed_coking_unit_feed_information` | 29 | feed source and feed-share fields | Coker feed context |

The database also contains extensive control, emissions, equipment and lookup tables. Some tables have zero rows in this compiled database; a successful schema read is not evidence that every questionnaire category has populated facility records.

## 4. Scientific suitability

### Appropriate use

Component 1 can be considered a supporting source for:

- facility and process-unit descriptors;
- throughput, capacity and selected operating-context variables;
- fired-heater, boiler, steam-generation and cooling-water system context;
- facility-level fuel and purchased-energy categories;
- potential cross-source mapping, subject to identifier semantics, field definitions, units and licensing review.

These fields may be useful as contextual covariates or for describing the operating environment of a refinery/unit. Their actual use in a model requires a separate data-level review of field definitions, units, coverage and missingness.

### Unsupported use

The schema inventory did not identify obvious dedicated tables for:

- hot/cold process-stream records with supply and target temperatures and heat-capacity flow;
- exchanger-level inlet/outlet temperatures, duty, area, U-value, pressure drop or exchanger tags;
- HEN match/connectivity records;
- time-indexed historian panels or fouling/cleaning trajectories.

Accordingly, Component 1 must not be presented as a stream-level Pinch/HEN benchmark, a measured exchanger-performance dataset or an independent historian-validation dataset.

Do not infer exchanger duty, stream heat capacity, enthalpy, fouling resistance, cleaning history or time-series behaviour from capacity, throughput, air-preheat or cooling-water fields. Their units, reporting period and measurement/design basis were not established by this metadata-only pass.

## 5. Limits and next technical gate

1. This was a schema inventory, not extraction or analysis of the 59.5 MB database's individual records.
2. The table row counts are not counts of independent refineries, streams or measurements.
3. Field meanings and units must be checked against EPA questionnaire/data dictionaries before using numeric columns.
4. Facility and process-unit identifiers require documented crosswalks before joining to other datasets; no identity resolution was attempted here.
5. The public Component 3 spreadsheet, Component 4 companion spreadsheets and two oversized Component 2 Access databases remain unavailable in this archive.
6. Only nine selected public Component 3 facility-average records are currently transcribed from the published tables IV-1A/IV-1B; this is not the complete set of 130 ICR submissions. CBI submissions are excluded and must not be reconstructed.
7. No raw historian or exchanger-stream dataset was acquired through this workstream.

The next permissible step for Component 1 would be a separately scoped, field-definition and unit crosswalk using EPA's public documentation, followed—only if scientifically justified—by an access-controlled review of selected non-CBI records. Any record-level export would require its own provenance, missingness, unit, identifier and reuse review.

## 6. Reproducibility

- Schema workflow: [GitHub Actions run 49959125872](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959125872) — SUCCESS.
- Archive verification workflow: [GitHub Actions run 49959101862](https://github.com/Japharzadeh/Refinery-heat-integration/actions/runs/49959101862) — SUCCESS.
- Inventory outputs are committed under `generated/` in this directory.
- Generated inventory commit: `3b2e0c6318211740244cf587f2924b12340de0d8`.

**Conclusion:** Component 1 is now schema-reviewed and accepted as a public refinery facility/unit/energy-context source. It remains unsuitable as a complete stream-level heat-integration dataset or as raw industrial validation evidence.
