#!/usr/bin/env python3
"""Non-destructive inventory and raw-grid export of the original EU28 XLSX."""
from __future__ import annotations

import csv
import hashlib
import json
import re
import zipfile
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "datasets" / "recovered-public" / "eu28-industrial-process-waste-heat.xlsx"
OUT = ROOT / "datasets" / "EU28-industrial-waste-heat-2020" / "processed"
EXPECTED_BYTES = 83341
EXPECTED_SHA256 = "c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e"


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_slug(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "sheet"


def clean(value):
    if value is None:
        return ""
    if hasattr(value, "isoformat"):
        return value.isoformat()
    return str(value)


def main() -> None:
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
    inventory = {
        "source_file": "datasets/recovered-public/eu28-industrial-process-waste-heat.xlsx",
        "source_bytes": SOURCE.stat().st_size,
        "source_sha256": source_hash,
        "workbook_properties": {
            "creator": wb.properties.creator,
            "title": wb.properties.title,
            "subject": wb.properties.subject,
            "description": wb.properties.description,
            "created": clean(wb.properties.created),
            "modified": clean(wb.properties.modified),
        },
        "sheet_count": len(wb.worksheets),
        "sheets": [],
    }
    inspection = [
        "# EU28 workbook inspection",
        "",
        f"- Original file: `{inventory['source_file']}`",
        f"- Bytes: {inventory['source_bytes']}",
        f"- SHA-256: `{source_hash}`",
        f"- Worksheets: {len(wb.worksheets)}",
        "- Export method: non-destructive raw cell-grid CSV; original workbook unchanged.",
        "- Formulas are preserved as formula strings. No formulas are evaluated or recalculated.",
        "",
    ]
    used_slugs = set()
    for index, ws in enumerate(wb.worksheets, start=1):
        slug = safe_slug(ws.title)
        if slug in used_slugs:
            slug = f"{slug}-{index}"
        used_slugs.add(slug)
        export_path = OUT / f"raw-grid-{index:02d}-{slug}.csv"
        nonempty = 0
        formula_cells = []
        nonempty_rows = 0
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
                    if isinstance(value, str) and value.startswith("="):
                        if len(formula_cells) < 100:
                            formula_cells.append({"cell": f"{get_column_letter(col_idx)}{row_idx}", "formula": value})
                writer.writerow([row_idx] + [clean(value) for value in values])
                if row_idx <= 12:
                    first_rows.append([clean(value) for value in values[:15]])
        item = {
            "index": index,
            "title": ws.title,
            "state": ws.sheet_state,
            "max_row": ws.max_row,
            "max_column": ws.max_column,
            "nonempty_cell_count": nonempty,
            "nonempty_row_count": nonempty_rows,
            "merged_ranges": [str(r) for r in ws.merged_cells.ranges],
            "freeze_panes": str(ws.freeze_panes) if ws.freeze_panes else None,
            "auto_filter": ws.auto_filter.ref,
            "formula_count_sample_capped_at_100": len(formula_cells),
            "formula_examples": formula_cells[:20],
            "export": str(export_path.relative_to(ROOT)).replace("\\", "/"),
            "export_data_rows": ws.max_row,
        }
        inventory["sheets"].append(item)
        inspection.extend([
            f"## Sheet {index}: {ws.title}",
            "",
            f"- State: {ws.sheet_state}",
            f"- Dimensions: {ws.max_row} rows × {ws.max_column} columns",
            f"- Non-empty cells: {nonempty}",
            f"- Non-empty rows: {nonempty_rows}",
            f"- Merged ranges: {', '.join(item['merged_ranges']) if item['merged_ranges'] else 'none'}",
            f"- Freeze panes: {item['freeze_panes'] or 'none'}",
            f"- Auto-filter: {item['auto_filter'] or 'none'}",
            f"- Raw-grid export: `{item['export']}`",
            "- First rows (up to 15 columns; blank cells retained):",
            "",
            "```json",
            json.dumps(first_rows, ensure_ascii=False, indent=2),
            "```",
            "",
        ])
    (OUT / "workbook-inventory.json").write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    (OUT / "WORKBOOK-INSPECTION.md").write_text("\\n".join(inspection), encoding="utf-8")
    print(f"EU28 XLSX integrity verified: {SOURCE.stat().st_size} bytes, SHA-256 {source_hash}")
    print(f"Worksheets inventoried: {len(wb.worksheets)}")
    for item in inventory["sheets"]:
        print(f"- {item['title']}: {item['max_row']}x{item['max_column']}, {item['nonempty_cell_count']} non-empty cells")
    print("Raw-grid exports, workbook-inventory.json and WORKBOOK-INSPECTION.md written.")
    wb.close()


if __name__ == "__main__":
    main()
