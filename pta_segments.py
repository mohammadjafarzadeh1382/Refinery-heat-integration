"""Enthalpy-segment heat cascade with native isothermal segments.

This module complements pta.py's constant-CP Stream API. A segment is either
sensible (different endpoint temperatures) or isothermal (equal endpoints and
a finite duty). Isothermal duties are discrete cascade jumps at the correctly
shifted temperature; no epsilon temperature span or artificial CP is used.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import math
from typing import Any, Sequence


class SegmentInputError(ValueError):
    """Raised when an enthalpy segment is incomplete or inconsistent."""


@dataclass(frozen=True)
class EnthalpySegment:
    segment_id: str
    role: str
    supply_temperature_C: float
    target_temperature_C: float
    duty_kW: float
    segment_class: str = "process"
    utility_grade: str | None = None

    def __post_init__(self) -> None:
        if not self.segment_id or not self.segment_id.strip():
            raise SegmentInputError("segment_id must be non-empty")
        role = self.role.strip().lower()
        if role not in {"hot", "cold"}:
            raise SegmentInputError("role must be 'hot' or 'cold'")
        vals = (self.supply_temperature_C, self.target_temperature_C, self.duty_kW)
        if not all(math.isfinite(float(x)) for x in vals):
            raise SegmentInputError("temperatures and duty must be finite")
        if self.duty_kW < 0:
            raise SegmentInputError("duty_kW must be non-negative")
        if role == "hot" and self.supply_temperature_C < self.target_temperature_C:
            raise SegmentInputError("hot segment must cool")
        if role == "cold" and self.supply_temperature_C > self.target_temperature_C:
            raise SegmentInputError("cold segment must heat")
        if self.segment_class not in {"process", "utility"}:
            raise SegmentInputError("segment_class must be 'process' or 'utility'")
        object.__setattr__(self, "role", role)

    @property
    def isothermal(self) -> bool:
        return self.supply_temperature_C == self.target_temperature_C

    @property
    def effective_cp_kW_per_K(self) -> float | None:
        span = abs(self.target_temperature_C - self.supply_temperature_C)
        return None if span == 0 else self.duty_kW / span


def analyze_enthalpy_segments(
    segments: Sequence[EnthalpySegment],
    delta_T_min_C: float,
    *,
    case_id: str = "segmented-case",
    input_metadata: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Run a heat cascade over sensible and isothermal enthalpy segments.

    Hot isothermal heat release is a positive jump at T-ΔTmin/2; cold
    isothermal heat demand is a negative jump at T+ΔTmin/2. Utility-class
    segments are retained and reported, but callers must decide whether they
    belong inside the process boundary before requesting process utility targets.
    """
    dt = float(delta_T_min_C)
    if not math.isfinite(dt) or dt < 0:
        raise SegmentInputError("delta_T_min_C must be finite and non-negative")
    ids = [s.segment_id for s in segments]
    if len(ids) != len(set(ids)):
        raise SegmentInputError("segment_id values must be unique")
    half = dt / 2.0
    sensible: list[tuple[EnthalpySegment, float, float, float]] = []
    events: dict[float, dict[str, float]] = {}
    boundaries: set[float] = set()
    total_hot = 0.0
    total_cold = 0.0
    for s in segments:
        if s.duty_kW == 0:
            continue
        if s.role == "hot":
            total_hot += s.duty_kW
        else:
            total_cold += s.duty_kW
        if s.isothermal:
            shifted = s.supply_temperature_C - half if s.role == "hot" else s.supply_temperature_C + half
            item = events.setdefault(shifted, {"hot_release_kW": 0.0, "cold_demand_kW": 0.0})
            key = "hot_release_kW" if s.role == "hot" else "cold_demand_kW"
            item[key] += s.duty_kW
            boundaries.add(shifted)
        else:
            cp = s.duty_kW / abs(s.target_temperature_C - s.supply_temperature_C)
            if s.role == "hot":
                high, low = s.supply_temperature_C - half, s.target_temperature_C - half
            else:
                high, low = s.target_temperature_C + half, s.supply_temperature_C + half
            sensible.append((s, high, low, cp))
            boundaries.update((high, low))

    ordered = sorted(boundaries, reverse=True)
    scale = max(total_hot, total_cold, 1.0)
    heat_tol = max(1e-10, scale * 1e-10)
    cumulative = 0.0
    cascade_values = [0.0]
    interval_rows: list[dict[str, Any]] = []
    event_rows: list[dict[str, Any]] = []

    for i, boundary in enumerate(ordered):
        event = events.get(boundary, {"hot_release_kW": 0.0, "cold_demand_kW": 0.0})
        jump = event["hot_release_kW"] - event["cold_demand_kW"]
        before = cumulative
        cumulative += jump
        if jump != 0:
            event_rows.append({
                "shifted_temperature_C": boundary,
                **event,
                "cascade_before_kW": before,
                "cascade_after_kW": cumulative,
            })
            cascade_values.append(cumulative)
        if i == len(ordered) - 1:
            continue
        next_boundary = ordered[i + 1]
        width = boundary - next_boundary
        if width <= 0:
            continue
        mid = (boundary + next_boundary) / 2.0
        active_hot = [(s.segment_id, cp) for s, hi, lo, cp in sensible
                      if s.role == "hot" and lo < mid < hi]
        active_cold = [(s.segment_id, cp) for s, hi, lo, cp in sensible
                       if s.role == "cold" and lo < mid < hi]
        cp_hot = math.fsum(cp for _, cp in active_hot)
        cp_cold = math.fsum(cp for _, cp in active_cold)
        delta_h = (cp_hot - cp_cold) * width
        before_interval = cumulative
        cumulative += delta_h
        interval_rows.append({
            "shifted_high_C": boundary,
            "shifted_low_C": next_boundary,
            "active_hot_segments": [x[0] for x in active_hot],
            "active_cold_segments": [x[0] for x in active_cold],
            "sum_CP_hot_kW_per_K": cp_hot,
            "sum_CP_cold_kW_per_K": cp_cold,
            "delta_H_kW": delta_h,
            "cascade_before_kW": before_interval,
            "cascade_after_kW": cumulative,
        })
        cascade_values.append(cumulative)

    qh = max(0.0, -min(cascade_values, default=0.0))
    qc = cumulative + qh
    if abs(qc) <= heat_tol:
        qc = 0.0
    if qc < -heat_tol:
        raise ArithmeticError("cold utility target is negative beyond tolerance")
    residual = (total_hot - total_cold) - (qc - qh)
    if abs(residual) > heat_tol * 10:
        raise ArithmeticError("segmented cascade energy identity does not close")
    recovery_hot = total_hot - qc
    recovery_cold = total_cold - qh
    if abs(recovery_hot - recovery_cold) > heat_tol * 10:
        raise ArithmeticError("segmented heat-recovery identities do not close")

    return {
        "schema_version": "1.0.0",
        "engine": {"name": "PTA enthalpy-segment cascade", "version": "0.1.0"},
        "case_id": case_id,
        "parameters": {"delta_T_min_C": dt, "temperature_shift_each_side_C": half,
                       "numerical_tolerance_kW": heat_tol},
        "counts": {"segment_count": len(segments),
                   "sensible_segment_count": sum(not s.isothermal for s in segments),
                   "isothermal_segment_count": sum(s.isothermal for s in segments),
                   "utility_segment_count": sum(s.segment_class == "utility" for s in segments),
                   "interval_count": len(interval_rows), "isothermal_event_count": len(event_rows)},
        "targets": {"total_hot_enthalpy_kW": total_hot, "total_cold_enthalpy_kW": total_cold,
                    "minimum_hot_utility_QHmin_kW": qh, "minimum_cold_utility_QCmin_kW": qc,
                    "maximum_process_heat_recovery_kW": max(0.0, (recovery_hot + recovery_cold) / 2.0),
                    "energy_identity_residual_kW": residual},
        "events": event_rows,
        "intervals": interval_rows,
        "segments": [asdict(s) | {"isothermal": s.isothermal,
                                  "effective_cp_kW_per_K": s.effective_cp_kW_per_K} for s in segments],
        "input": dict(input_metadata or {}),
        "limitations": [
            "Constant effective CP within each sensible segment.",
            "Isothermal segments are represented as exact enthalpy jumps at their shifted temperature.",
            "Utility-class segments are reported but are not automatically excluded from or added to the process boundary.",
            "This is heat-cascade targeting, not exchanger-network design or measured plant validation.",
        ],
    }
