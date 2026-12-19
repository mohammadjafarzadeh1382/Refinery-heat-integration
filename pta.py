#!/usr/bin/env python3
"""Reproducible Problem Table Algorithm (PTA) for constant-CP sensible streams.

Units: temperature in degC, heat-capacity flow in kW/K, heat in kW.
Hot streams must cool; cold streams must heat. Missing values are never imputed.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

__version__ = "0.1.0"


class PTAInputError(ValueError):
    """Raised when an input stream is incomplete or physically inconsistent."""


@dataclass(frozen=True)
class Stream:
    stream_id: str
    role: str
    supply_temperature_C: float
    target_temperature_C: float
    CP_kW_per_K: float

    def __post_init__(self) -> None:
        if not self.stream_id or not self.stream_id.strip():
            raise PTAInputError("stream_id must be non-empty")
        role = self.role.strip().lower()
        if role not in {"hot", "cold"}:
            raise PTAInputError(f"{self.stream_id}: role must be 'hot' or 'cold'")
        values = (self.supply_temperature_C, self.target_temperature_C, self.CP_kW_per_K)
        if not all(math.isfinite(float(v)) for v in values):
            raise PTAInputError(f"{self.stream_id}: temperatures and CP must be finite")
        if self.CP_kW_per_K < 0:
            raise PTAInputError(f"{self.stream_id}: CP must be non-negative")
        if role == "hot" and self.supply_temperature_C < self.target_temperature_C:
            raise PTAInputError(f"{self.stream_id}: hot stream must cool (supply >= target)")
        if role == "cold" and self.supply_temperature_C > self.target_temperature_C:
            raise PTAInputError(f"{self.stream_id}: cold stream must heat (supply <= target)")
        object.__setattr__(self, "role", role)

    @property
    def duty_kW(self) -> float:
        return self.CP_kW_per_K * abs(self.target_temperature_C - self.supply_temperature_C)

    def shifted_bounds(self, delta_t_min_C: float) -> tuple[float, float]:
        shift = delta_t_min_C / 2.0
        if self.role == "hot":
            a = self.supply_temperature_C - shift
            b = self.target_temperature_C - shift
        else:
            a = self.supply_temperature_C + shift
            b = self.target_temperature_C + shift
        return min(a, b), max(a, b)


@dataclass(frozen=True)
class Interval:
    shifted_high_C: float
    shifted_low_C: float
    active_hot_streams: tuple[str, ...]
    active_cold_streams: tuple[str, ...]
    sum_CP_hot_kW_per_K: float
    sum_CP_cold_kW_per_K: float
    delta_H_kW: float
    cascade_before_kW: float
    cascade_after_kW: float
    adjusted_cascade_before_kW: float
    adjusted_cascade_after_kW: float


def _finite_nonnegative(value: float, label: str) -> float:
    value = float(value)
    if not math.isfinite(value) or value < 0:
        raise PTAInputError(f"{label} must be a finite non-negative number")
    return value


def _unique_descending(values: Iterable[float], tolerance: float) -> list[float]:
    ordered = sorted((float(v) for v in values), reverse=True)
    unique: list[float] = []
    for value in ordered:
        if not unique or abs(value - unique[-1]) > tolerance:
            unique.append(value)
    return unique


def analyze_streams(
    streams: Sequence[Stream],
    delta_t_min_C: float,
    *,
    case_id: str = "unspecified",
    input_metadata: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Run the heat-cascade PTA and return a JSON-serializable result.

    The pinch is reported only at internal zero-cascade temperatures where both
    shifted hot and cold composite curves are present. A zero-cascade plateau is
    returned as a pinch zone, rather than being forced into one arbitrary point.
    The top and bottom cascade boundaries are not pinch points by themselves.
    """
    dtmin = _finite_nonnegative(delta_t_min_C, "delta_t_min_C")
    if len({s.stream_id for s in streams}) != len(streams):
        raise PTAInputError("stream_id values must be unique within a case")
    streams = tuple(sorted(streams, key=lambda stream: stream.stream_id))

    total_hot = math.fsum(s.duty_kW for s in streams if s.role == "hot")
    total_cold = math.fsum(s.duty_kW for s in streams if s.role == "cold")
    scale = max(total_hot, total_cold, 1.0)
    heat_tol = max(1e-10, scale * 1e-10)
    max_temperature = max(
        (abs(t) for stream in streams for t in (stream.supply_temperature_C, stream.target_temperature_C)),
        default=1.0,
    )
    temperature_tol = max(1e-10, max_temperature * 1e-12)
    max_cp = max((s.CP_kW_per_K for s in streams), default=1.0)
    cp_tol = max(1e-12, max_cp * 1e-12)

    shifted: dict[str, tuple[float, float]] = {
        s.stream_id: s.shifted_bounds(dtmin) for s in streams
    }
    boundaries = _unique_descending(
        (temperature for bounds in shifted.values() for temperature in bounds),
        tolerance=temperature_tol,
    )

    raw_intervals: list[dict[str, Any]] = []
    cumulative = 0.0
    unadjusted_cascade = [0.0]
    for high, low in zip(boundaries, boundaries[1:]):
        width = high - low
        if width <= temperature_tol:
            continue
        mid = (high + low) / 2.0
        active_hot = [s for s in streams if s.role == "hot" and s.CP_kW_per_K > 0
                      and shifted[s.stream_id][0] < mid < shifted[s.stream_id][1]]
        active_cold = [s for s in streams if s.role == "cold" and s.CP_kW_per_K > 0
                       and shifted[s.stream_id][0] < mid < shifted[s.stream_id][1]]
        cp_hot = math.fsum(s.CP_kW_per_K for s in active_hot)
        cp_cold = math.fsum(s.CP_kW_per_K for s in active_cold)
        delta_h = (cp_hot - cp_cold) * width
        before = cumulative
        cumulative += delta_h
        raw_intervals.append({
            "high": high, "low": low,
            "active_hot": tuple(s.stream_id for s in active_hot),
            "active_cold": tuple(s.stream_id for s in active_cold),
            "cp_hot": cp_hot, "cp_cold": cp_cold,
            "delta_h": delta_h, "before": before, "after": cumulative,
        })
        unadjusted_cascade.append(cumulative)

    qh_min = max(0.0, -min(unadjusted_cascade, default=0.0))
    adjusted_boundaries = [v + qh_min for v in unadjusted_cascade]
    qc_min = adjusted_boundaries[-1] if adjusted_boundaries else 0.0
    if abs(qc_min) <= heat_tol:
        qc_min = 0.0
    if qc_min < -heat_tol or min(adjusted_boundaries, default=0.0) < -heat_tol:
        raise ArithmeticError("adjusted heat cascade became negative beyond numerical tolerance")

    intervals: list[Interval] = []
    for i, item in enumerate(raw_intervals):
        intervals.append(Interval(
            shifted_high_C=item["high"], shifted_low_C=item["low"],
            active_hot_streams=item["active_hot"], active_cold_streams=item["active_cold"],
            sum_CP_hot_kW_per_K=item["cp_hot"], sum_CP_cold_kW_per_K=item["cp_cold"],
            delta_H_kW=item["delta_h"], cascade_before_kW=item["before"],
            cascade_after_kW=item["after"],
            adjusted_cascade_before_kW=adjusted_boundaries[i],
            adjusted_cascade_after_kW=adjusted_boundaries[i + 1],
        ))

    def active_cp_at(role: str, temperature: float) -> float:
        return math.fsum(
            s.CP_kW_per_K for s in streams
            if s.role == role and s.CP_kW_per_K > 0
            and shifted[s.stream_id][0] - temperature_tol <= temperature <= shifted[s.stream_id][1] + temperature_tol
        )

    pinch_points: list[dict[str, float]] = []
    for i, temperature in enumerate(boundaries[1:-1], start=1):
        if abs(adjusted_boundaries[i]) <= heat_tol:
            cp_h = active_cp_at("hot", temperature)
            cp_c = active_cp_at("cold", temperature)
            if cp_h > cp_tol and cp_c > cp_tol:
                pinch_points.append({
                    "shifted_temperature_C": temperature,
                    "hot_actual_temperature_C": temperature + dtmin / 2.0,
                    "cold_actual_temperature_C": temperature - dtmin / 2.0,
                })

    pinch_zones: list[dict[str, float]] = []
    zone_start: float | None = None
    zone_end: float | None = None
    for i, item in enumerate(raw_intervals):
        zero_segment = (
            abs(adjusted_boundaries[i]) <= heat_tol
            and abs(adjusted_boundaries[i + 1]) <= heat_tol
            and item["cp_hot"] > cp_tol and item["cp_cold"] > cp_tol
        )
        if zero_segment:
            if zone_start is None:
                zone_start = item["high"]
            zone_end = item["low"]
        elif zone_start is not None and zone_end is not None:
            pinch_zones.append(_zone_dict(zone_start, zone_end, dtmin))
            zone_start = zone_end = None
    if zone_start is not None and zone_end is not None:
        pinch_zones.append(_zone_dict(zone_start, zone_end, dtmin))

    recovered_from_hot = total_hot - qc_min
    recovered_from_cold = total_cold - qh_min
    if abs(recovered_from_hot) <= heat_tol:
        recovered_from_hot = 0.0
    if abs(recovered_from_cold) <= heat_tol:
        recovered_from_cold = 0.0
    if abs(recovered_from_hot - recovered_from_cold) > heat_tol * 10:
        raise ArithmeticError("heat-recovery identities do not close")
    heat_recovery = (recovered_from_hot + recovered_from_cold) / 2.0
    if heat_recovery < -heat_tol:
        raise ArithmeticError("calculated heat recovery is negative")
    heat_recovery = max(0.0, heat_recovery)

    energy_identity_residual = (total_hot - total_cold) - (qc_min - qh_min)
    adjusted_min = min(adjusted_boundaries, default=0.0)
    return {
        "schema_version": "1.0.0",
        "engine": {"name": "PTA Problem Table Algorithm", "version": __version__},
        "case_id": case_id,
        "parameters": {"delta_T_min_C": dtmin, "temperature_shift_each_side_C": dtmin / 2.0,
                        "numerical_tolerance_kW": heat_tol,
                        "temperature_tolerance_C": temperature_tol,
                        "heat_capacity_tolerance_kW_per_K": cp_tol},
        "input": dict(input_metadata or {}),
        "counts": {"stream_count": len(streams), "hot_stream_count": sum(s.role == "hot" for s in streams),
                   "cold_stream_count": sum(s.role == "cold" for s in streams),
                   "interval_count": len(intervals)},
        "targets": {
            "total_hot_process_duty_kW": total_hot,
            "total_cold_process_duty_kW": total_cold,
            "minimum_hot_utility_QHmin_kW": qh_min,
            "minimum_cold_utility_QCmin_kW": qc_min,
            "maximum_process_heat_recovery_kW": heat_recovery,
            "energy_identity_residual_kW": energy_identity_residual,
            "minimum_adjusted_cascade_kW": adjusted_min,
            "adjusted_cascade_nonnegative": adjusted_min >= -heat_tol,
        },
        "pinch": {"pinch_points": pinch_points, "pinch_zones": pinch_zones,
                  "interpretation": "Only internal zero-cascade locations with both hot and cold shifted curves are reported; terminal zeroes are excluded."},
        "intervals": [asdict(x) for x in intervals],
        "limitations": [
            "Constant-CP sensible-heat streams only; phase-change and variable-CP services require enthalpy segmentation.",
            "PTA targets are algorithmic results from the supplied published stream table, not raw historian validation.",
            "A zero-cascade terminal boundary alone is not classified as a pinch.",
        ],
    }


