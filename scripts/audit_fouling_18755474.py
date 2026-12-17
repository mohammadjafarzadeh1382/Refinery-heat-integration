#!/usr/bin/env python3
"""Profile the eight archived files in Zenodo record 18755474 without altering raw data."""
from __future__ import annotations
import json, statistics
from collections import Counter
from datetime import date, datetime
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path("datasets/open-data-2022-plus")
RAW = ROOT / "raw/18755474"
OUT = ROOT / "validation/18755474"
EXPECTED = [
    "2024_10_Raw_data_SS_pressure drop_short-term.xlsx",
    "2024_11_Raw_data_SS_pressure drop_long-term.xlsx",
    "2024_11_Raw_data_SS_temperatures_long-term.xlsx",
    "2024_11_Raw_data_TS_pressure drop_long-term.xlsx",
    "2024_11_Raw_data_TS_pressure drop_short-term.xlsx",
    "2024_11_Raw_data_TS_temperatures_long-term.xlsx",
    "2025_08_Raw_data_configuration for mathematical model.txt",
    "2025_11_Raw_data_Sensitivity analysis.xlsx",
]

def clean(value):
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)

def nonempty(value):
    return value is not None and str(value).strip() != ""

def profile_workbook(path: Path) -> dict:
    wb_values = load_workbook(path, read_only=True, data_only=True)
    wb_formulas = load_workbook(path, read_only=True, data_only=False)
    result = {"file": path.name, "bytes": path.stat().st_size, "sheets": []}
    for ws in wb_values.worksheets:
        wsf = wb_formulas[ws.title]
        rows = list(ws.iter_rows(values_only=True))
        formula_count = sum(1 for row in wsf.iter_rows() for cell in row if isinstance(cell.value, str) and cell.value.startswith("="))
        nonempty_rows = [i for i,row in enumerate(rows) if any(nonempty(v) for v in row)]
        header_index = next((i for i in nonempty_rows if sum(nonempty(v) for v in rows[i]) >= 2), nonempty_rows[0] if nonempty_rows else None)
        headers = []
        numeric = {}
        date_columns = {}
        duplicate_count = 0
        if header_index is not None:
            raw_headers = rows[header_index]
            headers = [str(v).strip() if nonempty(v) else f"column_{j+1}" for j,v in enumerate(raw_headers)]
            seen = Counter()
            headers = [h if seen.update([h]) is None and seen[h] == 1 else f"{h}_{seen[h]}" for h in headers]
            for j,h in enumerate(headers):
                vals = [row[j] for row in rows[header_index+1:] if j < len(row) and row[j] is not None]
                nums = [float(v) for v in vals if isinstance(v,(int,float)) and not isinstance(v,bool)]
                if nums:
                    numeric[h] = {
                        "count": len(nums), "min": min(nums), "max": max(nums),
                        "mean": statistics.fmean(nums)
                    }
                if any(token in h.lower() for token in ("time","date","timestamp")):
                    parsed = [clean(v) for v in vals if isinstance(v,(datetime,date))]
                    date_columns[h] = {"datetime_value_count":len(parsed),"first":min(parsed) if parsed else None,"last":max(parsed) if parsed else None}
            data_rows = rows[header_index+1:]
            keys = [tuple(clean(v) for v in row) for row in data_rows if any(nonempty(v) for v in row)]
            duplicate_count = len(keys)-len(set(keys))
        else:
            data_rows = []
        result["sheets"].append({
            "sheet_name": ws.title,
            "max_row": ws.max_row,
            "max_column": ws.max_column,
            "nonempty_row_count": len(nonempty_rows),
            "header_row_1based": header_index+1 if header_index is not None else None,
            "headers": headers,
            "nonempty_data_rows_after_header": sum(1 for row in data_rows if any(nonempty(v) for v in row)),
            "duplicate_full_row_count": duplicate_count,
            "formula_cell_count": formula_count,
            "numeric_columns": numeric,
            "date_columns": date_columns,
            "preview_rows": [[clean(v) for v in row] for row in rows[:8]]
        })
    wb_values.close()
    wb_formulas.close()
    return result

def main():
    missing = [name for name in EXPECTED if not (RAW/name).is_file()]
    if missing:
        raise SystemExit("Missing expected raw files: " + ", ".join(missing))
    OUT.mkdir(parents=True, exist_ok=True)
    profiles = []
    for name in EXPECTED:
        path = RAW/name
        if path.suffix.lower() == ".xlsx":
            profiles.append(profile_workbook(path))
        else:
            text = path.read_text(encoding="utf-8-sig")
            json_start = text.find("{")
            if json_start < 0:
                raise ValueError(f"No JSON object found in configuration file: {name}")
            config = json.loads(text[json_start:])
            profiles.append({
                "file": name, "bytes": path.stat().st_size, "format": "json_text",
                "r_list_count": len(config.get("r_list", [])),
                "r_list": config.get("r_list", []),
                "cases": config.get("cases", [])
            })
    summary = {
        "status": "PROFILED",
        "zenodo_record": "18755474",
        "source": "Daxner et al. dataset deposit, published 2 March 2026",
        "expected_files": len(EXPECTED),
        "profiled_files": len(profiles),
        "total_bytes": sum(x["bytes"] for x in profiles),
        "raw_files_modified": False,
        "workbooks": profiles,
        "scientific_boundary": "Metadata and structural profiling only; not yet a physical plausibility, sensor-calibration, fouling-model or industrial-refinery validation."
    }
    (OUT/"workbook-profile.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines = [
        "# Zenodo 18755474 — raw workbook structural profile", "",
        "- Source record: https://zenodo.org/records/18755474",
        "- Dataset publication date: 2 March 2026.",
        "- Data collection dates on record: 1 October 2024 to 29 November 2025.",
        "- Files profiled: 8 (7 XLSX workbooks + 1 JSON configuration text file).",
        "- Raw files were not modified.",
        "",
        "## Workbook inventory", ""
    ]
    for item in profiles:
        lines.append(f"### {item['file']}")
        if "sheets" not in item:
            lines.append(f"- JSON configuration; {item['r_list_count']} radius values; {len(item['cases'])} temperature cases.")
            lines.append("")
            continue
        for sh in item["sheets"]:
            lines.append(f"- Sheet: {sh['sheet_name']}; dimensions {sh['max_row']} × {sh['max_column']}; nonempty rows {sh['nonempty_row_count']}; data rows after candidate header {sh['nonempty_data_rows_after_header']}; formulas {sh['formula_cell_count']}; duplicate full rows {sh['duplicate_full_row_count']}.")
            lines.append(f"- Candidate headers: {', '.join(sh['headers'])}")
            lines.append("")
    lines += [
        "## Interpretation boundary",
        "",
        "This is a structural inventory only. Candidate headers and row counts must be reviewed before assigning units, interpreting tube-side/shell-side abbreviations, joining short- and long-term tests, or deriving fouling rates. The workbook profile does not validate sensors, experimental boundary conditions, repeatability, uncertainty or transferability to refinery service.",
        ""
    ]
    (OUT/"WORKBOOK-PROFILE.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"Profiled {len(profiles)} files; raw inputs unchanged; report at {OUT}")

if __name__ == "__main__":
    main()
