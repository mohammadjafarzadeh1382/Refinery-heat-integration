#!/usr/bin/env python3
"""Validate the metadata-only inventory generated from EPA Component 1 ACCDB.

No source row values are expected in the generated outputs.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


TABLE_COLUMNS = {
    "table_name", "row_count", "column_count", "index_count",
    "hidden", "row_count_status", "error_class",
}
FIELD_COLUMNS = {
    "table_name", "ordinal", "column_name", "access_data_type", "sql_type",
    "length", "length_in_units", "precision", "scale", "auto_number",
    "calculated", "hidden", "append_only",
}


def read_csv(path: Path) -> tuple[list[dict[str, str]], list[str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames is None:
            raise AssertionError(f"Missing CSV header: {path.name}")
        return list(reader), list(reader.fieldnames)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    source = args.source.resolve()
    output = args.output.resolve()
    if not source.is_file():
        raise FileNotFoundError(source)

    table_rows, table_header = read_csv(output / "table-inventory.csv")
    field_rows, field_header = read_csv(output / "field-inventory.csv")

    if set(table_header) != TABLE_COLUMNS:
        raise AssertionError(f"Unexpected table-inventory schema: {table_header}")
    if set(field_header) != FIELD_COLUMNS:
        raise AssertionError(f"Unexpected field-inventory schema: {field_header}")
    if not table_rows:
        raise AssertionError("No user tables were inventoried")

    table_names = [row["table_name"] for row in table_rows]
    if len(table_names) != len(set(table_names)):
        raise AssertionError("Duplicate table names in table inventory")

    failed = [row for row in table_rows if row["row_count_status"] != "PASS"]
    if failed:
        names = ", ".join(row["table_name"] for row in failed)
        raise AssertionError(f"Table metadata or row-count extraction failed: {names}")

    expected_fields = 0
    table_lookup: dict[str, int] = {}
    for row in table_rows:
        try:
            row_count = int(row["row_count"])
            column_count = int(row["column_count"])
            int(row["index_count"])
        except (TypeError, ValueError) as exc:
            raise AssertionError(f"Invalid numeric metadata for table {row['table_name']}") from exc
        if row_count < 0 or column_count < 0:
            raise AssertionError(f"Negative count for table {row['table_name']}")
        expected_fields += column_count
        table_lookup[row["table_name"]] = column_count

    observed_fields = Counter(row["table_name"] for row in field_rows)
    for table_name, expected_count in table_lookup.items():
        if observed_fields[table_name] != expected_count:
            raise AssertionError(
                f"{table_name}: expected {expected_count} field rows, found {observed_fields[table_name]}"
            )
    if expected_fields != len(field_rows):
        raise AssertionError(f"Expected {expected_fields} field rows, found {len(field_rows)}")

    seen_fields: set[tuple[str, str]] = set()
    for row in field_rows:
        key = (row["table_name"], row["column_name"])
        if key in seen_fields:
            raise AssertionError(f"Duplicate field definition: {key}")
        seen_fields.add(key)
        if not row["access_data_type"]:
            raise AssertionError(f"Missing Access type for {key}")
        int(row["ordinal"])

    type_counts = Counter(row["access_data_type"] for row in field_rows)
    with (output / "field-type-summary.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["access_data_type", "field_count"])
        for data_type, count in sorted(type_counts.items()):
            writer.writerow([data_type, count])

    source_bytes = source.stat().st_size
    source_hash = sha256(source)
    with (output / "source-integrity.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["source_file", "bytes", "sha256", "access_mode", "record_values_exported"])
        writer.writerow([source.name, source_bytes, source_hash, "read-only", "no"])

    generated_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    row_lines = [
        "| Table | Rows | Fields | Indexes | Hidden |",
        "|---|---:|---:|---:|---|",
    ]
    for row in sorted(table_rows, key=lambda item: item["table_name"].casefold()):
        row_lines.append(
            f"| {row['table_name'].replace('|', '/')} | {row['row_count']} | "
            f"{row['column_count']} | {row['index_count']} | {row['hidden']} |"
        )

    summary = [
        "# EPA Component 1 — metadata inventory summary",
        "",
        f"- Generated (UTC): {generated_at}",
        f"- Source file: `{source.name}`",
        f"- Source size: {source_bytes:,} bytes",
        f"- Source SHA-256: `{source_hash}`",
        "- Access mode: read-only",
        "- Raw row values exported: **no**",
        f"- User tables inventoried: **{len(table_rows)}**",
        f"- Field definitions inventoried: **{len(field_rows)}**",
        f"- Table row-count failures: **{len(failed)}**",
        "",
        "## Access field-type distribution",
        "",
        "| Access data type | Field count |",
        "|---|---:|",
    ]
    for data_type, count in sorted(type_counts.items()):
        summary.append(f"| {data_type} | {count} |")
    summary.extend(["", "## Table inventory", "", *row_lines, ""])
    summary.extend([
        "## Interpretation boundary",
        "",
        "This output is a structural inventory of the public non-CBI Component 1 database. "
        "It does not reproduce EPA's original analysis, validate reported measurements, "
        "or establish that a field is a measured process variable. Field meaning, units, "
        "facility coverage, data provenance and suitability for thermal/HEN analysis "
        "require separate review against EPA documentation and the database relationships.",
        "",
        "The original ACCDB remains unchanged. No row-level values, facility identifiers "
        "or sample records were exported by this inventory program.",
        "",
    ])
    (output / "SCHEMA-SUMMARY.md").write_text("\n".join(summary), encoding="utf-8")

    print("EPA Component 1 schema inventory validation passed.")
    print(f"Tables: {len(table_rows)}; fields: {len(field_rows)}; field types: {len(type_counts)}")
    print(f"Source bytes: {source_bytes}; SHA-256: {source_hash}")
    print("No raw row values were exported.")


if __name__ == "__main__":
    main()