def _zone_dict(high: float, low: float, dtmin: float) -> dict[str, float]:
    return {
        "shifted_high_C": high,
        "shifted_low_C": low,
        "hot_actual_high_C": high + dtmin / 2.0,
        "hot_actual_low_C": low + dtmin / 2.0,
        "cold_actual_high_C": high - dtmin / 2.0,
        "cold_actual_low_C": low - dtmin / 2.0,
    }


_ALIASES = {
    "stream_id": ("stream_id", "stream_name", "source_stream_id", "stream_number", "id"),
    "role": ("stream_role", "stream_type", "role", "type"),
    "supply": ("T_supply_C", "supply_temperature_C", "supply_temp_C", "supply_temperature"),
    "target": ("T_target_C", "target_temperature_C", "target_temp_C", "target_temperature"),
    "cp": ("CP_kW_per_K", "heat_capacity_flow_kW_per_K", "FCP_kW_per_K", "mCp_kW_K", "mCP_kW_per_K"),
}


def _resolve_field(headers: Sequence[str], logical_name: str) -> str:
    for candidate in _ALIASES[logical_name]:
        if candidate in headers:
            return candidate
    raise PTAInputError(f"could not identify {logical_name} column; headers={list(headers)}")


def _parse_number(raw: str | None, row_num: int, column: str) -> float:
    if raw is None or not str(raw).strip():
        raise PTAInputError(f"row {row_num}: missing required value in {column}; no imputation performed")
    try:
        value = float(str(raw).strip())
    except ValueError as exc:
        raise PTAInputError(f"row {row_num}: invalid number {raw!r} in {column}") from exc
    if not math.isfinite(value):
        raise PTAInputError(f"row {row_num}: non-finite number in {column}")
    return value


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_streams_csv(path: str | Path) -> tuple[list[Stream], dict[str, Any]]:
    source = Path(path)
    with source.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise PTAInputError("input CSV has no header")
        fields = {key: _resolve_field(reader.fieldnames, key) for key in _ALIASES}
        streams: list[Stream] = []
        for row_num, row in enumerate(reader, start=2):
            role_raw = (row.get(fields["role"]) or "").strip().lower()
            if role_raw.startswith("hot"):
                role = "hot"
            elif role_raw.startswith("cold"):
                role = "cold"
            else:
                raise PTAInputError(f"row {row_num}: unsupported stream role {role_raw!r}")
            stream_id = (row.get(fields["stream_id"]) or "").strip()
            streams.append(Stream(
                stream_id=stream_id,
                role=role,
                supply_temperature_C=_parse_number(row.get(fields["supply"]), row_num, fields["supply"]),
                target_temperature_C=_parse_number(row.get(fields["target"]), row_num, fields["target"]),
                CP_kW_per_K=_parse_number(row.get(fields["cp"]), row_num, fields["cp"]),
            ))
    metadata = {
        "path": source.as_posix(),
        "sha256": sha256_file(source),
        "column_mapping": fields,
        "input_class": "published_table_transcription_or_user_supplied_csv; verify case-specific provenance",
    }
    return streams, metadata


