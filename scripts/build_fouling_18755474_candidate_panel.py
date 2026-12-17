#!/usr/bin/env python3
"""Build a provisional, session-safe pressure/temperature panel for Zenodo 18755474."""
from __future__ import annotations
import bisect, csv, gzip, hashlib, json, re, statistics
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ROOT = Path("datasets/open-data-2022-plus/validation/18755474")
OUT = ROOT / "candidate-cohort"
PRESSURE = ROOT / "pressure-drop-observations.csv"
TEMPERATURE = ROOT / "temperature-observations.csv"

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def configuration(source_file):
    m = re.search(r"_(SS|TS)_", source_file)
    return m.group(1) if m else "UNKNOWN"

def session_parts(sheet):
    m = re.match(r"^(\d{4})_(\d{1,2})_(\d{1,2})(?:_(AM|PM))?$", sheet)
    if m:
        year, month, day, period = m.groups()
        return f"{int(year):04d}-{int(month):02d}-{int(day):02d}", (period or "")
    m = re.match(r"^(\d{4})(\d{2})(\d{2})_deltaP$", sheet)
    if m:
        year, month, day = m.groups()
        return f"{year}-{month}-{day}", ""
    return None, None

def stamp(value):
    if not value:
        return None
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None

def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def write_gzip_csv(path, rows, fields):
    with gzip.open(path, "wt", encoding="utf-8-sig", newline="", compresslevel=9) as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pressure_rows = read_csv(PRESSURE)
    temperature_rows = read_csv(TEMPERATURE)

    p_groups = defaultdict(list)
    t_groups = defaultdict(list)
    for r in pressure_rows:
        cfg = configuration(r["source_file"])
        day, period = session_parts(r["sheet_name"])
        if day:
            p_groups[(cfg, day, period)].append(r)
    for r in temperature_rows:
        cfg = configuration(r["source_file"])
        day, period = session_parts(r["sheet_name"])
        if day:
            t_groups[(cfg, day, period)].append(r)

    # Exact session matching first. A suffix-free temperature sheet may be
    # matched to a suffixed pressure sheet only when both sides have one
    # unambiguous session for that configuration/date.
    matched = {}
    used_t = set()
    for pk in sorted(p_groups):
        if pk in t_groups:
            matched[pk] = pk
            used_t.add(pk)
    for pk in sorted(p_groups):
        if pk in matched:
            continue
        cfg, day, period = pk
        p_day = [k for k in p_groups if k[0] == cfg and k[1] == day]
        t_day = [k for k in t_groups if k[0] == cfg and k[1] == day and k not in used_t]
        if len(p_day) == 1 and len(t_day) == 1:
            matched[pk] = t_day[0]
            used_t.add(t_day[0])

    unmatched_sessions = []
    for key, items in sorted(p_groups.items()):
        if key not in matched:
            cfg, day, period = key
            unmatched_sessions.append({"side":"pressure_only","configuration":cfg,"session_date":day,
                "session_period":period or "unspecified","source_file":items[0]["source_file"],
                "sheet_name":items[0]["sheet_name"],"records":len(items),
                "first_timestamp":min((r["timestamp"] for r in items if r["timestamp"]), default=""),
                "last_timestamp":max((r["timestamp"] for r in items if r["timestamp"]), default=""),
                "reason":"no unambiguous same-configuration temperature session"})
    for key, items in sorted(t_groups.items()):
        if key not in used_t:
            cfg, day, period = key
            unmatched_sessions.append({"side":"temperature_only","configuration":cfg,"session_date":day,
                "session_period":period or "unspecified","source_file":items[0]["source_file"],
                "sheet_name":items[0]["sheet_name"],"records":len(items),
                "first_timestamp":min((r["timestamp"] for r in items if r["timestamp"]), default=""),
                "last_timestamp":max((r["timestamp"] for r in items if r["timestamp"]), default=""),
                "reason":"no unambiguous same-configuration pressure session"})

    panel = []
    unmatched = []
    summaries = []
    for pk, tk in sorted(matched.items()):
        cfg, day, period = pk
        p_items = p_groups[pk]
        t_items = t_groups[tk]
        t_by_channel = defaultdict(list)
        for r in t_items:
            ts = stamp(r["timestamp"])
            if ts is not None:
                t_by_channel[r["channel"]].append((ts, r))
        for channel in t_by_channel:
            t_by_channel[channel].sort(key=lambda x: x[0])

        all_timestamps = sorted({ts for values in t_by_channel.values() for ts, _ in values})
        steps = [(b-a).total_seconds() for a,b in zip(all_timestamps, all_timestamps[1:]) if (b-a).total_seconds() > 0]
        median_step = statistics.median(steps) if steps else None
        tolerance = 0.51 if median_step is not None and median_step <= 1.5 else (median_step / 2.0 + 0.1 if median_step else 0.51)

        matched_pairs = 0
        unmatched_pairs = 0
        offsets = []
        p_sorted = sorted(p_items, key=lambda x: (x["timestamp"], int(x["source_row_1based"] or 0)))
        for p in p_sorted:
            pt = stamp(p["timestamp"])
            if pt is None:
                for channel in sorted(t_by_channel):
                    unmatched.append({"configuration":cfg,"session_date":day,"session_period":period,
                        "pressure_source_row_1based":p["source_row_1based"],"channel":channel,
                        "reason":"pressure_timestamp_missing"})
                continue
            p_value = p["value"]
            p_numeric = p_value not in {"", None}
            p_flag = p["quality_flag"] or "none"
            for channel, values in sorted(t_by_channel.items()):
                stamps = [x[0] for x in values]
                i = bisect.bisect_left(stamps, pt)
                candidates = []
                if i < len(values): candidates.append(values[i])
                if i > 0: candidates.append(values[i-1])
                if not candidates:
                    unmatched_pairs += 1
                    unmatched.append({"configuration":cfg,"session_date":day,"session_period":period,
                        "pressure_source_row_1based":p["source_row_1based"],"channel":channel,
                        "reason":"no_timestamped_temperature_channel"})
                    continue
                tt, tr = min(candidates, key=lambda x: (abs((x[0]-pt).total_seconds()), x[0]))
                offset = (tt-pt).total_seconds()
                if abs(offset) > tolerance:
                    unmatched_pairs += 1
                    unmatched.append({"configuration":cfg,"session_date":day,"session_period":period,
                        "pressure_source_row_1based":p["source_row_1based"],"channel":channel,
                        "reason":"outside_nearest_timestamp_tolerance"})
                    continue
                temp_numeric = tr["value"] not in {"", None}
                temp_flag = tr["quality_flag"] or "none"
                measurement_ok = p_numeric and temp_numeric and p_flag == "none" and temp_flag == "none"
                panel.append({
                    "dataset_id":"ZENODO_18755474",
                    "data_domain":"cement_plant_mobile_particulate_fouling_test_rig",
                    "configuration":cfg,
                    "session_date":day,
                    "session_period":period or "unspecified",
                    "pressure_source_file":p["source_file"],
                    "pressure_sheet":p["sheet_name"],
                    "pressure_source_row_1based":p["source_row_1based"],
                    "pressure_timestamp":p["timestamp"],
                    "pressure_drop_Pa":p_value,
                    "pressure_quality_flag":p_flag,
                    "temperature_source_file":tr["source_file"],
                    "temperature_sheet":tr["sheet_name"],
                    "temperature_source_row_1based":tr["source_row_1based"],
                    "temperature_timestamp":tr["timestamp"],
                    "temperature_channel":channel,
                    "temperature_C":tr["value"],
                    "temperature_quality_flag":temp_flag,
                    "temperature_minus_pressure_time_seconds":round(offset,6),
                    "nearest_match_tolerance_seconds":round(tolerance,6),
                    "measurement_quality_eligible":str(measurement_ok).lower(),
                    "scientific_model_training_eligible":"false",
                    "model_gate_reason":"SS/TS physical meaning, sensor calibration, equipment geometry, gas flow, particle loading and event history are not fully established."
                })
                matched_pairs += 1
                offsets.append(abs(offset))

        summaries.append({
            "configuration":cfg,"session_date":day,"session_period":period or "unspecified",
            "pressure_source_file":p_items[0]["source_file"],
            "temperature_source_file":t_items[0]["source_file"],
            "pressure_records":len(p_items),
            "temperature_channels":len(t_by_channel),
            "temperature_records_per_channel":len(all_timestamps),
            "temperature_median_sampling_step_seconds":median_step if median_step is not None else "",
            "nearest_match_tolerance_seconds":round(tolerance,6),
            "matched_pressure_channel_pairs":matched_pairs,
            "unmatched_pressure_channel_pairs":unmatched_pairs,
            "median_absolute_time_offset_seconds":round(statistics.median(offsets),6) if offsets else "",
            "maximum_absolute_time_offset_seconds":round(max(offsets),6) if offsets else ""
        })

    panel_fields = list(panel[0]) if panel else [
        "dataset_id","data_domain","configuration","session_date","session_period",
        "pressure_source_file","pressure_sheet","pressure_source_row_1based","pressure_timestamp",
        "pressure_drop_Pa","pressure_quality_flag","temperature_source_file","temperature_sheet",
        "temperature_source_row_1based","temperature_timestamp","temperature_channel","temperature_C",
        "temperature_quality_flag","temperature_minus_pressure_time_seconds",
        "nearest_match_tolerance_seconds","measurement_quality_eligible",
        "scientific_model_training_eligible","model_gate_reason"
    ]
    shard_size = 50000
    shard_manifest = []
    for start in range(0, len(panel), shard_size):
        chunk = panel[start:start+shard_size]
        shard_path = OUT / ("pressure-temperature-candidate-panel-part-%03d.csv.gz" % (start // shard_size + 1))
        write_gzip_csv(shard_path, chunk, panel_fields)
        digest = hashlib.sha256(shard_path.read_bytes()).hexdigest()
        shard_manifest.append({"file":shard_path.name,"first_row":start+1,"last_row":start+len(chunk),
            "rows":len(chunk),"compressed_bytes":shard_path.stat().st_size,"sha256":digest})
    write_csv(OUT/"session-join-summary.csv", summaries, list(summaries[0]) if summaries else [])
    write_csv(OUT/"unmatched-session-inventory.csv", unmatched_sessions,
        ["side","configuration","session_date","session_period","source_file","sheet_name","records","first_timestamp","last_timestamp","reason"])
    write_csv(OUT/"unmatched-pressure-temperature-pairs.csv", unmatched,
        ["configuration","session_date","session_period","pressure_source_row_1based","channel","reason"])

    manifest = {
        "dataset_id":"ZENODO_18755474",
        "source_record":"https://zenodo.org/records/18755474",
        "version_doi":"10.5281/zenodo.18755474",
        "license":"CC BY 4.0",
        "physical_domain":"mobile particulate-fouling test equipment at Mokra cement production plant",
        "not_a_refinery_dataset":True,
        "join_policy":"same configuration and normalized session; nearest timestamp only; no interpolation; no cross-session join",
        "tolerance_policy":"0.51 s for approximately 1 s temperature sampling; otherwise half the median temperature interval plus 0.1 s",
        "matched_session_count":len(summaries),
        "pressure_only_session_count":sum(1 for r in unmatched_sessions if r["side"]=="pressure_only"),
        "temperature_only_session_count":sum(1 for r in unmatched_sessions if r["side"]=="temperature_only"),
        "candidate_long_rows":len(panel),
        "shard_size_target":shard_size,
        "shards":shard_manifest,
        "unmatched_pressure_channel_pairs":len(unmatched),
        "measurement_quality_eligible_rows":sum(1 for r in panel if r["measurement_quality_eligible"]=="true"),
        "scientific_model_training_eligible_rows":0,
        "critical_limitations":[
            "SS and TS physical meanings and sensor positions remain unconfirmed.",
            "Sensor calibration and uncertainty are not available.",
            "Gas flow, particle mass loading, particle size distribution and equipment geometry are not complete.",
            "Cleaning, baseline reset and operating-event metadata are unavailable.",
            "This cohort supports method development and pressure/temperature response analysis, not refinery field validation."
        ]
    }
    (OUT/"candidate-panel-manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    readme = [
        "# Provisional synchronized pressure/temperature candidate panel",
        "",
        "Source: Zenodo 18755474, version DOI 10.5281/zenodo.18755474, CC BY 4.0.",
        "Domain: mobile particulate-fouling test rig at Mokrá cement production plant; not a refinery.",
        "",
        "## Join method",
        "- Exact normalized session match within SS or TS configuration first.",
        "- A suffix-free session may match a suffixed session only when the date/configuration has exactly one session on each side.",
        "- Nearest timestamp only; no interpolation, no cross-session joins and no SS/TS mixing.",
        "- Approximately 1-second temperature sessions use a 0.51-second tolerance; slower sessions use half the measured median interval plus 0.1 seconds.",
        "- Negative pressure readings, extreme temperatures and missing values are retained with source quality flags.",
        "",
        "## Interpretation boundary",
        "The panel is a synchronized candidate table for exploratory pressure/temperature response analysis. Repeated pressure readings across temperature channels are not independent samples. scientific_model_training_eligible is deliberately false for every row until sensor calibration, SS/TS semantics, equipment geometry, flow, particle loading and cleaning/event history are resolved.",
        "",
        "## Outputs",
        "- pressure-temperature-candidate-panel-part-*.csv.gz: gzip-compressed 50,000-row shards of long-form nearest-time candidate pairs; verify against candidate-panel-manifest.json.",
        "- session-join-summary.csv: matched session coverage and time-offset diagnostics.",
        "- unmatched-session-inventory.csv: pressure-only and temperature-only sessions excluded from joining.",
        "- unmatched-pressure-temperature-pairs.csv: pressure/channel pairs not matched within tolerance.",
        "- candidate-panel-manifest.json: machine-readable provenance, join policy and limitations."
    ]
    readme = "\n".join(readme) + "\n"
    (OUT/"README.md").write_text(readme,encoding="utf-8")
    print(json.dumps(manifest,ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
