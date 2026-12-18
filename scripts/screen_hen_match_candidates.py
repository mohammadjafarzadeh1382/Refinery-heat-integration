#!/usr/bin/env python3
"""Build a pinch-zone stream-pair compatibility graph from EXP-18 segments.

A positive shifted-temperature overlap is only a necessary screening condition.
This script does not allocate exchanger duties or prove a feasible HEN topology.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "results/hen-screening/EXP-18-PINCH-SEGMENTATION-2026-12-18.csv"
DEFAULT_OUTPUT = ROOT / "results/hen-screening/EXP-19-MATCH-COMPATIBILITY-CANDIDATES-2026-12-18.csv"


def load_segments(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def candidates(rows: list[dict], tolerance: float = 1e-9) -> list[dict]:
    output = []
    case_ids = sorted({row["case_id"] for row in rows})
    for case_id in case_ids:
        case_rows = [r for r in rows if r["case_id"] == case_id]
        for zone in ("above", "below"):
            segments = []
            for row in case_rows:
                low = float(row["shifted_low_C"])
                high = float(row["shifted_high_C"])
                pinch = float(row["pinch_shifted_C"])
                cp = float(row["CP_kW_per_K"])
                if zone == "above":
                    low = max(low, pinch)
                else:
                    high = min(high, pinch)
                if high - low > tolerance and cp > 0:
                    segments.append({
                        "stream_id": row["stream_id"],
                        "role": row["role"].strip().lower(),
                        "cp": cp, "low": low, "high": high,
                    })
            hot = [s for s in segments if s["role"] == "hot"]
            cold = [s for s in segments if s["role"] == "cold"]
            for h in hot:
                for c in cold:
                    low = max(h["low"], c["low"])
                    high = min(h["high"], c["high"])
                    if high - low > tolerance:
                        output.append({
                            "case_id": case_id, "zone": zone,
                            "hot_stream_id": h["stream_id"],
                            "cold_stream_id": c["stream_id"],
                            "overlap_shifted_low_C": low,
                            "overlap_shifted_high_C": high,
                            "overlap_width_K": high - low,
                            "hot_CP_kW_per_K": h["cp"],
                            "cold_CP_kW_per_K": c["cp"],
                            "screen_status": "CANDIDATE_ONLY_NOT_MATCH_ALLOCATION",
                        })
    return output


def _csv_value(value):
    """Serialize numeric outputs canonically across Python/runtime versions."""
    if isinstance(value, float):
        return format(value, ".12g")
    return value


def write_candidates(rows: list[dict], path: Path) -> None:
    """Write stable UTF-8 CSV bytes (LF line endings and canonical numbers)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\\n")
        writer.writeheader()
        writer.writerows([{key: _csv_value(value) for key, value in row.items()} for row in rows])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    rows = candidates(load_segments(args.input))
    write_candidates(rows, args.output)
    counts = {}
    for row in rows:
        key = f'{row["case_id"]}:{row["zone"]}'
        counts[key] = counts.get(key, 0) + 1
    print(f"Wrote {len(rows)} candidate pairs to {args.output}")
    for key, count in sorted(counts.items()):
        print(f"{key}: {count}")
    print("LIMIT: overlap candidates are necessary-screening evidence only; no duty allocation or network feasibility is established.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