def write_interval_csv(result: Mapping[str, Any], path: str | Path) -> None:
    fields = list(Interval.__dataclass_fields__.keys())
    with Path(path).open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in result["intervals"]:
            normalized = dict(row)
            normalized["active_hot_streams"] = ";".join(normalized["active_hot_streams"])
            normalized["active_cold_streams"] = ";".join(normalized["active_cold_streams"])
            writer.writerow(normalized)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run constant-CP Problem Table Pinch Analysis")
    parser.add_argument("--input", required=True, help="CSV with stream role, supply/target temperatures and CP")
    parser.add_argument("--dtmin", required=True, type=float, help="Minimum approach temperature in degC")
    parser.add_argument("--case-id", default="unspecified")
    parser.add_argument("--source-ref", default="", help="DOI, article URL or source table citation")
    parser.add_argument("--output", help="Write JSON result to this path; otherwise print to stdout")
    parser.add_argument("--interval-csv", help="Optional path for interval-level cascade CSV")
    args = parser.parse_args(argv)
    try:
        streams, input_meta = load_streams_csv(args.input)
        if args.source_ref:
            input_meta["source_reference"] = args.source_ref
        result = analyze_streams(streams, args.dtmin, case_id=args.case_id, input_metadata=input_meta)
        encoded = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
        if args.output:
            output = Path(args.output)
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(encoded, encoding="utf-8")
        else:
            sys.stdout.write(encoded)
        if args.interval_csv:
            interval_path = Path(args.interval_csv)
            interval_path.parent.mkdir(parents=True, exist_ok=True)
            write_interval_csv(result, interval_path)
        return 0
    except (PTAInputError, OSError, ArithmeticError) as exc:
        parser.exit(2, f"PTA error: {exc}\n")


# Public companion API for finite sensible and exact isothermal enthalpy segments.
from pta_segments import EnthalpySegment, SegmentInputError, analyze_enthalpy_segments


if __name__ == "__main__":
    raise SystemExit(main())
