#!/usr/bin/env python3
"""Non-destructive inventory and provenance-preserving export of the EU28 XLSX."""
from __future__ import annotations
import csv, hashlib, json, re, zipfile
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "datasets" / "recovered-public" / "eu28-industrial-process-waste-heat.xlsx"
OUT = ROOT / "datasets" / "EU28-industrial-waste-heat-2020" / "processed"
EXPECTED_BYTES = 83341
EXPECTED_SHA256 = "c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e"
SECTORS = [
    ("Paper", 49, 88, 38, 356, 231),
    ("Chemical", 90, 179, 39, 355, 337),
    ("Refinery", 181, 214, 40, 219, 465),
    ("Food and Beverage", 216, 264, 41, 193, 97),
]

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def safe_slug(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-") or "sheet"

def clean(value):
    if value is None:
        return ""
    if hasattr(value, "isoformat"):
        return value.isoformat()
    return str(value)

def numeric(value):
    return float(value) if isinstance(value, (int, float)) and not isinstance(value, bool) else None

def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

def main():
    if not SOURCE.is_file():
        raise FileNotFoundError(SOURCE)
    if SOURCE.stat().st_size != EXPECTED_BYTES:
        raise AssertionError(f"Original workbook size mismatch: {SOURCE.stat().st_size}")
    source_hash = digest(SOURCE)
    if source_hash != EXPECTED_SHA256:
        raise AssertionError(f"Original workbook SHA-256 mismatch: {source_hash}")
    if not zipfile.is_zipfile(SOURCE):
        raise AssertionError("Original workbook is not a valid ZIP/XLSX container")
    with zipfile.ZipFile(SOURCE) as archive:
        corrupt_member = archive.testzip()
        if corrupt_member is not None:
            raise AssertionError(f"Corrupt XLSX package member: {corrupt_member}")

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "WORKBOOK-INSPECTION-ERROR.log").unlink(missing_ok=True)
    wb = load_workbook(SOURCE, data_only=False, read_only=False)
    wb_values = load_workbook(SOURCE, data_only=True, read_only=False)
    if wb.sheetnames != ["Dataset", "References"]:
        raise AssertionError(f"Unexpected workbook sheets: {wb.sheetnames}")

    inventory = {
        "source_file": "datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx",
        "source_bytes": SOURCE.stat().st_size,
        "source_sha256": source_hash,
        "workbook_properties": {
            "creator": wb.properties.creator, "title": wb.properties.title,
            "subject": wb.properties.subject, "description": wb.properties.description,
            "created": clean(wb.properties.created), "modified": clean(wb.properties.modified),
        },
        "sheet_count": len(wb.worksheets), "sheets": [],
    }
    inspection = [
        "# EU28 workbook inspection", "",
        f"- Original file: {inventory['source_file']}",
        f"- Bytes: {inventory['source_bytes']}",
        f"- SHA-256: {source_hash}",
        f"- Worksheets: {len(wb.worksheets)}",
        "- Export method: non-destructive raw cell-grid CSV; original workbook unchanged.",
        "- Formulas are preserved as formula strings; cached formula results are inspected separately.",
        "- No formula is recalculated by this script.", "",
    ]
    used_slugs = set()
    for index, ws in enumerate(wb.worksheets, start=1):
        slug = safe_slug(ws.title)
        if slug in used_slugs:
            slug = f"{slug}-{index}"
        used_slugs.add(slug)
        export_path = OUT / f"raw-grid-{index:02d}-{slug}.csv"
        nonempty = 0
        nonempty_rows = 0
        formula_cells = []
        first_rows = []
        with export_path.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["excel_row"] + [get_column_letter(c) for c in range(1, ws.max_column + 1)])
            for row_idx in range(1, ws.max_row + 1):
                values = [ws.cell(row_idx, col_idx).value for col_idx in range(1, ws.max_column + 1)]
                if any(value is not None for value in values):
                    nonempty_rows += 1
                    nonempty += sum(value is not None for value in values)
                for col_idx, value in enumerate(values, start=1):
                    if isinstance(value, str) and value.startswith("=") and len(formula_cells) < 100:
                        formula_cells.append({"cell": f"{get_column_letter(col_idx)}{row_idx}", "formula": value})
                writer.writerow([row_idx] + [clean(value) for value in values])
                if row_idx <= 12:
                    first_rows.append([clean(value) for value in values[:15]])
        item = {
            "index": index, "title": ws.title, "state": ws.sheet_state,
            "max_row": ws.max_row, "max_column": ws.max_column,
            "nonempty_cell_count": nonempty, "nonempty_row_count": nonempty_rows,
            "merged_ranges": [str(r) for r in ws.merged_cells.ranges],
            "freeze_panes": str(ws.freeze_panes) if ws.freeze_panes else None,
            "auto_filter": ws.auto_filter.ref, "formula_count": len(formula_cells),
            "formula_examples": formula_cells[:20],
            "export": str(export_path.relative_to(ROOT)).replace(chr(92), "/"),
            "export_data_rows": ws.max_row,
        }
        inventory["sheets"].append(item)
        inspection.extend([
            f"## Sheet {index}: {ws.title}", "",
            f"- State: {ws.sheet_state}",
            f"- Dimensions: {ws.max_row} rows x {ws.max_column} columns",
            f"- Non-empty cells: {nonempty}",
            f"- Non-empty rows: {nonempty_rows}",
            f"- Merged ranges: {', '.join(item['merged_ranges']) if item['merged_ranges'] else 'none'}",
            f"- Freeze panes: {item['freeze_panes'] or 'none'}",
            f"- Auto-filter: {item['auto_filter'] or 'none'}",
            f"- Formula cells: {len(formula_cells)}",
            f"- Raw-grid export: {item['export']}",
            "- First rows (up to 15 columns; blank cells retained):",
            "JSON preview:", json.dumps(first_rows, ensure_ascii=False), "",
        ])

    source_rows, group_rows, sector_reconciliation = [], [], []
    ws, ws_values = wb["Dataset"], wb_values["Dataset"]
    for sector, start, end, summary_row, preview_process, preview_waste in SECTORS:
        current_group = ""
        group_counts = {}
        sums = {"process_total": 0.0, "process_in_range": 0.0, "waste_total": 0.0, "waste_in_range": 0.0}
        for row_idx in range(start, end + 1):
            values = [ws.cell(row_idx, col).value for col in range(3, 13)]
            if not any(value is not None for value in values):
                continue
            label = ws.cell(row_idx, 2).value
            if label not in (None, ""):
                current_group = str(label).strip()
            if not current_group:
                current_group = "UNLABELLED_SOURCE_GROUP"
            group_counts[current_group] = group_counts.get(current_group, 0) + 1
            fields = {
                "process_total": ws.cell(row_idx, 3).value,
                "process_in_range": ws.cell(row_idx, 4).value,
                "process_temp": ws.cell(row_idx, 5).value,
                "process_medium": ws.cell(row_idx, 6).value,
                "waste_total": ws.cell(row_idx, 7).value,
                "waste_in_range": ws.cell(row_idx, 8).value,
                "waste_temp": ws.cell(row_idx, 9).value,
                "waste_medium": ws.cell(row_idx, 10).value,
                "process_ref": ws.cell(row_idx, 11).value,
                "production_ref": ws.cell(row_idx, 12).value,
            }
            for key in sums:
                parsed = numeric(fields[key])
                if parsed is not None:
                    sums[key] += parsed
            flags = []
            if fields["process_total"] in (None, "-") and fields["process_in_range"] in (None, "-"):
                flags.append("process_heat_missing_or_not_reported")
            if fields["waste_total"] in (None, "-") and fields["waste_in_range"] in (None, "-"):
                flags.append("waste_heat_missing_or_not_reported")
            if isinstance(fields["process_temp"], str) and "-" in fields["process_temp"]:
                flags.append("process_temperature_is_range_or_text")
            if isinstance(fields["waste_temp"], str) and "-" in fields["waste_temp"]:
                flags.append("waste_temperature_is_range_or_text")
            source_rows.append({
                "record_id": f"EU28-{safe_slug(sector)}-{row_idx:03d}",
                "source_excel_row": row_idx, "sector": sector,
                "process_or_product_group": current_group,
                "process_heat_TJ_per_year": clean(fields["process_total"]),
                "process_heat_15_200C_TJ_per_year": clean(fields["process_in_range"]),
                "process_temperature_C_source_text": clean(fields["process_temp"]),
                "process_medium": clean(fields["process_medium"]),
                "waste_heat_TJ_per_year": clean(fields["waste_total"]),
                "waste_heat_15_200C_TJ_per_year": clean(fields["waste_in_range"]),
                "waste_temperature_C_source_text": clean(fields["waste_temp"]),
                "waste_medium": clean(fields["waste_medium"]),
                "process_data_reference": clean(fields["process_ref"]),
                "production_statistics_reference": clean(fields["production_ref"]),
                "qa_flags": "|".join(flags),
            })
        for group, count in group_counts.items():
            group_rows.append({
                "sector": sector, "process_or_product_group": group,
                "source_row_count": count, "source_excel_row_start": start,
                "source_excel_row_end": end,
            })
        calc_process, calc_waste = sums["process_in_range"] / 1000, sums["waste_in_range"] / 1000
        cached_process, cached_waste = ws_values.cell(summary_row, 3).value, ws_values.cell(summary_row, 4).value
        cached_ok = cached_process is not None and cached_waste is not None and abs(float(cached_process) - calc_process) < 1e-8 and abs(float(cached_waste) - calc_waste) < 1e-8
        sector_reconciliation.append({
            "sector": sector, "source_excel_row_start": start, "source_excel_row_end": end,
            "source_data_rows": sum(1 for r in source_rows if r["sector"] == sector),
            "distinct_process_product_groups": len(group_counts),
            "calculated_process_heat_all_temperature_PJ_per_year": f"{sums['process_total'] / 1000.0:.9f}",
            "calculated_waste_heat_all_temperature_PJ_per_year": f"{sums['waste_total'] / 1000.0:.9f}",
            "calculated_process_heat_15_200_PJ_per_year": f"{calc_process:.9f}",
            "preview_process_heat_PJ_per_year": preview_process,
            "process_heat_difference_vs_preview_PJ_per_year": f"{calc_process - preview_process:.9f}",
            "calculated_waste_heat_15_200_PJ_per_year": f"{calc_waste:.9f}",
            "preview_waste_heat_PJ_per_year": preview_waste,
            "waste_heat_difference_vs_preview_PJ_per_year": f"{calc_waste - preview_waste:.9f}",
            "cached_formula_process_heat_PJ_per_year": clean(cached_process),
            "cached_formula_waste_heat_PJ_per_year": clean(cached_waste),
            "process_formula": clean(ws.cell(summary_row, 3).value),
            "waste_formula": clean(ws.cell(summary_row, 4).value),
            "status": "PASS" if cached_ok else "REVIEW",
        })

    total_process = sum(float(r["calculated_process_heat_15_200_PJ_per_year"]) for r in sector_reconciliation)
    total_waste = sum(float(r["calculated_waste_heat_15_200_PJ_per_year"]) for r in sector_reconciliation)
    total_process_all = sum(float(r["calculated_process_heat_all_temperature_PJ_per_year"]) for r in sector_reconciliation)
    total_waste_all = sum(float(r["calculated_waste_heat_all_temperature_PJ_per_year"]) for r in sector_reconciliation)
    cached_process_total, cached_waste_total = ws_values.cell(42, 3).value, ws_values.cell(42, 4).value
    total_cached_ok = cached_process_total is not None and cached_waste_total is not None and abs(float(cached_process_total) - total_process) < 1e-8 and abs(float(cached_waste_total) - total_waste) < 1e-8
    sector_reconciliation.append({
        "sector": "Total", "source_excel_row_start": 49, "source_excel_row_end": 264,
        "source_data_rows": len(source_rows), "distinct_process_product_groups": len(group_rows),
        "calculated_process_heat_all_temperature_PJ_per_year": f"{total_process_all:.9f}",
        "calculated_waste_heat_all_temperature_PJ_per_year": f"{total_waste_all:.9f}",
        "calculated_process_heat_15_200_PJ_per_year": f"{total_process:.9f}",
        "preview_process_heat_PJ_per_year": 1123,
        "process_heat_difference_vs_preview_PJ_per_year": f"{total_process - 1123:.9f}",
        "calculated_waste_heat_15_200_PJ_per_year": f"{total_waste:.9f}",
        "preview_waste_heat_PJ_per_year": 1130,
        "waste_heat_difference_vs_preview_PJ_per_year": f"{total_waste - 1130:.9f}",
        "cached_formula_process_heat_PJ_per_year": clean(cached_process_total),
        "cached_formula_waste_heat_PJ_per_year": clean(cached_waste_total),
        "process_formula": clean(ws.cell(42, 3).value),
        "waste_formula": clean(ws.cell(42, 4).value),
        "status": "PASS" if total_cached_ok else "REVIEW",
    })

    write_csv(OUT / "source-table-records.csv", [
        "record_id", "source_excel_row", "sector", "process_or_product_group",
        "process_heat_TJ_per_year", "process_heat_15_200C_TJ_per_year",
        "process_temperature_C_source_text", "process_medium",
        "waste_heat_TJ_per_year", "waste_heat_15_200C_TJ_per_year",
        "waste_temperature_C_source_text", "waste_medium",
        "process_data_reference", "production_statistics_reference", "qa_flags",
    ], source_rows)
    write_csv(OUT / "process-product-groups.csv", [
        "sector", "process_or_product_group", "source_row_count",
        "source_excel_row_start", "source_excel_row_end",
    ], group_rows)
    write_csv(OUT / "sector-summary-reconciliation.csv", [
        "sector", "source_excel_row_start", "source_excel_row_end", "source_data_rows",
        "distinct_process_product_groups", "calculated_process_heat_all_temperature_PJ_per_year",
        "calculated_waste_heat_all_temperature_PJ_per_year", "calculated_process_heat_15_200_PJ_per_year",
        "preview_process_heat_PJ_per_year", "process_heat_difference_vs_preview_PJ_per_year",
        "calculated_waste_heat_15_200_PJ_per_year", "preview_waste_heat_PJ_per_year",
        "waste_heat_difference_vs_preview_PJ_per_year", "cached_formula_process_heat_PJ_per_year",
        "cached_formula_waste_heat_PJ_per_year", "process_formula", "waste_formula", "status",
    ], sector_reconciliation)

    inventory["structured_transcription"] = {
        "source_data_rows": len(source_rows),
        "sector_row_counts": {sector: sum(1 for r in source_rows if r["sector"] == sector) for sector, *_ in SECTORS},
        "distinct_process_product_groups": len(group_rows),
        "outputs": ["source-table-records.csv", "process-product-groups.csv", "sector-summary-reconciliation.csv"],
        "method": "Source rows transcribed without changing values; blank continuation labels inherit the preceding process/product group; temperature ranges and dash markers remain source text.",
    }
    (OUT / "workbook-inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + chr(10), encoding="utf-8")
    (OUT / "WORKBOOK-INSPECTION.md").write_text(chr(10).join(inspection) + chr(10), encoding="utf-8")
    print(f"EU28 XLSX integrity verified: {SOURCE.stat().st_size} bytes, SHA-256 {source_hash}")
    print(f"Worksheets inventoried: {len(wb.worksheets)}")
    for item in inventory["sheets"]:
        print(f"- {item['title']}: {item['max_row']}x{item['max_column']}, {item['nonempty_cell_count']} non-empty cells")
    print(f"Structured source records: {len(source_rows)}")
    for row in sector_reconciliation:
        print(f"- {row['sector']}: {row['source_data_rows']} rows, {row['distinct_process_product_groups']} groups; process={row['calculated_process_heat_15_200_PJ_per_year']} PJ/a, waste={row['calculated_waste_heat_15_200_PJ_per_year']} PJ/a")
    print("Raw-grid exports, structured transcriptions, reconciliation and inventory written.")
    wb.close()
    wb_values.close()

if __name__ == "__main__":
    main()
