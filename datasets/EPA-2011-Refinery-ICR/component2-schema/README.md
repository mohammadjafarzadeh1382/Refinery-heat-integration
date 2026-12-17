# EPA Component 2 — all-pollutants Access database schema inventory

## Source and preservation

The source is the non-CBI all-pollutants package archived under:

datasets/raw-public-binaries/EPA/Component-2/non-cbi-all-pollutants.zip

The ZIP contains a single Access database member:
- File: PetRefActualEmissionsHAPCAPotherThru20140131.accdb
- Uncompressed size: 597,458,944 bytes
- SHA-256: f500be380ce63c50a771ed1b52b6442980c755d5525b8cf1afaa65d25249c8c3

The ACCDB is extracted only to a temporary GitHub Actions runner path, validated against the member hash, opened using Jackcess 5.0.4 with read-only mode, and deleted with the runner workspace. The uncompressed ACCDB is not duplicated into the repository.

## Schema findings

The first verified read-only inventory reports:
- One user table: Actual_HAPs+CAPs+Other.
- 350,743 table rows.
- 66 field definitions.
- 13 indexes.
- Four Access field types: 50 TEXT, 13 DOUBLE, 2 LONG and 1 BOOLEAN.
- Zero table-metadata read errors.
- No row values were exported.

Relevant schema fields include facility and emission-source identifiers, pollutant codes/descriptions, emissions per year, source dates, release-point type, stack height/diameter, exit-gas temperature/velocity/flow rate, fugitive-source dimensions, coordinates and default/source flags.

## Research suitability boundary

This is an emissions inventory schema, not a refinery process-stream or heat-exchanger database.

- EXIT_GAS_TEMPERATURE, EXIT_GAS_VELOCITY and EXIT_GAS_FLOW_RATE refer to release/stack conditions in the emissions context. They are not hot/cold process stream supply/target data.
- STACK_DEFAULT_FLAG, LOCATION_DEFAULT_FLAG, DATA_SOURCE and DATA_SOURCE_Description show that source/default provenance must be checked at row level before any measured-data claim. The current schema-only step did not inspect the actual flag values.
- EMISSIONS_TPY is an annual emissions quantity, not process heat duty or thermal energy.
- Facility, emission-unit, process and release-point identifiers could support a future public emissions-source crosswalk, but no such facility-level crosswalk is claimed here.
- No Cp, enthalpy, exchanger area/U-value, process heat duty, hot/cold HEN connectivity or timestamped historian fields were identified in the schema.

The database can support refinery emissions/source context and possible environmental-source mapping. It cannot independently validate HEN synthesis, exchanger performance, process energy balances or fouling.

## Reproducible outputs

Generated metadata-only files under generated/:
- table-inventory.csv
- field-inventory.csv
- field-type-summary.csv
- schema-keyword-screening.csv
- source-integrity.csv
- SCHEMA-SUMMARY.md

The keyword screen is name-based discovery only. It must not be interpreted as semantic confirmation of a measured physical variable. No CBI data, row values or facility-level sample records are exported.
