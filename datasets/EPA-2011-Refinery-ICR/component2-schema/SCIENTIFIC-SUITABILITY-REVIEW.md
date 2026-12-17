# Scientific suitability review — EPA Component 2 all-pollutants inventory

## Inventory evidence

A verified non-CBI ACCDB member from the public Component 2 ZIP was opened read-only:
- 1 user table: Actual_HAPs+CAPs+Other.
- 350,743 rows, 66 fields, 13 indexes.
- Field types: 50 TEXT, 13 DOUBLE, 2 LONG, 1 BOOLEAN.
- No table-level inventory failures.
- Source member SHA-256 verified against the ZIP member inventory.
- No row values exported.

## Potentially relevant fields and their limits

| Field family | Example schema fields | Potential context | Limitation |
|---|---|---|---|
| Facility/source identity | FACILITY_REGISTRY_IDENTIFIER, STATE_FACILITY_IDENTIFIER, EMISSION_UNIT_ID, PROCESS_ID, EMISSION_RELEASE_POINT_ID | Facility and emissions-source indexing | Actual identifiers and crosswalks not examined in this schema-only pass |
| Process classification | SCC, SCC_Description, SIC_PRIMARY, NAICS_PRIMARY, EMISSION_PROCESS_GROUP | Emissions-process taxonomy | Not a process-flow diagram or HEN topology |
| Emission metrics | POLLUTANT_CODE, POLLUTANT_DESCRIPTION, EMISSIONS_TPY | Annual pollutant emission context | Not an energy or heat-duty variable |
| Stack/release conditions | EXIT_GAS_TEMPERATURE, EXIT_GAS_VELOCITY, EXIT_GAS_FLOW_RATE, STACK_HEIGHT, STACK_DIAMETER | Possible stack-release parameter context | Actual data source, units, defaulting and measurement status require row-level/source documentation |
| Data provenance/defaults | DATA_SOURCE, DATA_SOURCE_Description, STACK_DEFAULT_FLAG, LOCATION_DEFAULT_FLAG | Important screening dimensions for measured vs defaulted values | No row-level flag values were exported or reviewed |
| Temporal coverage | START_DATE, END_DATE, CLOSED_YEAR | Period/boundary context | Not a time-series historian or continuous sampling interval |

## Decision

**Accept as an ancillary emissions inventory schema only.**

Potential future use:
- link a public facility/emission-unit taxonomy to other refinery context datasets;
- identify whether stack/release parameters are present and whether their source/default flags allow scientific use;
- compare emission-source metadata at aggregate level where licensing and disclosure constraints permit.

Not suitable, from schema alone, for:
- hot/cold process stream construction;
- heat capacity-flow or enthalpy calculations;
- exchanger thermal duty, area or U-value reconstruction;
- HEN targeting or retrofit optimization;
- independent process energy-balance closure;
- fouling/cleaning rate or refinery Historian validation.

Before using any actual temperature or flow values, the next necessary stage is a controlled row-level audit of DATA_SOURCE, STACK_DEFAULT_FLAG, LOCATION_DEFAULT_FLAG, units, missingness and non-CBI disclosure conditions. That stage has not been performed. No data rows have been exported from the ACCDB.
