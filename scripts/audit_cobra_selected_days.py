from __future__ import annotations

import csv
import hashlib
import math
import re
import statistics
import zipfile
from collections import Counter
from datetime import datetime
from io import BytesIO, StringIO
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "datasets/open-data-2022-plus/raw/15862451"
OUT = ROOT / "datasets/open-data-2022-plus/validation/15862451"
ZIP_NAMES = ["CoBra20241125.zip", "CoBra20250217.zip", "CoBra20250218.zip"]
TIME_FORMATS = [
    "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M:%S.%f",
    "%d.%m.%Y %H:%M:%S", "%d.%m.%Y %H:%M:%S.%f",
    "%d/%m/%Y %H:%M:%S", "%m/%d/%Y %H:%M:%S",
    "%Y%m%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%M:%S.%f",
]

def parse_dt(value: str | None):
    if not value:
        return None
    value = str(value).strip().replace("Z", "+00:00")
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        pass
    for fmt in TIME_FORMATS:
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None

def numeric(value):
    if value is None:
        return None
    s = str(value).strip()
    if not s:
        return None
    s = s.replace(",", ".")
    try:
        x = float(s)
        return x if math.isfinite(x) else None
    except ValueError:
        return None

def unit_from_header(name):
    m = re.search(r"\[([^\]]+)\]", name)
    return m.group(1) if m else "not_stated_in_header"

def variable_class(name):
    n = name.casefold()
    if "timestamp" in n or n in {"day", "time"} or "datum" in n or "zeit" in n:
        return "time"
    if "kg/s" in n or "mass flow" in n or "mass_flow" in n:
        return "mass_flow"
    if "pa_" in n or "[pa" in n or "bar" in n or "pressure" in n:
        return "pressure"
    if "°c" in n or "degc" in n or "temperature" in n or "temp" in n:
        return "temperature"
    if "rpm" in n or "speed" in n or "1/min" in n:
        return "rotational_speed"
    if "valve" in n or "position" in n:
        return "actuator_position"
    if "power" in n or "kw" in n:
        return "power"
    return "unclassified"

def choose_timestamp(row, fields):
    by_lower = {k.casefold(): k for k in fields}
    for candidate in ["timestamp", "datetime", "date_time", "zeitstempel"]:
        key = by_lower.get(candidate)
        if key:
            dt = parse_dt(row.get(key))
            if dt:
                return dt, key
    day_key = by_lower.get("day") or by_lower.get("date") or by_lower.get("datum")
    time_key = by_lower.get("time") or by_lower.get("uhrzeit") or by_lower.get("zeit")
    if day_key and time_key:
        dt = parse_dt(str(row.get(day_key, "")).strip() + " " + str(row.get(time_key, "")).strip())
        if dt:
            return dt, f"{day_key}+{time_key}"
    for key in fields:
        if any(t in key.casefold() for t in ["timestamp", "datetime", "date_time", "zeitstempel"]):
            dt = parse_dt(row.get(key))
            if dt:
                return dt, key
    return None, ""

