#!/usr/bin/env python3
"""Independent structural checks for the archived EU28 XLSX transcription."""
from __future__ import annotations
import csv, hashlib, json, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx"
OUT = ROOT / "datasets/EU28-industrial-waste-heat-2020/processed"
EXPECTED_SHA256 = "c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e"
EXPECTED_COUNTS = {"Paper": 40, "Chemical": 90, "Refinery": 34, "Food and Beverage": 49}

def read_csv(path):
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def sum_tj_per_year(rows, field):
    total = 0.0
    for row in rows:
        value = row.get(field, "")
        try:
            total += float(value)
        except (TypeError, ValueError):
            continue
    return total / 1000.0

def main():
    if SOURCE.stat().st_size != 83341:
        raise AssertionError("Original workbook byte size changed")
    h = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    if h != EXPECTED_SHA256:
        raise AssertionError(f"Original workbook SHA-256 mismatch: {h}")
    if not zipfile.is_zipfile(SOURCE):
        raise AssertionError("Original workbook is not a valid XLSX/ZIP package")
    with zipfile.ZipFile(SOURCE) as archive:
        if archive.testzip() is not None:
            raise AssertionError("Original XLSX package has a corrupt member")

    inventory = json.loads((OUT / "workbook-inventory.json").read_text(encoding="utf-8"))
    if inventory["sheet_count"] != 2 or [s["title"] for s in inventory["sheets"]] != ["Dataset", "References"]:
        raise AssertionError("Workbook sheet inventory does not match the source workbook")
    if inventory["sheets"][0]["formula_count"] != 10:
        raise AssertionError("Expected 10 formula cells in Dataset worksheet")

    records = read_csv(OUT / "source-table-records.csv")
    groups = read_csv(OUT / "process-product-groups.csv")
    summary = read_csv(OUT / "sector-summary-reconciliation.csv")
    if len(records) != 213:
        raise AssertionError(f"Expected 213 source data rows, found {len(records)}")
    if len({r["record_id"] for r in records}) != len(records):
        raise AssertionError("Duplicate record_id in structured transcription")
    if len({r["source_excel_row"] for r in records}) != len(records):
        raise AssertionError("Duplicate source Excel row in structured transcription")
    counts = {}
    for row in records:
        counts[row["sector"]] = counts.get(row["sector"], 0) + 1
        if not row["process_or_product_group"]:
            raise AssertionError(f"Missing inherited process/product label at source row {row['source_excel_row']}")
    if counts != EXPECTED_COUNTS:
        raise AssertionError(f"Unexpected sector row counts: {counts}")
    if len(summary) != 5 or len(groups) != 62:
        raise AssertionError("Sector reconciliation or product-group inventory is incomplete")
    for row in summary:
        subset = records if row["sector"] == "Total" else [r for r in records if r["sector"] == row["sector"]]
        for field, column in [
            ("process_heat_TJ_per_year", "calculated_process_heat_all_temperature_PJ_per_year"),
            ("waste_heat_TJ_per_year", "calculated_waste_heat_all_temperature_PJ_per_year"),
            ("process_heat_15_200C_TJ_per_year", "calculated_process_heat_15_200_PJ_per_year"),
            ("waste_heat_15_200C_TJ_per_year", "calculated_waste_heat_15_200_PJ_per_year"),
        ]:
            independently_summed = sum_tj_per_year(subset, field)
            if abs(independently_summed - float(row[column])) > 1e-8:
                raise AssertionError(f"Independent source-row sum mismatch for {row['sector']} / {field}")
        process_diff = abs(float(row["process_heat_difference_vs_preview_PJ_per_year"]))
        waste_diff = abs(float(row["waste_heat_difference_vs_preview_PJ_per_year"]))
        cached_process = float(row["cached_formula_process_heat_PJ_per_year"])
        cached_waste = float(row["cached_formula_waste_heat_PJ_per_year"])
        calculated_process = float(row["calculated_process_heat_15_200_PJ_per_year"])
        calculated_waste = float(row["calculated_waste_heat_15_200_PJ_per_year"])
        if process_diff > 0.5 or waste_diff > 0.5:
            raise AssertionError(f"Calculated sector total differs from rounded public preview: {row['sector']}")
        if abs(cached_process - calculated_process) > 1e-8 or abs(cached_waste - calculated_waste) > 1e-8:
            raise AssertionError(f"Cached workbook formula result does not match independent sum: {row['sector']}")
        if row["status"] != "PASS":
            raise AssertionError(f"Sector reconciliation not marked PASS: {row['sector']}")
    if not (OUT / "raw-grid-01-dataset.csv").is_file() or not (OUT / "raw-grid-02-references.csv").is_file():
        raise AssertionError("Raw-grid sheet exports are missing")
    if not (OUT / "WORKBOOK-INSPECTION.md").read_text(encoding="utf-8").startswith("# EU28 workbook inspection"):
        raise AssertionError("Workbook inspection report missing or malformed")

    result = {
        "status": "PASS",
        "source_sha256": h,
        "source_bytes": SOURCE.stat().st_size,
        "worksheet_count": 2,
        "formula_count": 10,
        "structured_source_rows": len(records),
        "sector_row_counts": counts,
        "process_product_group_count": len(groups),
        "sector_summary_rows": len(summary),
        "sector_summary_formula_cache_checks": "PASS",
        "sector_summaries": summary,
        "checks": [
            "original file size and SHA-256",
            "XLSX ZIP package integrity",
            "worksheet names and formula inventory",
            "source row count and unique row identifiers",
            "sector-specific row counts",
            "inherited process/product labels",
            "independent all-temperature and 15–200°C sums from the structured source rows",
            "recalculated 15–200°C sector totals versus rounded public preview",
            "cached workbook formula results versus independent sums",
            "raw-grid exports and workbook inspection report",
        ],
        "limitations": [
            "No stream-level HEN connectivity, exchanger tags, time-series historian data or fouling/cleaning events.",
            "Temperature ranges remain source text; no synthetic endpoint values were created.",
            "Formula results are not recalculated; independently summed source rows are compared with the rounded preview.",
        ],
    }
    (OUT / "validation-summary.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + chr(10), encoding="utf-8")
    print("EU28 workbook validation passed.")
    print(f"Source records: {len(records)}; process/product groups: {len(groups)}")
    for sector, count in sorted(counts.items()):
        print(f"- {sector}: {count} source rows")
    for row in summary:
        print(f"- {row['sector']}: process {row['calculated_process_heat_15_200_PJ_per_year']} PJ/a; waste {row['calculated_waste_heat_15_200_PJ_per_year']} PJ/a")

if __name__ == "__main__":
    main()
