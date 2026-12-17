# EPA Component 1 — Access database schema inventory

## Purpose

This workstream inspects the already archived public non-CBI Component 1 Access database at:

`datasets/raw-public-binaries/EPA/Component-1/non-cbi-component1.accdb`

The database is opened in **read-only** mode. The program exports only structural metadata:

- user-table names and row counts;
- number of columns and indexes per table;
- field names, Access data types, SQL types, field lengths, precision and scale;
- selected schema flags (AutoNumber, calculated, hidden and append-only).

It does **not** export, print, sample or transform row values. The original ACCDB is never modified.

## Reproducible implementation

- Reader: Jackcess 5.0.4, Apache-2.0 library; Java 17.
- Source code: `src/main/java/org/refineryresearch/audit/EpaAccessInventory.java`.
- Validator: `validate_component1_schema_inventory.py`.
- CI: `.github/workflows/inspect-epa-component1-schema.yml`.
- The existing EPA archive validator is run before schema inspection to verify the source binary against its acquisition manifest.

## Generated outputs

The workflow creates and commits the following metadata-only files under `generated/`:

- `table-inventory.csv`
- `field-inventory.csv`
- `field-type-summary.csv`
- `source-integrity.csv`
- `SCHEMA-SUMMARY.md`

The inventory is not itself a scientific validation. After the schema is available, field semantics, units, facility coverage, relationships and whether any measurements support heat-integration research must be reviewed independently. The public Component 1 database must not be presented as a hot/cold HEN stream dataset unless the schema and source documentation actually support that interpretation.

## Status

**Implementation added; CI inspection pending.** No table or field counts are claimed until the workflow has completed successfully.
