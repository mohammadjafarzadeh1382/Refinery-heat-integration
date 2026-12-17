#!/usr/bin/env python3
"""Profile and export Zenodo 18755474 workbooks without altering raw inputs."""
from __future__ import annotations
import csv, json, re, statistics
from collections import Counter
from datetime import date, datetime, time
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

def write_dict_csv(path: Path, fields: list[str], records: list[dict]):
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)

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
                profile["extreme_temperature_candidates_gt300_or_lt_minus50_C"] = [
                    {"source_row_1based":data_start+i+1,"value":float(r[j])}
                    for i,r in enumerate(data_nonempty)
                    if j < len(r) and isinstance(r[j],(int,float)) and (float(r[j]) > 300 or float(r[j]) < -50)
                ]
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
                if key.lower() in {"orcid","email","e-mail","name"} or "@" in value or re.fullmatch(r"\d{4}-\d{4}-\d{4}-\d{4}", value):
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
            "headers":headers,"units":units,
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

def extract_time_series(path: Path, kind: str) -> tuple[list[dict], int, list[dict]]:
    wb = load_workbook(path, read_only=True, data_only=True)
    output, missing_values, unmapped = [], 0, []
    for ws in wb.worksheets:
        rows = list(ws.iter_rows(values_only=True))
        header_index = next((i for i,r in enumerate(rows) if any(str(v).strip().lower() in {"datum","date","datetime","timestamp"} for v in r if nonempty(v))),None)
        if header_index is None:
            continue
        header = rows[header_index]
        date_idx = next(i for i,v in enumerate(header) if nonempty(v) and str(v).strip().lower() in {"datum","date","datetime","timestamp"})
        time_idx = next((i for i,v in enumerate(header) if nonempty(v) and str(v).strip().lower() in {"čas","cas","time","clock"}),None)
        unit_index = None
        if header_index+1 < len(rows):
            tokens={str(v).strip() for v in rows[header_index+1] if nonempty(v)}
            if tokens and tokens.issubset(UNIT_TOKENS | {"°C","°"}):
                unit_index=header_index+1
        start = unit_index+1 if unit_index is not None else header_index+1
        units = rows[unit_index] if unit_index is not None else ()
        measurement_cols=[]
        for j,v in enumerate(header):
            if j in {date_idx,time_idx} or not nonempty(v):
                continue
            unit = units[j] if j < len(units) and nonempty(units[j]) else ("Pa" if "pa" in str(v).lower() else None)
            if kind=="temperature" and unit=="°C":
                measurement_cols.append((j,str(v).strip(),unit))
            elif kind=="pressure" and "pa" in str(v).lower():
                measurement_cols.append((j,str(v).strip(),unit or "Pa (header label)"))
        for ri,row in enumerate(rows[start:],start=start):
            if not any(nonempty(v) for v in row):
                continue
            d=parse_date(row[date_idx]) if date_idx<len(row) else None
            t=parse_time(row[time_idx]) if time_idx is not None and time_idx<len(row) else None
            stamp=datetime.combine(d.date(),t) if d is not None and time_idx is not None and t is not None else (d if d is not None and time_idx is None else None)
            for j,channel,unit in measurement_cols:
                value=row[j] if j<len(row) else None
                is_numeric = isinstance(value,(int,float)) and not isinstance(value,bool)
                if not is_numeric:
                    missing_values+=1
                flag="none" if is_numeric else "missing_numeric_value"
                if is_numeric and kind=="pressure" and float(value)<0:
                    flag="negative_pressure_reading_preserve_and_review"
                if is_numeric and kind=="temperature" and (float(value)>300 or float(value)<-50):
                    flag="extreme_temperature_candidate_preserve_and_review"
                if stamp is None:
                    flag = flag + ";missing_timestamp" if flag!="none" else "missing_timestamp"
                output.append({
                    "source_file":path.name,"sheet_name":ws.title,"source_row_1based":ri+1,
                    "timestamp":stamp.isoformat() if stamp else "",
                    "raw_date":clean(row[date_idx]) if date_idx<len(row) else "",
                    "raw_time":clean(row[time_idx]) if time_idx is not None and time_idx<len(row) else "",
                    "channel":channel,"value":float(value) if is_numeric else "",
                    "value_raw":clean(value),"unit":unit or "unit_not_stated",
                    "quality_flag":flag
                })
            # Values beyond the declared channel range are recorded separately, never treated as channels.
            if kind=="temperature":
                for j in range(8,len(row)):
                    if j<len(header) and nonempty(header[j]):
                        continue
                    if j<len(row) and isinstance(row[j],(int,float)) and not isinstance(row[j],bool):
                        unmapped.append({"source_file":path.name,"sheet_name":ws.title,"source_row_1based":ri+1,"column_index_1based":j+1,"value":float(row[j]),"reason":"numeric value outside named temperature channels"})
    wb.close()
    return output, missing_values, unmapped