def sniff_reader(text):
    sample = text[:8192]
    try:
        dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
    except csv.Error:
        counts = {d: sample.count(d) for d in [",", ";", "\t", "|"]}
        dialect = csv.excel()
        dialect.delimiter = max(counts, key=counts.get)
    return csv.DictReader(StringIO(text), dialect=dialect)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    sensor_rows = []
    time_rows = []
    bfb_rows = []
    doc_lines = ["# CoBra test-day document text extraction", "",
                 "Extracted from PDFs embedded in the three locally mirrored test-day ZIPs. Original PDFs remain unchanged inside the raw ZIPs.", ""]
    seen_docs = set()

    for zip_name in ZIP_NAMES:
        zpath = RAW / zip_name
        if not zpath.exists():
            raise SystemExit(f"Missing source archive: {zpath}")
        with zipfile.ZipFile(zpath) as zf:
            csv_members = [n for n in zf.namelist() if n.casefold().endswith(".csv")]
            if len(csv_members) != 1:
                raise SystemExit(f"Expected one CSV in {zip_name}, found {csv_members}")
            member = csv_members[0]
            raw = zf.read(member)
            text = raw.decode("utf-8-sig", errors="replace")
            reader = sniff_reader(text)
            fields = reader.fieldnames or []
            stats = {}
            time_values = []
            time_source = ""
            rows = 0
            for row in reader:
                if not any(v is not None and str(v).strip() for v in row.values()):
                    continue
                rows += 1
                dt, src = choose_timestamp(row, fields)
                if dt:
                    time_values.append(dt)
                    if not time_source:
                        time_source = src
                for field in fields:
                    value = row.get(field)
                    st = stats.setdefault(field, {"nonempty": 0, "missing": 0, "numeric": 0,
                        "non_numeric": 0, "zero": 0, "min": None, "max": None,
                        "mean": 0.0, "m2": 0.0})
                    if value is None or str(value).strip() == "":
                        st["missing"] += 1
                        continue
                    st["nonempty"] += 1
                    x = numeric(value)
                    if x is None:
                        st["non_numeric"] += 1
                        continue
                    st["numeric"] += 1
                    if x == 0:
                        st["zero"] += 1
                    st["min"] = x if st["min"] is None else min(st["min"], x)
                    st["max"] = x if st["max"] is None else max(st["max"], x)
                    delta = x - st["mean"]
                    st["mean"] += delta / st["numeric"]
                    st["m2"] += delta * (x - st["mean"])

            for field in fields:
                st = stats[field]
                variance = st["m2"] / (st["numeric"] - 1) if st["numeric"] > 1 else 0.0
                sensor_rows.append({
                    "test_day": zip_name.replace("CoBra", "").replace(".zip", ""),
                    "source_archive": zip_name, "csv_member": member,
                    "column_name": field, "variable_class": variable_class(field),
                    "unit_from_header": unit_from_header(field),
                    "nonempty_count": st["nonempty"], "missing_count": st["missing"],
                    "numeric_count": st["numeric"], "non_numeric_count": st["non_numeric"],
                    "zero_count": st["zero"], "min": st["min"], "max": st["max"],
                    "mean": st["mean"] if st["numeric"] else None,
                    "sample_std": math.sqrt(variance) if st["numeric"] > 1 else None
                })
            if time_values:
                intervals = [(b-a).total_seconds() for a,b in zip(time_values,time_values[1:])]
                positive = [x for x in intervals if x >= 0]
                time_rows.append({
                    "test_day": zip_name.replace("CoBra", "").replace(".zip", ""),
                    "source_archive": zip_name, "csv_member": member,
                    "rows": rows, "columns": len(fields), "timestamp_source": time_source,
                    "parsed_timestamp_count": len(time_values),
                    "first_timestamp": time_values[0].isoformat(),
                    "last_timestamp": time_values[-1].isoformat(),
                    "strictly_increasing": all(b > a for a,b in zip(time_values,time_values[1:])),
                    "duplicate_or_nonincreasing_intervals": sum(1 for x in intervals if x <= 0),
                    "median_interval_seconds": statistics.median(positive) if positive else None,
                    "min_interval_seconds": min(positive) if positive else None,
                    "max_interval_seconds": max(positive) if positive else None,
                    "intervals_near_1s": sum(1 for x in intervals if abs(x-1.0) <= 0.1),
                    "gaps_over_1_5s": sum(1 for x in intervals if x > 1.5),
                    "timestamp_parse_status": "parsed"
                })
            else:
                time_rows.append({
                    "test_day": zip_name.replace("CoBra", "").replace(".zip", ""),
                    "source_archive": zip_name, "csv_member": member,
                    "rows": rows, "columns": len(fields), "timestamp_source": "",
                    "parsed_timestamp_count": 0, "first_timestamp": "", "last_timestamp": "",
                    "strictly_increasing": "", "duplicate_or_nonincreasing_intervals": "",
                    "median_interval_seconds": "", "min_interval_seconds": "",
                    "max_interval_seconds": "", "intervals_near_1s": "", "gaps_over_1_5s": "",
                    "timestamp_parse_status": "manual_format_review_required"
                })

            bfb = [r for r in sensor_rows if r["source_archive"] == zip_name and "BFB003" in r["column_name"].upper()]
            for item in bfb:
                bfb_rows.append(item)

            for pdf in [n for n in zf.namelist() if n.casefold().endswith(".pdf")]:
                if pdf in seen_docs:
                    continue
                seen_docs.add(pdf)
                try:
                    reader_pdf = PdfReader(BytesIO(zf.read(pdf)))
                    pages = [p.extract_text() or "" for p in reader_pdf.pages]
                    extracted = "\n".join(pages).strip()
                    doc_lines += [f"## {pdf}", "", f"Pages: {len(pages)}; extracted characters: {len(extracted)}", ""]
                    if extracted:
                        lines = [x.strip() for x in extracted.splitlines() if x.strip()]
                        hits = [x for x in lines if re.search(r"BFB003|mass.?flow|flow.?meter|sink|source|heat|kg/s|°C|pressure|200", x, re.I)]
                        doc_lines += ["### Relevant extracted lines", ""] + (["- " + x for x in hits[:100]] if hits else ["- No keyword hits; see extracted text below."]) + [""]
                        doc_lines += ["### Extracted text (first 20,000 characters)", "", extracted[:20000], ""]
                    else:
                        doc_lines += ["No selectable text extracted; diagram/image inspection is required.", ""]
                except Exception as exc:
                    doc_lines += [f"PDF extraction failed: {exc}", ""]

    def write_csv(path, rows):
        if not rows:
            return
        with path.open("w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)

    write_csv(OUT / "COBRA-SENSOR-INVENTORY.csv", sensor_rows)
    write_csv(OUT / "COBRA-TIMESERIES-QA.csv", time_rows)
    write_csv(OUT / "COBRA-BFB003-QA.csv", bfb_rows)
    (OUT / "COBRA-DOCUMENT-EXTRACTS.md").write_text("\n".join(doc_lines) + "\n", encoding="utf-8")

    summary = {
        "archives_audited": len(ZIP_NAMES),
        "sensor_inventory_rows": len(sensor_rows),
        "time_series_files": len(time_rows),
        "bfb003_sensor_rows": len(bfb_rows),
        "document_pdfs_extracted_or_checked": len(seen_docs),
        "correction_applied": False,
        "raw_archives_modified": False
    }
    import json
    (OUT / "COBRA-AUDIT-SUMMARY.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
