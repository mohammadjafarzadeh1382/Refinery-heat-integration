"""Full-table PTA regression using the published Nynas refinery stream table.

Roles follow physical temperature direction while the source's original Hot/Cold
label is retained in metadata. Duties are calculated from published mass flow
and Cp; source-reported signed duties are preserved for discrepancy review.
"""
from __future__ import annotations

import csv
import hashlib
from pathlib import Path
from typing import Any

from pta_segments import EnthalpySegment, analyze_enthalpy_segments

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "datasets" / "Nynas-refinery-2011" / "streams" / "published-stream-table.csv"


def load_nynas_segments(path: Path = SOURCE) -> tuple[list[EnthalpySegment], list[dict[str, Any]], str]:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    segments: list[EnthalpySegment] = []
    audit: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 22:
        raise AssertionError(f"Expected 22 Nynas Table 5 rows, found {len(rows)}")
    seen: set[str] = set()
    for row in rows:
        sid = row["stream_id"].strip()
        if not sid or sid in seen:
            raise AssertionError(f"Missing or duplicate Nynas stream ID: {sid!r}")
        seen.add(sid)
        ts = float(row["T_start_C"])
        tt = float(row["T_target_C"])
        flow = float(row["mass_flow_kg_s"])
        cp_mass = float(row["Cp_kJ_kgK"])
        if flow <= 0 or cp_mass <= 0 or ts == tt:
            raise AssertionError(f"{sid}: invalid flow, Cp, or zero temperature span")
        role = "hot" if ts > tt else "cold"
        cp_flow = flow * cp_mass  # kg/s * kJ/(kg K) = kW/K
        duty = cp_flow * abs(ts - tt)
        published_signed = float(row["Q_published_signed_kW"])
        discrepancy = duty - abs(published_signed)
        segments.append(EnthalpySegment(
            segment_id=f"NYNAS_{sid}",
            role=role,
            supply_temperature_C=ts,
            target_temperature_C=tt,
            duty_kW=duty,
            segment_class="process",
        ))
        audit.append({
            "stream_id": sid,
            "source_role_label": row["hot_cold"],
            "normalized_role_by_temperature_direction": role,
            "role_conflict": row["hot_cold"].strip().lower() != role,
            "mass_flow_kg_s": flow,
            "mass_specific_cp_kJ_kgK": cp_mass,
            "derived_CP_kW_per_K": cp_flow,
            "calculated_duty_kW": duty,
            "source_published_signed_duty_kW": published_signed,
            "calculated_minus_abs_published_duty_kW": discrepancy,
            "phase_change_proxy_flag": sid in {"5B", "10B", "11B"},
            "phase_change_interpretation": (
                "source-simulated high-CP finite-temperature segment; not an exact isothermal segment"
                if sid in {"5B", "10B", "11B"} else "sensible segment or source-reported effective property"
            ),
        })
    if len(segments) != 22:
        raise AssertionError("Nynas full stream table coverage failed")
    return segments, audit, digest


def run_nynas_pta(delta_T_min_C: float = 10.0, path: Path = SOURCE) -> dict[str, Any]:
    segments, audit, digest = load_nynas_segments(path)
    try:
        source_path = path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        source_path = path.as_posix()
    result = analyze_enthalpy_segments(
        segments,
        delta_T_min_C,
        case_id="NYNAS_REFINERY_2011_TABLE5_FULL_22_SEGMENTS",
        input_metadata={
            "source": "Gunnarsson and Magnusson (2011), Table 5, printed page 22",
            "source_path": source_path,
            "source_sha256": digest,
            "delta_T_min_basis": "10 C is an explicit computational scenario; not asserted as a source-reported optimum",
            "stream_role_rule": "normalized by temperature direction; original source label preserved in audit",
            "duty_basis": "mass_flow_kg_s * Cp_kJ_kgK * absolute temperature span",
        },
    )
    result["source_audit"] = {
        "source_row_count": len(audit),
        "normalized_hot_count": sum(x["normalized_role_by_temperature_direction"] == "hot" for x in audit),
        "normalized_cold_count": sum(x["normalized_role_by_temperature_direction"] == "cold" for x in audit),
        "source_label_conflicts": [x["stream_id"] for x in audit if x["role_conflict"]],
        "phase_change_proxy_segments": [x["stream_id"] for x in audit if x["phase_change_proxy_flag"]],
        "rows": audit,
    }
    result["interpretation_limits"] = [
        "This is a full 22-row published refinery stream-table PTA scenario, not a reconstruction of an entire exchanger network.",
        "The 10 C minimum approach is a declared test scenario, not a source-reported optimum.",
        "Stream 9 is normalized as hot by its falling temperature despite the source table's Cold label; the conflict remains explicit.",
        "Rows 5B, 10B and 11B are source-simulated high-CP segments over finite temperature spans, are not an exact isothermal latent-heat representation.",
        "The source contains HYSYS-simulated segments and average operating data; no raw Historian time series or independent field validation is available.",
        "Calculated duties use published mass flow and Cp; they are not independent measurements.",
    ]
    return result