def export_sensitivity(path: Path) -> list[dict]:
    wb_v=load_workbook(path,read_only=True,data_only=True)
    wb_f=load_workbook(path,read_only=True,data_only=False)
    cells=[]
    for ws in wb_v.worksheets:
        if ws.title.strip().upper()=="METADATA":
            continue
        wf=wb_f[ws.title]
        for row in range(1,max(ws.max_row or 0,wf.max_row or 0)+1):
            for col in range(1,max(ws.max_column or 0,wf.max_column or 0)+1):
                v=ws.cell(row,col).value
                formula=wf.cell(row,col).value
                if v is None and not (isinstance(formula,str) and formula.startswith("=")):
                    continue
                cells.append({
                    "sheet":ws.title,"cell":ws.cell(row,col).coordinate,
                    "value_or_cached_value":clean(v),
                    "formula_or_source_value":clean(formula),
                    "is_formula":isinstance(formula,str) and formula.startswith("=")
                })
    wb_v.close();wb_f.close()
    return cells

def main():
    missing = [name for name in EXPECTED if not (RAW/name).is_file()]
    if missing:
        raise SystemExit("Missing expected raw files: " + ", ".join(missing))
    OUT.mkdir(parents=True, exist_ok=True)
    profiles=[]
    for name in EXPECTED:
        path=RAW/name
        if path.suffix.lower()==".xlsx":
            profiles.append(profile_workbook(path))
        else:
            text=path.read_text(encoding="utf-8-sig")
            start=text.find("{")
            if start<0:
                raise ValueError(f"No JSON object found in configuration file: {name}")
            config=json.loads(text[start:])
            profiles.append({"file":name,"bytes":path.stat().st_size,"format":"json_text","r_list_count":len(config.get("r_list",[])),"r_list":config.get("r_list",[]),"cases":config.get("cases",[])})

    pressure_rows, pressure_missing, pressure_unmapped = [],0,[]
    temperature_rows, temperature_missing, temperature_unmapped = [],0,[]
    for name in EXPECTED:
        path=RAW/name
        if path.suffix.lower()!=".xlsx" or "Sensitivity analysis" in name:
            continue
        kind="temperature" if "temperatures" in name.lower() else "pressure"
        data, missing_values, unmapped=extract_time_series(path,kind)
        if kind=="pressure":
            pressure_rows.extend(data);pressure_missing+=missing_values;pressure_unmapped.extend(unmapped)
        else:
            temperature_rows.extend(data);temperature_missing+=missing_values;temperature_unmapped.extend(unmapped)

    fields=["source_file","sheet_name","source_row_1based","timestamp","raw_date","raw_time","channel","value","value_raw","unit","quality_flag"]
    write_dict_csv(OUT/"pressure-drop-observations.csv",fields,pressure_rows)
    write_dict_csv(OUT/"temperature-observations.csv",fields,temperature_rows)
    grouped={}
    for rec in pressure_rows+temperature_rows:
        key=(rec["source_file"],rec["sheet_name"],rec["channel"],rec["unit"])
        grouped.setdefault(key,[]).append(rec)
    session_summary=[]
    for (source_file,sheet_name,channel,unit),items in grouped.items():
        numeric=[float(x["value"]) for x in items if x["value"]!=""]
        stamps=[datetime.fromisoformat(x["timestamp"]) for x in items if x["timestamp"]]
        ordered=sorted(stamps)
        steps=[(b-a).total_seconds() for a,b in zip(ordered,ordered[1:])]
        positive=[x for x in steps if x>0]
        session_summary.append({
            "source_file":source_file,"sheet_name":sheet_name,"channel":channel,"unit":unit,
            "records_including_missing":len(items),"numeric_value_count":len(numeric),
            "missing_numeric_count":len(items)-len(numeric),
            "timestamp_missing_count":sum(1 for x in items if not x["timestamp"]),
            "minimum":min(numeric) if numeric else "","maximum":max(numeric) if numeric else "",
            "mean":statistics.fmean(numeric) if numeric else "",
            "median":statistics.median(numeric) if numeric else "",
            "negative_value_count":sum(1 for x in numeric if x<0),
            "extreme_temperature_count":sum(1 for x in numeric if unit=="°C" and (x>300 or x< -50)),
            "first_timestamp":min(stamps).isoformat() if stamps else "",
            "last_timestamp":max(stamps).isoformat() if stamps else "",
            "median_positive_sampling_step_seconds":statistics.median(positive) if positive else ""
        })
    write_dict_csv(OUT/"session-summary.csv",list(session_summary[0].keys()) if session_summary else [],session_summary)
    sensitivity=export_sensitivity(RAW/"2025_11_Raw_data_Sensitivity analysis.xlsx")
    write_dict_csv(OUT/"sensitivity-cell-audit.csv",["sheet","cell","value_or_cached_value","formula_or_source_value","is_formula"],sensitivity)
    write_dict_csv(OUT/"unmapped-temperature-cells.csv",["source_file","sheet_name","source_row_1based","column_index_1based","value","reason"],temperature_unmapped)

    sheets=[sh for w in profiles for sh in w.get("sheets",[]) if sh.get("timestamp_stats")]
    timestamp_missing=sum(sh["timestamp_stats"]["missing_timestamp_row_count"] for sh in sheets)
    duplicates=sum(sh["timestamp_stats"]["duplicate_timestamp_count"] for sh in sheets)
    nonmonotonic=sum(sh["timestamp_stats"]["nonmonotonic_step_count"] for sh in sheets)
    negative_pressure=sum(1 for r in pressure_rows if "negative_pressure" in r["quality_flag"])
    extreme_temp=sum(1 for r in temperature_rows if "extreme_temperature" in r["quality_flag"])
    temperature_numeric=sum(1 for r in temperature_rows if r["value"]!="")
    total_sheets=sum(len(w.get("sheets",[])) for w in profiles)
    total_data_rows=sum(sh.get("nonempty_data_rows",0) for w in profiles for sh in w.get("sheets",[]))
    sensitivity_formula_count=sum(1 for x in sensitivity if x["is_formula"])
    model_config=next(x for x in profiles if x.get("format")=="json_text")
    model_radius_count=len(model_config.get("r_list",[]))
    model_case_count=len(model_config.get("cases",[]))
    expected = {
        "pressure_records":50900,"temperature_records_including_missing":86454,
        "temperature_numeric_values":86383,"missing_temperature_values":71,
        "missing_timestamps":11,"negative_pressure_values":70,
        "extreme_temperature_candidates":2,"unmapped_temperature_cells":2,
        "sensitivity_cells":554,"sensitivity_formula_cells":27,
        "workbook_sheets":36,"nonempty_sheet_rows":63095,
        "missing_pressure_values":0,"duplicate_timestamps":0,
        "nonmonotonic_timestamp_steps":0,"profiled_files":8,
        "model_radius_count":13,"model_case_count":2
    }
    observed = {
        "pressure_records":len(pressure_rows),"temperature_records_including_missing":len(temperature_rows),
        "temperature_numeric_values":temperature_numeric,"missing_temperature_values":temperature_missing,
        "missing_timestamps":timestamp_missing,"negative_pressure_values":negative_pressure,
        "extreme_temperature_candidates":extreme_temp,"unmapped_temperature_cells":len(temperature_unmapped),
        "sensitivity_cells":len(sensitivity),"sensitivity_formula_cells":sensitivity_formula_count,
        "workbook_sheets":total_sheets,"nonempty_sheet_rows":total_data_rows,
        "missing_pressure_values":pressure_missing,"duplicate_timestamps":duplicates,
        "nonmonotonic_timestamp_steps":nonmonotonic,"profiled_files":len(profiles),
        "model_radius_count":model_radius_count,"model_case_count":model_case_count
    }
    failed = {k:{"expected":v,"observed":observed.get(k)} for k,v in expected.items() if observed.get(k)!=v}
    if failed:
        raise AssertionError("Immutable-version data profile changed; review source update: "+json.dumps(failed))
    checks = {k:"PASS" for k in expected}
    summary={
        "status":"PASS_WITH_REVIEW_FLAGS",
        "expected_counts":expected,
        "observed_counts":observed,
        "checks":checks,
        "zenodo_record":"18755474",
        "expected_files":len(EXPECTED),"profiled_files":len(profiles),
        "workbook_sheet_count":total_sheets,
        "nonempty_sheet_rows_including_metadata_and_sensitivity":total_data_rows,
        "pressure_drop_observations":len(pressure_rows),
        "temperature_channel_records_including_missing":len(temperature_rows),
        "temperature_numeric_observations":temperature_numeric,
        "missing_numeric_pressure_values":pressure_missing,
        "missing_numeric_temperature_values":temperature_missing,
        "missing_timestamps_across_time_series_sheets":timestamp_missing,
        "duplicate_timestamps_across_sheets":duplicates,
        "nonmonotonic_timestamp_steps":nonmonotonic,
        "negative_pressure_readings":negative_pressure,
        "extreme_temperature_candidates_gt300_or_lt_minus50_C":extreme_temp,
        "unmapped_numeric_temperature_cells":len(temperature_unmapped),
        "sensitivity_nonempty_cells":len(sensitivity),
        "raw_files_modified":False,
        "normalized_exports":{
            "pressure":"pressure-drop-observations.csv",
            "temperature":"temperature-observations.csv",
            "sensitivity":"sensitivity-cell-audit.csv",
            "unmapped_temperature_cells":"unmapped-temperature-cells.csv",
            "session_summary":"session-summary.csv"
        },
        "workbooks":profiles,
        "scientific_boundary":"Timestamped experimental measurements from the Mokrá cement plant test device; not refinery historian data. Normalized exports preserve source file/sheet/row provenance and do not impute or delete flagged values."
    }
    (OUT/"workbook-profile.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (OUT/"validation-summary.json").write_text(json.dumps({"status":summary["status"],"expected_counts":expected,"observed_counts":observed,"checks":checks,"review_flags":{"negative_pressure":negative_pressure,"extreme_temperature":extreme_temp,"missing_temperature_values":temperature_missing,"missing_timestamps":timestamp_missing,"unmapped_temperature_cells":len(temperature_unmapped)}},indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=[
        "# Zenodo 18755474 — raw workbook profile and normalized exports","",
        "- Source record: https://zenodo.org/records/18755474",
        "- Data collection dates on record: 1 October 2024 to 29 November 2025.",
        f"- Files profiled: {len(profiles)}; workbook sheets: {total_sheets}; nonempty sheet rows including metadata/sensitivity: {total_data_rows}.",
        f"- Exported {len(pressure_rows)} pressure-drop channel records and {len(temperature_rows)} temperature-channel records (including missing values); numeric temperature values: {temperature_numeric}.",
        f"- Timestamp rows missing: {timestamp_missing}; duplicate timestamps: {duplicates}; non-monotonic steps: {nonmonotonic}.",
        f"- Negative pressure readings: {negative_pressure}; extreme temperature candidates: {extreme_temp}; unmapped numeric temperature cells: {len(temperature_unmapped)}.",
        "- Raw workbooks were not modified; exports preserve source file, sheet and Excel row number. Missing numeric cells are retained as blank values with explicit flags.",
        "- Per-session min/max/mean/median, negative counts and sampling intervals are in session-summary.csv.",
        "",
        "## Measurement structure","",
        "Pressure-drop workbooks contain 14 session sheets with a median sampling interval of 1 second. Temperature workbooks contain 13 session sheets, with 1-second sampling in the earliest sessions and 10-second sampling in later sessions. Each session remains separate; no cross-session interpolation or joining is performed.",
        "",
        "## Quality flags","",
        f"- {negative_pressure} negative values occur in the pressure-drop channel labelled Pa [219], all in SS long-term sessions. They are retained and flagged; sensor zero offset / baseline and meaning of the channel need confirmation.",
        "- Two temperature values exceed 300°C: 32,281.5859°C in SS channel 9 (source row 1660) and 510.3583°C in SS channel 8 (source row 4125). Both are retained and flagged as extreme candidates, not automatically deleted.",
        f"- {timestamp_missing} temperature rows have no complete timestamp; the associated measurement values remain in the normalized export with a missing_timestamp flag.",
        f"- {len(temperature_unmapped)} numeric values occur outside named temperature-channel columns; they are isolated in unmapped-temperature-cells.csv and excluded from the named-channel export.",
        "- No duplicate timestamps or non-monotonic timestamp steps were found within individual session sheets.",
        "",
        "## Sensitivity workbook","",
        f"- Sensitivity workbook nonempty cells exported: {len(sensitivity)}. List1 contains 27 formula cells. Its unit row labels particle radius in mm and m and selected critical-velocity outputs in m/s.",
        "- List2 columns are density, cap force, temperature, z0, Hamaker and speed; units are not stated in that sheet and must be obtained from the paper/model documentation.",
        "",
        "## Interpretation boundary","",
        "This is not yet a physical validation. SS/TS channel meanings, pressure sensor calibration, test operating conditions, particle loading, gas flow rate, baseline/cleaning events and the model equations must be reconciled before estimating fouling rates or critical velocity. The observed pressure levels rise across some dated sessions, but this alone does not establish a fouling trajectory because operating conditions and cleaning history are not yet controlled."
    ]
    (OUT/"WORKBOOK-PROFILE.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"Profiled {len(profiles)} files; exported {len(pressure_rows)} pressure and {len(temperature_rows)} temperature observations; {negative_pressure} negative pressure and {extreme_temp} extreme temperature flags.")

if __name__=="__main__":
    main()
