#!/usr/bin/env python3
"""Profile Zenodo 18755474 raw workbooks; preserve inputs and report chronology/units."""
from __future__ import annotations
import json, statistics
from collections import Counter
from datetime import date, datetime, time
import re
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.utils.datetime import from_excel, WINDOWS_EPOCH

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
UNIT_TOKENS = {"°C","C","K","Pa","kPa","bar","mbar","MPa","s","sec","min","kg/s","m/s","mm","m"}

def clean(value):
    if isinstance(value, (datetime, date, time)):
        return value.isoformat()
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(value)

def nonempty(value):
    return value is not None and str(value).strip() != ""

def parse_date(value):
    if isinstance(value, datetime):
        return value
    if isinstance(value, date):
        return datetime.combine(value, time.min)
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        try:
            converted = from_excel(value, epoch=WINDOWS_EPOCH)
            return converted if isinstance(converted, datetime) else None
        except (ValueError, OverflowError):
            return None
    if isinstance(value, str):
        try:
            return datetime.fromisoformat(value.strip())
        except ValueError:
            return None
    return None

def parse_time(value):
    if isinstance(value, time):
        return value
    if isinstance(value, datetime):
        return value.time()
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        try:
            converted = from_excel(value, epoch=WINDOWS_EPOCH)
            if isinstance(converted, datetime):
                return converted.time()
            if isinstance(converted, time):
                return converted
        except (ValueError, OverflowError):
            return None
    if isinstance(value, str):
        try:
            return time.fromisoformat(value.strip())
        except ValueError:
            return None
    return None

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
        if header_index is None:
            result["sheets"].append({"sheet_name":ws.title,"max_row":ws.max_row,"max_column":ws.max_column,"nonempty_row_count":0})
            continue

        raw_headers = rows[header_index]
        unit_index = None
        if header_index + 1 < len(rows):
            candidate = rows[header_index+1]
            tokens = {str(v).strip() for v in candidate if nonempty(v)}
            if tokens and tokens.issubset(UNIT_TOKENS | {"°C","°"}):
                unit_index = header_index+1
        data_start = unit_index+1 if unit_index is not None else header_index+1
        effective_columns = [j for j in range(max(len(r) for r in rows)) if any(j < len(r) and nonempty(r[j]) for r in rows)]
        last_effective = max(effective_columns) if effective_columns else -1
        headers = []
        seen = Counter()
        for j in range(last_effective+1):
            value = raw_headers[j] if j < len(raw_headers) else None
            name = str(value).strip() if nonempty(value) else f"column_{j+1}"
            seen[name] += 1
            headers.append(name if seen[name] == 1 else f"{name}_{seen[name]}")
        units = []
        for j in range(last_effective+1):
            v = rows[unit_index][j] if unit_index is not None and j < len(rows[unit_index]) else None
            units.append(str(v).strip() if nonempty(v) else None)

        data_rows = rows[data_start:]
        data_nonempty = [r for r in data_rows if any(nonempty(v) for v in r)]
        keys = [tuple(clean(v) for v in r[:last_effective+1]) for r in data_nonempty]
        duplicate_count = len(keys)-len(set(keys))
        column_profiles = []
        for j,name in enumerate(headers):
            vals = [r[j] for r in data_nonempty if j < len(r) and r[j] is not None]
            nums = [float(v) for v in vals if isinstance(v,(int,float)) and not isinstance(v,bool)]
            profile = {"column":name,"unit":units[j],"nonempty_count":len(vals)}
            if nums:
                profile.update({"numeric_count":len(nums),"min":min(nums),"max":max(nums),"mean":statistics.fmean(nums)})
            if nums and units[j] == "°C":
                extreme = [{"source_row_1based":data_start+i+1,"value":float(r[j])}
                           for i,r in enumerate(data_nonempty)
                           if j < len(r) and isinstance(r[j],(int,float)) and (float(r[j]) > 300 or float(r[j]) < -50)]
                profile["extreme_temperature_candidates_gt300_or_lt_minus50_C"] = extreme
            if nums and "pa" in name.lower():
                profile["negative_pressure_reading_count"] = sum(1 for r in data_nonempty if j < len(r) and isinstance(r[j],(int,float)) and float(r[j]) < 0)
            column_profiles.append(profile)

        lower = [h.strip().lower() for h in headers]
        date_idx = next((i for i,h in enumerate(lower) if h in {"datum","date","datetime","timestamp"}),None)
        time_idx = next((i for i,h in enumerate(lower) if h in {"čas","cas","time","clock"}),None)
        timestamps = []
        if date_idx is not None:
            for r in data_nonempty:
                d = parse_date(r[date_idx]) if date_idx < len(r) else None
                if d is None:
                    continue
                if time_idx is not None:
                    t = parse_time(r[time_idx]) if time_idx < len(r) else None
                    if t is None:
                        continue
                    d = datetime.combine(d.date(),t)
                timestamps.append(d)
        deltas = [(b-a).total_seconds() for a,b in zip(timestamps,timestamps[1:])]
        positive = [x for x in deltas if x > 0]
        timestamp_stats = None
        if timestamps:
            timestamp_stats = {
                "count":len(timestamps),
                "missing_timestamp_row_count":len(data_nonempty)-len(timestamps),
                "first":min(timestamps).isoformat(),
                "last":max(timestamps).isoformat(),
                "duplicate_timestamp_count":len(timestamps)-len(set(timestamps)),
                "nonmonotonic_step_count":sum(1 for x in deltas if x < 0),
                "zero_step_count":sum(1 for x in deltas if x == 0),
                "positive_step_min_seconds":min(positive) if positive else None,
                "positive_step_median_seconds":statistics.median(positive) if positive else None,
                "positive_step_max_seconds":max(positive) if positive else None,
            }

        metadata_kv = []
        if ws.title.strip().upper() == "METADATA":
            for r in rows:
                vals = [str(v).strip() for v in r if nonempty(v)]
                if len(vals) < 2:
                    continue
                key, value = vals[0], vals[1]
                if key.lower() in {"orcid","email","e-mail","name"} or "@" in value or re.fullmatch(r"\\d{4}-\\d{4}-\\d{4}-\\d{4}", value):
                    continue
                metadata_kv.append({"field":key,"value":value})

        result["sheets"].append({
            "sheet_name":ws.title,
            "max_row_including_formatting":ws.max_row,
            "max_column_including_formatting":ws.max_column,
            "nonempty_row_count":len(nonempty_rows),
            "header_row_1based":header_index+1,
            "unit_row_1based":unit_index+1 if unit_index is not None else None,
            "effective_column_count":len(effective_columns),
            "formatted_but_empty_trailing_columns":max(0,ws.max_column-last_effective-1),
            "headers":headers,
            "units":units,
            "nonempty_data_rows":len(data_nonempty),
            "duplicate_full_row_count":duplicate_count,
            "formula_cell_count":formula_count,
            "timestamp_stats":timestamp_stats,
            "columns":column_profiles,
            "metadata_fields":metadata_kv,
            "preview_rows":[[clean(v) for v in r[:min(last_effective+1,12)]] for r in rows[:5]]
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
            start = text.find("{")
            if start < 0:
                raise ValueError(f"No JSON object found in configuration file: {name}")
            config = json.loads(text[start:])
            profiles.append({
                "file":name,"bytes":path.stat().st_size,"format":"json_text",
                "r_list_count":len(config.get("r_list",[])),
                "r_list":config.get("r_list",[]),"cases":config.get("cases",[])
            })

    total_sheets = sum(len(x.get("sheets",[])) for x in profiles)
    total_data_rows = sum(sh.get("nonempty_data_rows",0) for x in profiles for sh in x.get("sheets",[]))
    summary = {
        "status":"PROFILED",
        "zenodo_record":"18755474",
        "source":"Daxner et al. dataset deposit, published 2 March 2026",
        "expected_files":len(EXPECTED),
        "profiled_files":len(profiles),
        "total_bytes":sum(x["bytes"] for x in profiles),
        "workbook_sheet_count":total_sheets,
        "nonempty_data_rows_across_sheets_including_metadata":total_data_rows,
        "raw_files_modified":False,
        "workbooks":profiles,
        "scientific_boundary":"Structural and timestamp profiling only; not sensor calibration, physical plausibility, fouling-model reproduction or refinery validation."
    }
    (OUT/"workbook-profile.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines = [
        "# Zenodo 18755474 — raw workbook structural and timestamp profile","",
        "- Source record: https://zenodo.org/records/18755474",
        "- Dataset publication date: 2 March 2026; data collection dates on record: 1 October 2024 to 29 November 2025.",
        f"- Files profiled: {len(profiles)} (7 XLSX workbooks + 1 JSON configuration text); workbook sheets: {total_sheets}.",
        "- Raw files were not modified. Email and ORCID fields from metadata sheets are intentionally omitted from this report.",
        "",
        "## Workbook inventory",""
    ]
    for item in profiles:
        lines.append(f"### {item['file']}")
        if "sheets" not in item:
            lines.append(f"- JSON configuration; {item['r_list_count']} radius values; cases: " + "; ".join(c['name'] for c in item['cases']))
            lines.append("")
            continue
        for sh in item["sheets"]:
            ts = sh.get("timestamp_stats")
            ts_text = f"; time range {ts['first']} to {ts['last']}; median positive sampling step {ts['positive_step_median_seconds']} s; duplicate timestamps {ts['duplicate_timestamp_count']}; non-monotonic steps {ts['nonmonotonic_step_count']}" if ts else ""
            lines.append(f"- {sh['sheet_name']}: {sh['nonempty_data_rows']} nonempty data rows, {sh['effective_column_count']} effective columns, {sh['formatted_but_empty_trailing_columns']} trailing formatted-empty columns, {sh['formula_cell_count']} formulas, {sh['duplicate_full_row_count']} duplicate full rows{ts_text}.")
            if sh.get("units") and any(sh["units"]):
                lines.append("- Units row: " + ", ".join(f"{h}={u}" for h,u in zip(sh["headers"],sh["units"]) if u))
            if sh.get("metadata_fields"):
                lines.append("- Metadata fields: " + "; ".join(f"{x['field']}={x['value']}" for x in sh["metadata_fields"][:12]))
            cols = [c for c in sh.get("columns",[]) if c.get("numeric_count")]
            if cols:
                lines.append("- Numeric ranges: " + "; ".join(f"{c['column']} [{c.get('unit') or 'unit not stated'}]: {c['min']} to {c['max']}" for c in cols[:12]))
        lines.append("")
    lines += [
        "## Interpretation boundary","",
        "The workbook structure contains multiple date/session sheets and time-stamped measurements. The profile is not yet a harmonized time series: sheet-specific clocks, sampling intervals, missing intervals, channel identity, sensor calibration and operating conditions must be reconciled before merging. Do not infer the meaning of SS/TS or the units of pressure channel Pa [219] beyond the literal workbook label until the paper or metadata confirms them.",
        ""
    ]
    (OUT/"WORKBOOK-PROFILE.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"Profiled {len(profiles)} files and {total_sheets} sheets; {total_data_rows} nonempty sheet rows; raw inputs unchanged.")

if __name__ == "__main__":
    main()
