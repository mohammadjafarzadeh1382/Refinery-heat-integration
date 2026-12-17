#!/usr/bin/env python3
"""Metadata and archived Zenodo ZIP validation for the TUM continuous distillation dataset.

The source ZIP is kept once under datasets/raw-public-binaries/Ancillary-lab-data/.
This validator uses that immutable repository copy as a fallback; it does not
extract or rewrite the archive. CSV/YAML inventory and per-column screening
outputs are generated separately under validation/.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import sys
import statistics
import zipfile
from datetime import datetime
import yaml
from collections import Counter
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parents[1]
ARCHIVE_CANDIDATES = [
    ROOT / "raw" / "ContinuousDistillationData.zip",
    REPO_ROOT / "datasets" / "raw-public-binaries" / "Ancillary-lab-data" /
    "TUM-continuous-distillation-2025" / "ContinuousDistillationData.zip",
]
EXPECTED_MD5 = "9d57e894374486e130ff9885cd741f7e"
VALIDATION = ROOT / "validation"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def read_csv(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def hash_file(path: Path, algorithm: str) -> str:
    digest = hashlib.new(algorithm)
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def locate_archive() -> Path | None:
    return next((p for p in ARCHIVE_CANDIDATES if p.is_file()), None)


def delimiter_for(sample: str) -> str:
    try:
        return csv.Sniffer().sniff(sample, delimiters=",;\t|").delimiter
    except csv.Error:
        return ","


def yaml_structure(data):
    keys = []
    leaves = 0
    nodes = 0

    def walk(obj, path=""):
        nonlocal leaves, nodes
        nodes += 1
        if isinstance(obj, dict):
            for key, value in obj.items():
                key_text = str(key)
                child = f"{path}.{key_text}" if path else key_text
                keys.append(child)
                walk(value, child)
        elif isinstance(obj, list):
            for index, value in enumerate(obj):
                walk(value, f"{path}[{index}]")
        else:
            leaves += 1

    walk(data)
    return keys, leaves, nodes


def yaml_value(value) -> str:
    """Serialize YAML scalars and nested values without losing source structure."""
    if value is None:
        return ""
    if isinstance(value, (str, int, float, bool)):
        return str(value)
    return json.dumps(value, ensure_ascii=False, sort_keys=True, default=str)


def yaml_event_rows(path: str, document: dict) -> tuple[list[dict], list[dict]]:
    events = document.get("anomalies", document.get("Anomalies", []))
    if isinstance(events, dict):
        events = [events]
    if not isinstance(events, list):
        events = []
    event_rows = []
    condition_rows = []
    for key, value in document.items():
        key_text = str(key)
        if key_text.lower() in ("anomalies", "anomalyreasons", "anomaly reasons"):
            continue
        condition_rows.append({
            "metadata_file": path,
            "condition_key": key_text,
            "condition_value": yaml_value(value),
            "value_type": type(value).__name__,
        })
    reasons = document.get("AnomalyReasons", document.get("Anomaly Reasons"))
    if reasons is not None:
        condition_rows.append({
            "metadata_file": path,
            "condition_key": "AnomalyReasons",
            "condition_value": yaml_value(reasons),
            "value_type": type(reasons).__name__,
        })
    for index, event in enumerate(events):
        if not isinstance(event, dict):
            event = {"event_value": event}
        perturbation_mode = event.get("PerturbationMode")
        if not isinstance(perturbation_mode, dict):
            perturbation_mode = {}
        happened_at = perturbation_mode.get("happenedAt")
        if not isinstance(happened_at, dict):
            happened_at = {}
        system = happened_at.get("System")
        if not isinstance(system, dict):
            system = {}
        event_rows.append({
            "metadata_file": path,
            "event_index": index,
            "event_class": yaml_value(event.get("class")),
            "event_id": yaml_value(event.get("id")),
            "event_beginning": yaml_value(event.get("hasBeginning")),
            "event_end": yaml_value(event.get("hasEnd")),
            "event_category": yaml_value(event.get("hasCategory")),
            "recovery_action": yaml_value(event.get("hasRecoveryAction")),
            "perturbation": yaml_value(event.get("Perturbation")),
            "perturbation_mode": yaml_value(event.get("PerturbationMode")),
            "perturbation_beginning": yaml_value(perturbation_mode.get("hasBeginning")),
            "perturbation_end": yaml_value(perturbation_mode.get("hasEnd")),
            "affected_system_id": yaml_value(system.get("id")),
            "affected_system_label": yaml_value(system.get("label")),
            "affected_system_function": yaml_value(system.get("hasFunction")),
            "originating_observations": yaml_value(event.get("wasOriginatedBy")),
            "event_json": json.dumps(event, ensure_ascii=False, sort_keys=True, default=str),
        })
    return event_rows, condition_rows


def parse_clock_seconds(value: str) -> int | None:
    match = re.search(r"(\d{1,2}):(\d{2})(?::(\d{2}))?$", str(value).strip())
    if not match:
        return None
    return int(match.group(1)) * 3600 + int(match.group(2)) * 60 + int(match.group(3) or 0)


def in_clock_window(clock: int, start: int, end: int) -> bool:
    if start <= end:
        return start <= clock <= end
    return clock >= start or clock <= end


def label_distribution(rows: list[dict], label_name: str) -> dict:
    counts = Counter()
    for row in rows:
        try:
            labels = json.loads(row["label_values_json"])
        except (KeyError, json.JSONDecodeError):
            continue
        value = labels.get(label_name, "")
        if value != "":
            counts[value] += 1
    return dict(counts)


def advanced_code_present(distribution_json: str, expected: str) -> bool:
    if not distribution_json:
        return False
    try:
        distributions = json.loads(distribution_json)
    except json.JSONDecodeError:
        return False
    return any(str(expected) in values for values in distributions.values() if isinstance(values, dict))


def build_anomaly_label_qa(crosswalk: list[dict]) -> tuple[list[dict], dict]:
    flags = []
    phase_rows = []
    for row in crosswalk:
        event_id = row.get("event_id", "")
        days = row.get("calendar_day_alignment_status", "")
        if row.get("match_status") != "clock_window_candidate_match_not_calendar_proof":
            flags.append({
                "event_id": event_id,
                "metadata_file": row.get("metadata_file", ""),
                "severity": "review",
                "flag": row.get("match_status", "unknown_match_status"),
                "detail": "Event did not obtain a clock-window candidate match to its paired CSV.",
            })
        if days == "ambiguous_multiple_days":
            flags.append({
                "event_id": event_id,
                "metadata_file": row.get("metadata_file", ""),
                "severity": "review",
                "flag": "calendar_day_ambiguous",
                "detail": "The clock window occurs on more than one calendar day in the CSV; do not assign a unique date without an external experiment-day crosswalk.",
            })
        elif days == "no_candidate_day":
            flags.append({
                "event_id": event_id,
                "metadata_file": row.get("metadata_file", ""),
                "severity": "review",
                "flag": "no_calendar_day_candidate",
                "detail": "No CSV timestamp date matches the event clock window; preserve metadata and request source clarification.",
            })
        common = {}
        try:
            common = json.loads(row.get("visible_window_common_all_distribution_json", "{}") or "{}")
        except json.JSONDecodeError:
            pass
        common_one = int(common.get("1", 0)) if isinstance(common, dict) else 0
        if int(row.get("visible_window_candidate_row_count", 0) or 0) > 0 and common_one == 0:
            flags.append({
                "event_id": event_id,
                "metadata_file": row.get("metadata_file", ""),
                "severity": "review",
                "flag": "no_common_all_positive_in_clock_window",
                "detail": "The metadata clock window has candidate rows but none carries common/all=1; check day alignment and label definition.",
            })

        cause_start = row.get("perturbation_beginning", "")
        cause_end = row.get("perturbation_end", "")
        complete_cause = bool(cause_start and cause_end)
        code1 = advanced_code_present(row.get("cause_phase_advanced_label_distributions_json", ""), "1")
        code2 = advanced_code_present(row.get("visible_cause_phase_advanced_label_distributions_json", ""), "2")
        code3 = advanced_code_present(row.get("recovery_advanced_label_distributions_json", ""), "3")
        pattern = "not_checkable_no_complete_cause_window"
        if complete_cause:
            pattern = "phase_1_2_3_observed" if (code1 and code2 and code3) else "phase_pattern_incomplete_review"
            if pattern != "phase_1_2_3_observed":
                flags.append({
                    "event_id": event_id,
                    "metadata_file": row.get("metadata_file", ""),
                    "severity": "review",
                    "flag": "advanced_phase_pattern_incomplete",
                    "detail": f"Complete perturbation window exists but expected phase codes are not all observed (1={code1}, 2={code2}, 3={code3}); do not recode automatically.",
                })
        phase_rows.append({
            "event_id": event_id,
            "metadata_file": row.get("metadata_file", ""),
            "complete_perturbation_window": complete_cause,
            "cause_phase_has_code_1": code1,
            "visible_phase_has_code_2": code2,
            "recovery_phase_has_code_3": code3,
            "phase_pattern_status": pattern,
            "calendar_day_alignment_status": days,
            "visible_window_candidate_rows": row.get("visible_window_candidate_row_count", ""),
            "common_all_positive_rows": common_one,
        })

    summary = {
        "event_count": len(crosswalk),
        "matched_clock_window_events": sum(1 for x in crosswalk if x.get("match_status") == "clock_window_candidate_match_not_calendar_proof"),
        "events_with_single_calendar_day_candidate": sum(1 for x in crosswalk if x.get("calendar_day_alignment_status") == "single_day_candidate"),
        "clock_only_events": sum(1 for x in crosswalk if x.get("calendar_day_alignment_status") == "clock_only_series"),
        "events_with_multiple_calendar_day_candidates": sum(1 for x in crosswalk if x.get("calendar_day_alignment_status") == "ambiguous_multiple_days"),
        "events_with_no_calendar_day_candidate": sum(1 for x in crosswalk if x.get("calendar_day_alignment_status") == "no_candidate_day"),
        "events_with_complete_perturbation_window": sum(1 for x in crosswalk if x.get("perturbation_beginning") and x.get("perturbation_end")),
        "events_with_observed_advanced_phase_pattern_1_2_3": sum(1 for x in phase_rows if x["phase_pattern_status"] == "phase_1_2_3_observed"),
        "events_with_no_common_all_positive_in_candidate_window": sum(1 for x in flags if x["flag"] == "no_common_all_positive_in_clock_window"),
        "qa_review_flag_count": len(flags),
        "phase_pattern_rows": len(phase_rows),
    }
    return flags, {**summary, "phase_rows": phase_rows}


def build_event_label_crosswalk(events: list[dict], observations: list[dict]) -> list[dict]:
    from collections import defaultdict
    by_csv = defaultdict(list)
    for row in observations:
        by_csv[row["csv_file"]].append(row)
    result = []
    advanced_columns = [
        "Label (advanced/hard fault)",
        "Label (advanced/soft fault)",
        "Label (advanced/controller fault)",
    ]
    for event in events:
        csv_file = event["metadata_file"][:-5] + ".csv" if event["metadata_file"].lower().endswith(".yaml") else ""
        rows = by_csv.get(csv_file, [])
        start = parse_clock_seconds(event.get("event_beginning", ""))
        end = parse_clock_seconds(event.get("event_end", ""))
        cause_start = parse_clock_seconds(event.get("perturbation_beginning", ""))
        cause_end = parse_clock_seconds(event.get("perturbation_end", ""))
        if not rows:
            result.append({
                "metadata_file": event["metadata_file"], "csv_file": csv_file,
                "event_index": event["event_index"], "event_id": event["event_id"],
                "event_beginning": event["event_beginning"], "event_end": event["event_end"],
                "perturbation_beginning": event["perturbation_beginning"],
                "perturbation_end": event["perturbation_end"],
                "match_status": "no_matching_time_series_csv",
            })
            continue
        if start is None or end is None:
            result.append({
                "metadata_file": event["metadata_file"], "csv_file": csv_file,
                "event_index": event["event_index"], "event_id": event["event_id"],
                "event_beginning": event["event_beginning"], "event_end": event["event_end"],
                "perturbation_beginning": event["perturbation_beginning"],
                "perturbation_end": event["perturbation_end"],
                "match_status": "event_window_missing_or_unparseable",
            })
            continue
        visible_rows = [r for r in rows if in_clock_window(int(r["clock_seconds"]), start, end)]
        candidate_days = sorted({r["date_component"] for r in visible_rows if r["date_component"]})
        has_calendar_dates = any(r["date_component"] for r in rows)
        minute_precision_candidates = sum(1 for r in visible_rows if r["timestamp_precision"] == "minute")
        second_precision_candidates = len(visible_rows) - minute_precision_candidates

        cause_to_visible = []
        visible_to_cause_end = []
        recovery = []
        if cause_start is not None and cause_end is not None:
            cause_to_visible = [r for r in rows if in_clock_window(int(r["clock_seconds"]), cause_start, start)]
            visible_to_cause_end = [r for r in rows if in_clock_window(int(r["clock_seconds"]), start, cause_end)]
            recovery = [r for r in rows if in_clock_window(int(r["clock_seconds"]), cause_end, end)]
            sequence = [cause_start, start, cause_end, end]
            unwrapped = [sequence[0]]
            for value in sequence[1:]:
                while value < unwrapped[-1]:
                    value += 86400
                unwrapped.append(value)
            phase_order = "ordered" if unwrapped == sorted(unwrapped) else "review"
        else:
            phase_order = "not_applicable_no_complete_perturbation_window"

        common_all = label_distribution(visible_rows, "Label (common/all)")
        advanced_visible = {label: label_distribution(visible_rows, label) for label in advanced_columns}
        advanced_cause = {label: label_distribution(cause_to_visible, label) for label in advanced_columns} if cause_to_visible else {}
        advanced_recovery = {label: label_distribution(recovery, label) for label in advanced_columns} if recovery else {}
        result.append({
            "metadata_file": event["metadata_file"],
            "csv_file": csv_file,
            "event_index": event["event_index"],
            "event_id": event["event_id"],
            "event_class": event["event_class"],
            "event_beginning": event["event_beginning"],
            "event_end": event["event_end"],
            "perturbation_beginning": event["perturbation_beginning"],
            "perturbation_end": event["perturbation_end"],
            "event_category": event["event_category"],
            "recovery_action": event["recovery_action"],
            "affected_system_id": event["affected_system_id"],
            "affected_system_label": event["affected_system_label"],
            "phase_order_status": phase_order,
            "matching_csv_row_count": len(rows),
            "visible_window_candidate_row_count": len(visible_rows),
            "calendar_dated_csv": has_calendar_dates,
            "candidate_calendar_day_count": len(candidate_days),
            "candidate_calendar_days_json": json.dumps(candidate_days, ensure_ascii=False),
            "calendar_day_alignment_status": "ambiguous_multiple_days" if len(candidate_days) > 1 else ("single_day_candidate" if has_calendar_dates and candidate_days else ("clock_only_series" if not has_calendar_dates else "no_candidate_day")),
            "minute_precision_candidate_rows": minute_precision_candidates,
            "second_precision_candidate_rows": second_precision_candidates,
            "visible_window_common_all_distribution_json": json.dumps(common_all, ensure_ascii=False),
            "visible_window_advanced_label_distributions_json": json.dumps(advanced_visible, ensure_ascii=False),
            "cause_to_visible_candidate_rows": len(cause_to_visible),
            "cause_phase_advanced_label_distributions_json": json.dumps(advanced_cause, ensure_ascii=False),
            "visible_to_cause_end_candidate_rows": len(visible_to_cause_end),
            "visible_cause_phase_advanced_label_distributions_json": json.dumps(
                {label: label_distribution(visible_to_cause_end, label) for label in advanced_columns}, ensure_ascii=False
            ) if visible_to_cause_end else "",
            "recovery_candidate_rows": len(recovery),
            "recovery_advanced_label_distributions_json": json.dumps(advanced_recovery, ensure_ascii=False),
            "match_status": "clock_window_candidate_match_not_calendar_proof",
        })
    return result


def time_to_seconds(value: str, prefer_day_first: bool = False) -> tuple[float | None, str, bool, bool]:
    """Return seconds, detected format, and whether a calendar date was present."""
    value = value.strip()
    if not value:
        return None, "", False, False
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        has_seconds = bool(re.search(r"\d{2}:\d{2}:\d{2}", value))
        return dt.timestamp(), "iso_datetime", True, has_seconds
    except ValueError:
        pass
    dmy = [
        ("%d/%m/%y %H:%M:%S", "day_month_two_digit_year_hms"),
        ("%d/%m/%y %H:%M", "day_month_two_digit_year_hm"),
        ("%d/%m/%Y %H:%M:%S", "day_month_year_hms"),
        ("%d/%m/%Y %H:%M", "day_month_year_hm"),
    ]
    mdy = [
        ("%m/%d/%y %H:%M:%S", "month_day_two_digit_year_hms"),
        ("%m/%d/%y %H:%M", "month_day_two_digit_year_hm"),
        ("%m/%d/%Y %H:%M:%S", "month_day_year_hms"),
        ("%m/%d/%Y %H:%M", "month_day_year_hm"),
    ]
    # Scenario A contains unambiguous D/M/Y examples (e.g. 27/04/23),
    # which establish day-first order for its otherwise ambiguous dates.
    date_formats = (dmy + mdy) if prefer_day_first else (mdy + dmy)
    date_formats += [
        ("%Y-%m-%d %H:%M:%S", "year_month_day_hms"),
        ("%Y-%m-%d %H:%M", "year_month_day_hm"),
        ("%d.%m.%Y %H:%M:%S", "dot_day_month_year_hms"),
        ("%d.%m.%Y %H:%M", "dot_day_month_year_hm"),
    ]
    for fmt, name in date_formats:
        try:
            dt = datetime.strptime(value, fmt)
            return dt.timestamp(), name, True, ("%S" in fmt)
        except ValueError:
            continue
    parts = value.split(":")
    try:
        if len(parts) == 3:
            return float(parts[0]) * 3600 + float(parts[1]) * 60 + float(parts[2]), "hh_mm_ss", False, True
        if len(parts) == 2:
            return float(parts[0]) * 3600 + float(parts[1]) * 60, "hh_mm", False, False
        return float(value), "numeric_seconds", False, False
    except ValueError:
        return None, "unparsed", False, False


def inspect_csv_member(archive: zipfile.ZipFile, info: zipfile.ZipInfo) -> tuple[dict, list[dict], dict, list[dict], list[dict], list[dict], list[dict], list[dict]]:
    raw = archive.read(info.filename)
    text = raw.decode("utf-8-sig", errors="replace")
    delim = delimiter_for(text[:8192])
    reader = csv.DictReader(io.StringIO(text, newline=""), delimiter=delim)
    headers = reader.fieldnames or []
    counts = Counter()
    unique = {h: set() for h in headers}
    numeric = {h: [] for h in headers}
    missing = Counter()
    malformed_rows = 0
    row_count = 0
    duplicate_hashes = {}
    duplicate_rows = 0
    duplicate_details = []
    timestamp_candidates = [h for h in headers if re.search(r"time|timestamp|zeit|clock", h, re.I)]
    time_column = "Time" if "Time" in headers else (timestamp_candidates[0] if timestamp_candidates else None)
    time_points = []
    timestamp_parse_failures = []
    timestamp_parse_failure_count = 0
    timestamp_formats = Counter()
    interval_details = []
    time_label_rows = []
    label_counts = {}
    label_allowed = {}
    label_invalid_details = []
    for h in headers:
        if "label" not in h.lower():
            continue
        low = h.lower()
        allowed = {"0", "1"} if ("common/" in low or "natural" in low) else ({"0", "1", "2", "3"} if "advanced/" in low else None)
        label_counts[h] = Counter()
        label_allowed[h] = allowed
    row_number = 1
    for row in reader:
        row_number += 1
        row_count += 1
        if None in row:
            malformed_rows += 1
        values = []
        for h in headers:
            value = (row.get(h) or "").strip()
            counts[h] += 1
            if value == "":
                missing[h] += 1
            else:
                unique[h].add(value)
                try:
                    numeric[h].append(float(value))
                except (ValueError, TypeError):
                    pass
            if h in label_counts and value != "":
                label_counts[h][value] += 1
                allowed = label_allowed[h]
                if allowed is not None and value not in allowed:
                    label_invalid_details.append({
                        "path": info.filename,
                        "row_number": row_number,
                        "label_column": h,
                        "invalid_value": value,
                        "timestamp_source": (row.get(time_column) or "").strip() if time_column else "",
                        "allowed_values": "|".join(sorted(allowed)),
                    })
            values.append(value)
        if time_column:
            raw_time = (row.get(time_column) or "").strip()
            prefer_day_first = "ScenarioA_SingleComponent_Water" in info.filename
            t, fmt, has_date, has_seconds = time_to_seconds(raw_time, prefer_day_first=prefer_day_first)
            if t is not None:
                timestamp_formats[fmt] += 1
                time_points.append((row_number, t, raw_time, has_date, has_seconds))
                clock_match = re.search(r"(\d{1,2}):(\d{2})(?::(\d{2}))?$", raw_time)
                if clock_match:
                    clock_seconds = int(clock_match.group(1)) * 3600 + int(clock_match.group(2)) * 60 + int(clock_match.group(3) or 0)
                    date_component = raw_time[:clock_match.start()].strip(" T") if has_date else ""
                    time_label_rows.append({
                        "csv_file": info.filename,
                        "row_number": row_number,
                        "timestamp_source": raw_time,
                        "timestamp_precision": "second" if has_seconds else "minute",
                        "date_component": date_component,
                        "clock_seconds": clock_seconds,
                        "label_values_json": json.dumps({
                            h: (row.get(h) or "").strip()
                            for h in headers if "label" in h.lower()
                        }, ensure_ascii=False),
                    })
            elif raw_time:
                timestamp_parse_failure_count += 1
                if len(timestamp_parse_failures) < 100:
                    timestamp_parse_failures.append({
                        "path": info.filename,
                        "row_number": row_number,
                        "time_source": raw_time,
                    })
        row_digest = hashlib.sha256("\x1f".join(values).encode("utf-8")).hexdigest()
        if row_digest in duplicate_hashes:
            duplicate_rows += 1
            if len(duplicate_details) < 100:
                duplicate_details.append({
                    "path": info.filename,
                    "first_row_number": duplicate_hashes[row_digest],
                    "duplicate_row_number": row_number,
                    "timestamp": (row.get(time_column) or "") if time_column else "",
                    "row_sha256": row_digest,
                })
        else:
            duplicate_hashes[row_digest] = row_number
    time_deltas = []
    out_of_order = 0
    coarse_precision_repeats = 0
    if time_points:
        for (prev_row, prev, prev_source, prev_has_date, prev_has_seconds), (current_row, current, current_source, current_has_date, current_has_seconds) in zip(time_points, time_points[1:]):
            delta = current - prev
            if not (prev_has_date or current_has_date) and delta < -12 * 3600:
                delta += 24 * 3600
            both_second_precision = prev_has_seconds and current_has_seconds
            if both_second_precision:
                if delta < 0:
                    out_of_order += 1
                    status = "out_of_order"
                elif abs(delta) <= 0.05:
                    status = "duplicate_timestamp"
                elif abs(delta - 30) <= 0.05:
                    status = "nominal_30s"
                    time_deltas.append(delta)
                elif 29.0 <= delta <= 31.0:
                    status = "near_nominal_30s_rounding"
                    time_deltas.append(delta)
                elif delta > 31.0:
                    status = "gap_or_non_nominal_interval"
                    time_deltas.append(delta)
                else:
                    status = "irregular_interval"
                    time_deltas.append(delta)
            else:
                status = "coarse_precision_interval_unresolved"
                if abs(delta) <= 0.05:
                    coarse_precision_repeats += 1
            interval_details.append({
                "path": info.filename,
                "previous_row_number": prev_row,
                "current_row_number": current_row,
                "previous_timestamp_source": prev_source,
                "current_timestamp_source": current_source,
                "previous_has_seconds": prev_has_seconds,
                "current_has_seconds": current_has_seconds,
                "delta_seconds_as_parsed": round(delta, 6),
                "interval_status": status,
            })
    second_precision_points = [x for x in time_points if x[4]]
    minute_precision_points = [x for x in time_points if not x[4]]
    precise_timestamp_keys = [x[1] if x[3] else (x[1] % 86400) for x in second_precision_points]
    minute_timestamp_keys = [x[1] if x[3] else (x[1] % 86400) for x in minute_precision_points]
    timestamp_duplicates = len(second_precision_points) - len(set(precise_timestamp_keys)) if second_precision_points else 0
    coarse_precision_repeated_rows = len(minute_precision_points) - len(set(minute_timestamp_keys)) if minute_precision_points else 0
    scenario_match = re.search(r"Scenario([ABC])_", info.filename)
    operating_match = re.search(r"operating_point_(\d+)", info.filename)
    scenario_id = scenario_match.group(1) if scenario_match else ""
    operating_point = operating_match.group(1) if operating_match else ""
    file_elapsed_seconds = ""
    if len(time_points) >= 2:
        file_elapsed_seconds = time_points[-1][1] - time_points[0][1]
        if not time_points[0][3] and file_elapsed_seconds < 0:
            file_elapsed_seconds += 24 * 3600
    time_profile = {
        "path": info.filename,
        "scenario_id": scenario_id,
        "operating_point": operating_point,
        "experiment_file": PurePosixPath(info.filename).name,
        "time_column": time_column or "",
        "file_elapsed_seconds": "" if file_elapsed_seconds == "" else round(file_elapsed_seconds, 6),
        "file_elapsed_hours": "" if file_elapsed_seconds == "" else round(file_elapsed_seconds / 3600, 8),
        "row_implied_hours_at_30s": round(row_count * 30 / 3600, 8),
        "timestamp_formats_json": json.dumps(dict(timestamp_formats), ensure_ascii=False),
        "timestamp_parse_failure_count": timestamp_parse_failure_count,
        "timestamp_parse_failure_samples_json": json.dumps(timestamp_parse_failures[:10], ensure_ascii=False),
        "parsed_timestamp_count": len(time_points),
        "second_precision_timestamp_count": len(second_precision_points),
        "minute_precision_timestamp_count": len(minute_precision_points),
        "coarse_precision_repeated_timestamp_rows": coarse_precision_repeated_rows,
        "coarse_precision_ambiguous_intervals": sum(1 for x in interval_details if x["interval_status"] == "coarse_precision_interval_unresolved"),
        "first_time_source": time_points[0][2] if time_points else "",
        "last_time_source": time_points[-1][2] if time_points else "",
        "unique_time_count": len(set(precise_timestamp_keys) | set(minute_timestamp_keys)) if time_points else 0,
        "duplicate_timestamp_count": timestamp_duplicates,
        "coarse_precision_repeated_timestamp_count": coarse_precision_repeated_rows,
        "interval_count": len(interval_details),
        "precise_interval_count": len(time_deltas),
        "interval_min_seconds": min(time_deltas) if time_deltas else "",
        "interval_median_seconds": statistics.median(time_deltas) if time_deltas else "",
        "interval_max_seconds": max(time_deltas) if time_deltas else "",
        "interval_exact_30s_count": sum(1 for x in time_deltas if abs(x - 30) <= 0.05),
        "interval_exact_20s_count": sum(1 for x in time_deltas if abs(x - 20) <= 0.05),
        "interval_other_count": sum(1 for x in time_deltas if abs(x - 30) > 0.05 and abs(x - 20) > 0.05),
        "out_of_order_transitions": out_of_order,
    }
    label_profiles = []
    for label, values in label_counts.items():
        allowed = label_allowed[label]
        invalid = [v for v in values if allowed is not None and v not in allowed]
        label_profiles.append({
            "path": info.filename,
            "label_column": label,
            "allowed_values": "|".join(sorted(allowed)) if allowed is not None else "not specified by current schema",
            "observed_values_json": json.dumps(dict(values), ensure_ascii=False),
            "invalid_value_count": sum(values[x] for x in invalid),
            "valid_domain": len(invalid) == 0,
        })
    profile = {
        "path": info.filename,
        "compressed_bytes": info.compress_size,
        "uncompressed_bytes": info.file_size,
        "sha256": sha256_bytes(raw),
        "delimiter": delim,
        "row_count": row_count,
        "column_count": len(headers),
        "columns_json": json.dumps(headers, ensure_ascii=False),
        "timestamp_candidate_columns_json": json.dumps(timestamp_candidates, ensure_ascii=False),
        "time_column_parsed": time_column or "",
        "time_interval_count": len(interval_details),
        "time_precise_interval_count": len(time_deltas),
        "time_coarse_precision_ambiguous_intervals": time_profile["coarse_precision_ambiguous_intervals"],
        "time_minute_precision_repeated_rows": coarse_precision_repeated_rows,
        "time_second_precision_timestamps": len(second_precision_points),
        "time_minute_precision_timestamps": len(minute_precision_points),
        "time_exact_30s_intervals": time_profile["interval_exact_30s_count"],
        "time_exact_20s_intervals": time_profile["interval_exact_20s_count"],
        "time_other_intervals": time_profile["interval_other_count"],
        "duplicate_timestamp_count": timestamp_duplicates,
        "out_of_order_time_transitions": out_of_order,
        "malformed_rows_extra_columns": malformed_rows,
        "duplicate_row_count_exact": duplicate_rows,
    }
    col_profiles = []
    for h in headers:
        nums = numeric[h]
        col_profiles.append({
            "path": info.filename,
            "column": h,
            "nonempty_count": counts[h] - missing[h],
            "missing_count": missing[h],
            "unique_count": len(unique[h]),
            "numeric_value_count": len(nums),
            "numeric_min": min(nums) if nums else "",
            "numeric_max": max(nums) if nums else "",
        })
    return profile, col_profiles, time_profile, label_profiles, duplicate_details, label_invalid_details, interval_details, time_label_rows


def validate_metadata() -> dict:
    manifest = json.loads((ROOT / "archive-manifest.json").read_text(encoding="utf-8"))
    require(manifest["dataset_doi"] == "10.5281/zenodo.17628963", "Dataset DOI mismatch")
    require(manifest["paper_doi"] == "10.1038/s41597-026-08308-7", "Paper DOI mismatch")
    require(manifest["source_filename"] == "ContinuousDistillationData.zip", "Source filename mismatch")
    require(manifest["source_md5_expected"] == EXPECTED_MD5, "Expected source MD5 mismatch")
    require(manifest["license"] == "CC BY 4.0", "Dataset licence mismatch")

    scenarios = read_csv(ROOT / "scenario-scope.csv")
    require({r["scenario_id"] for r in scenarios} == {"A", "B", "C"}, "Scenario inventory must contain A/B/C exactly once")
    require(len(scenarios) == 3, "Scenario inventory row count must be 3")

    variables = read_csv(ROOT / "variable-provenance.csv")
    require(len(variables) >= 10, "Variable provenance map unexpectedly short")
    bottoms = next(r for r in variables if r["variable_family"] == "Bottoms flow")
    require("Derived" in bottoms["measurement_or_derivation"], "Bottoms-flow values must remain classified as derived")
    coriolis = next(r for r in variables if r["variable_family"] == "Coriolis flow meters")
    require("Direct meter" in coriolis["measurement_or_derivation"], "Coriolis flows must remain classified as direct meter readings")

    labels = read_csv(ROOT / "anomaly-label-schema.csv")
    require(len(labels) == 9, "Expected five common, three advanced and one natural-anomaly label definitions")
    common = [r for r in labels if r["label_family"] == "common"]
    advanced = [r for r in labels if r["label_family"] == "advanced"]
    natural = [r for r in labels if r["label_family"] == "natural_anomaly"]
    require(len(common) == 5 and len(advanced) == 3 and len(natural) == 1, "Anomaly-label family counts mismatch")
    require(all(r["allowed_values"] == "0|1" for r in common + natural), "Binary label domains must be 0|1")
    require(all(r["allowed_values"] == "0|1|2|3" for r in advanced), "Advanced label domains must be 0|1|2|3")

    version_log = (ROOT / "SOURCE-VERSION-AND-DISCREPANCY-LOG.md").read_text(encoding="utf-8")
    require("630 hours" in version_log and "580 hours" in version_log, "Duration discrepancy must remain documented")
    require("2.5 GB" in version_log and "263.7 MB" in version_log and "3.6 MB" in version_log, "Displayed volume discrepancy must remain documented")
    scope = (ROOT / "SCIENTIFIC-SCOPE-AND-EXCLUSIONS.md").read_text(encoding="utf-8").lower()
    require("fouling" in scope and "not" in scope, "Fouling exclusion must be documented")
    return manifest


def validate_archive() -> bool:
    VALIDATION.mkdir(parents=True, exist_ok=True)
    archive_path = locate_archive()
    if archive_path is None:
        print("BLOCKED: original Zenodo ZIP is not present in either canonical raw path or archived public-binary path.")
        return False

    actual_md5 = hash_file(archive_path, "md5")
    actual_sha256 = hash_file(archive_path, "sha256")
    require(actual_md5 == EXPECTED_MD5, f"Source ZIP MD5 mismatch: {actual_md5}")

    member_inventory = []
    csv_profiles = []
    column_profiles = []
    time_profiles = []
    label_profiles = []
    label_invalid_details = []
    duplicate_details = []
    yaml_inventory = []
    yaml_structure_profiles = []
    interval_details_all = []
    time_label_rows_all = []
    anomaly_event_rows = []
    experiment_condition_rows = []
    with zipfile.ZipFile(archive_path) as archive:
        bad_member = archive.testzip()
        require(bad_member is None, f"ZIP CRC failure in member: {bad_member}")
        infos = archive.infolist()
        require(infos, "ZIP archive is empty")
        names = [x.filename for x in infos]
        require(len(names) == len(set(names)), "Duplicate ZIP member names")
        for info in infos:
            posix = PurePosixPath(info.filename)
            require(not posix.is_absolute() and ".." not in posix.parts, f"Unsafe ZIP member path: {info.filename}")
            member_inventory.append({
                "path": info.filename,
                "compressed_bytes": info.compress_size,
                "uncompressed_bytes": info.file_size,
                "crc": f"{info.CRC:08x}",
                "is_dir": info.is_dir(),
            })
            if info.is_dir():
                continue
            if info.filename.lower().endswith(".csv"):
                profile, columns, time_profile, label_rows, duplicate_rows_detail, label_invalid, interval_rows, time_label_rows = inspect_csv_member(archive, info)
                csv_profiles.append(profile)
                column_profiles.extend(columns)
                time_profiles.append(time_profile)
                label_profiles.extend(label_rows)
                duplicate_details.extend(duplicate_rows_detail)
                label_invalid_details.extend(label_invalid)
                interval_details_all.extend(interval_rows)
                time_label_rows_all.extend(time_label_rows)
            elif info.filename.lower().endswith((".yaml", ".yml")):
                raw = archive.read(info.filename)
                yaml_record = {
                    "path": info.filename,
                    "compressed_bytes": info.compress_size,
                    "uncompressed_bytes": info.file_size,
                    "sha256": sha256_bytes(raw),
                    "utf8_decode_ok": _utf8_ok(raw),
                }
                try:
                    parsed_docs = list(yaml.safe_load_all(raw.decode("utf-8-sig")))
                    yaml_record["yaml_parse_status"] = "PASS"
                    yaml_record["document_count"] = len(parsed_docs)
                    yaml_record["top_level_document_types_json"] = json.dumps([type(x).__name__ for x in parsed_docs])
                    for doc_index, doc in enumerate(parsed_docs):
                        keys, leaves, nodes = yaml_structure(doc)
                        if isinstance(doc, dict):
                            events, conditions = yaml_event_rows(info.filename, doc)
                            anomaly_event_rows.extend(events)
                            experiment_condition_rows.extend(conditions)
                        yaml_structure_profiles.append({
                            "path": info.filename,
                            "document_index": doc_index,
                            "top_level_keys_json": json.dumps(keys, ensure_ascii=False),
                            "leaf_count": leaves,
                            "node_count": nodes,
                            "top_level_type": type(doc).__name__,
                        })
                except Exception as exc:
                    yaml_record["yaml_parse_status"] = "FAIL"
                    yaml_record["yaml_parse_error"] = str(exc)
                yaml_inventory.append(yaml_record)

    event_label_crosswalk = build_event_label_crosswalk(anomaly_event_rows, time_label_rows_all)
    anomaly_label_qa_flags, anomaly_label_qa_summary = build_anomaly_label_qa(event_label_crosswalk)

    def write_csv_file(name: str, data: list[dict], fieldnames: list[str] | None = None) -> None:
        if not data:
            data = [{"status": "no files of this type"}]
        fields = fieldnames or list(data[0])
        with (VALIDATION / name).open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(data)

    write_csv_file("archive-member-inventory.csv", member_inventory)
    write_csv_file("csv-file-profile.csv", csv_profiles)
    write_csv_file("csv-column-profile.csv", column_profiles)
    write_csv_file("time-grid-profile.csv", time_profiles)
    experiment_series = [x for x in time_profiles if x["time_column"]]
    scenario_summaries = []
    for scenario_id in ("A", "B", "C"):
        group = [x for x in experiment_series if x["scenario_id"] == scenario_id]
        scenario_summaries.append({
            "scenario_id": scenario_id,
            "experiment_file_count": len(group),
            "timestamped_row_count": sum(x["parsed_timestamp_count"] for x in group),
            "row_implied_30s_coverage_hours": round(sum(x["row_implied_hours_at_30s"] for x in group), 8),
            "sum_first_to_last_elapsed_hours": round(sum(float(x["file_elapsed_hours"] or 0) for x in group), 8),
            "second_precision_timestamp_count": sum(x["second_precision_timestamp_count"] for x in group),
            "minute_precision_timestamp_count": sum(x["minute_precision_timestamp_count"] for x in group),
            "coarse_precision_ambiguous_intervals": sum(x["coarse_precision_ambiguous_intervals"] for x in group),
            "nominal_30s_intervals": sum(x["interval_exact_30s_count"] for x in group),
            "near_nominal_30s_intervals": sum(1 for x in interval_details_all if x["path"].split("/")[1].startswith("Scenario"+scenario_id) and x["interval_status"] == "near_nominal_30s_rounding"),
            "exact_duplicate_timestamp_intervals": sum(1 for x in interval_details_all if x["path"].split("/")[1].startswith("Scenario"+scenario_id) and x["interval_status"] == "duplicate_timestamp"),
        })
    write_csv_file("experiment-series-inventory.csv", experiment_series)
    write_csv_file("scenario-series-summary.csv", scenario_summaries)
    write_csv_file("label-domain-profile.csv", label_profiles)
    write_csv_file("label-invalid-values.csv", label_invalid_details)
    write_csv_file("duplicate-row-audit.csv", duplicate_details)
    write_csv_file("time-interval-audit.csv", interval_details_all)
    write_csv_file("yaml-file-inventory.csv", yaml_inventory)
    write_csv_file("yaml-structure-profile.csv", yaml_structure_profiles)
    write_csv_file("anomaly-event-metadata.csv", anomaly_event_rows)
    write_csv_file("experiment-condition-metadata.csv", experiment_condition_rows)
    write_csv_file("anomaly-label-window-crosswalk.csv", event_label_crosswalk)
    write_csv_file("anomaly-label-phase-profile.csv", anomaly_label_qa_summary["phase_rows"])
    write_csv_file("anomaly-label-qa-flags.csv", anomaly_label_qa_flags, ["event_id", "metadata_file", "severity", "flag", "detail"])
    anomaly_label_qa_summary.pop("phase_rows", None)
    (VALIDATION / "anomaly-label-reconciliation-summary.json").write_text(json.dumps(anomaly_label_qa_summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    summary = {
        "archive_path_in_repository": str(archive_path.relative_to(REPO_ROOT)),
        "archive_size_bytes": archive_path.stat().st_size,
        "source_md5_expected": EXPECTED_MD5,
        "source_md5_actual": actual_md5,
        "source_sha256_actual": actual_sha256,
        "md5_verified": True,
        "zip_crc_verified": True,
        "member_count": len(member_inventory),
        "csv_file_count": len(csv_profiles),
        "yaml_file_count": len(yaml_inventory),
        "yaml_parse_failures": sum(1 for x in yaml_inventory if x.get("yaml_parse_status") != "PASS"),
        "yaml_document_count": sum(x.get("document_count", 0) for x in yaml_inventory),
        "yaml_experiment_documents_with_anomaly_events": len({x["metadata_file"] for x in anomaly_event_rows}),
        "yaml_anomaly_event_count": len(anomaly_event_rows),
        "yaml_experiment_condition_rows": len(experiment_condition_rows),
        "anomaly_label_window_crosswalk_rows": len(event_label_crosswalk),
        "anomaly_events_with_matching_series_file": sum(1 for x in event_label_crosswalk if x.get("match_status") == "clock_window_candidate_match_not_calendar_proof"),
        "anomaly_events_with_multiple_calendar_day_candidates": sum(1 for x in event_label_crosswalk if x.get("calendar_day_alignment_status") == "ambiguous_multiple_days"),
        "anomaly_events_with_no_calendar_day_candidate": sum(1 for x in event_label_crosswalk if x.get("calendar_day_alignment_status") == "no_candidate_day"),
        "anomaly_events_with_complete_perturbation_window": anomaly_label_qa_summary["events_with_complete_perturbation_window"],
        "anomaly_events_with_observed_advanced_phase_pattern_1_2_3": anomaly_label_qa_summary["events_with_observed_advanced_phase_pattern_1_2_3"],
        "anomaly_label_qa_review_flags": anomaly_label_qa_summary["qa_review_flag_count"],
        "total_csv_rows": sum(x["row_count"] for x in csv_profiles),
        "total_csv_columns": sum(x["column_count"] for x in csv_profiles),
        "duplicate_rows_screened": sum(x["duplicate_row_count_exact"] for x in csv_profiles),
        "malformed_csv_rows_screened": sum(x["malformed_rows_extra_columns"] for x in csv_profiles),
        "timestamped_csv_count": sum(1 for x in time_profiles if x["time_column"]),
        "experiment_count": len(experiment_series),
        "timestamped_experiment_rows": sum(x["parsed_timestamp_count"] for x in experiment_series),
        "row_implied_30s_coverage_hours": round(sum(x["row_implied_hours_at_30s"] for x in experiment_series), 8),
        "sum_first_to_last_elapsed_hours": round(sum(float(x["file_elapsed_hours"] or 0) for x in experiment_series), 8),
        "scenario_experiment_counts": {x["scenario_id"]: x["experiment_file_count"] for x in scenario_summaries},
        "timestamp_parse_failures": sum(x["timestamp_parse_failure_count"] for x in time_profiles),
        "time_interval_count": sum(x["interval_count"] for x in time_profiles),
        "time_precise_interval_count": sum(x["precise_interval_count"] for x in time_profiles),
        "second_precision_timestamp_count": sum(x["second_precision_timestamp_count"] for x in time_profiles),
        "minute_precision_timestamp_count": sum(x["minute_precision_timestamp_count"] for x in time_profiles),
        "coarse_precision_ambiguous_intervals": sum(x["coarse_precision_ambiguous_intervals"] for x in time_profiles),
        "coarse_precision_repeated_timestamp_rows": sum(x["coarse_precision_repeated_timestamp_rows"] for x in time_profiles),
        "nominal_30s_interval_count": sum(x["interval_exact_30s_count"] for x in time_profiles),
        "near_nominal_30s_interval_count": sum(1 for x in interval_details_all if x["interval_status"] == "near_nominal_30s_rounding"),
        "duplicate_timestamp_intervals": sum(1 for x in interval_details_all if x["interval_status"] == "duplicate_timestamp"),
        "gap_or_non_nominal_intervals": sum(1 for x in interval_details_all if x["interval_status"] == "gap_or_non_nominal_interval"),
        "irregular_intervals": sum(1 for x in interval_details_all if x["interval_status"] == "irregular_interval"),
        "intervals_exact_30_seconds": sum(x["interval_exact_30s_count"] for x in time_profiles),
        "intervals_exact_20_seconds": sum(x["interval_exact_20s_count"] for x in time_profiles),
        "intervals_other_or_irregular": sum(x["interval_other_count"] for x in time_profiles),
        "duplicate_timestamps": sum(x["duplicate_timestamp_count"] for x in time_profiles),
        "out_of_order_time_transitions": sum(x["out_of_order_transitions"] for x in time_profiles),
        "label_columns_screened": len(label_profiles),
        "invalid_label_values": sum(x["invalid_value_count"] for x in label_profiles),
        "invalid_label_value_rows": len(label_invalid_details),
        "archive_committed_in_repository": True,
        "row_level_scientific_validation_status": "initial structural profile only; time-grid, experiment, anomaly-window and material-balance reconciliation still require a deeper pass",
    }
    (VALIDATION / "archive-validation-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    print(f"PASS: ZIP MD5 verified: {actual_md5}")
    print(f"PASS: ZIP CRC check; {len(member_inventory)} members, {len(csv_profiles)} CSV files, {len(yaml_inventory)} YAML files")
    print(f"PASS: SHA-256: {actual_sha256}")
    print(f"PASS: CSV rows: {summary['total_csv_rows']}; exact duplicate rows: {summary['duplicate_rows_screened']}; malformed rows: {summary['malformed_csv_rows_screened']}")
    print(f"TIME_GRID: timed CSVs={summary['timestamped_csv_count']}; intervals={summary['time_interval_count']}; precise intervals={summary['time_precise_interval_count']}; minute-resolution ambiguous intervals={summary['coarse_precision_ambiguous_intervals']}; 30s precise intervals={summary['intervals_exact_30_seconds']}; exact duplicate timestamps={summary['duplicate_timestamps']}; coarse repeated timestamp rows={summary['coarse_precision_repeated_timestamp_rows']}; out-of-order={summary['out_of_order_time_transitions']}")
    print(f"EXPERIMENT_COVERAGE: experiments={summary['experiment_count']}; rows={summary['timestamped_experiment_rows']}; 30s implied hours={summary['row_implied_30s_coverage_hours']}; summed first-last hours={summary['sum_first_to_last_elapsed_hours']}; scenarios={summary['scenario_experiment_counts']}")
    print(f"LABELS: columns={summary['label_columns_screened']}; invalid values={summary['invalid_label_values']}; invalid rows={summary['invalid_label_value_rows']}")
    print(f"YAML: files={summary['yaml_file_count']}; documents={summary['yaml_document_count']}; parse failures={summary['yaml_parse_failures']}; anomaly events={summary['yaml_anomaly_event_count']}")
    print(f"YAML_CONDITIONS: {summary['yaml_experiment_condition_rows']} condition fields")
    print(f"TIME_PARSE: timestamp parse failures={summary['timestamp_parse_failures']}")
    for info in member_inventory:
        print(f"ARCHIVE_MEMBER: {info['uncompressed_bytes']}\t{info['path']}")
    return True


def _utf8_ok(raw: bytes) -> bool:
    try:
        raw.decode("utf-8-sig")
        return True
    except UnicodeDecodeError:
        return False


def main() -> int:
    manifest = validate_metadata()
    print("PASS: Zenodo and paper identifiers, rights, scenario metadata and discrepancy register")
    print("PASS: direct-versus-derived signal provenance map")
    print("PASS: common/advanced anomaly label schema and domains")
    print("PASS: source duration and displayed data-volume conflicts retained")
    if validate_archive():
        print("ARCHIVE_STATUS: COMMITTED_AND_MD5_VERIFIED; file-level CSV/YAML profile archived")
    else:
        print("ARCHIVE_STATUS: NOT_ACQUIRED; METADATA_ONLY_QA")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
