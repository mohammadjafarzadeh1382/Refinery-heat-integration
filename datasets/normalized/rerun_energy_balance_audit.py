#!/usr/bin/env python3
"""Recalculate the archived 180-row energy-balance audit without circular checks.

This script recalculates only rows explicitly marked as having independently
reported source Q and CP. It preserves all source values and marks all other
provenance classes as non-independent. It does not claim to re-extract PDFs;
the source table transcription and provenance fields remain the evidence base.
"""
from __future__ import annotations
import argparse, csv, math
from collections import Counter
from pathlib import Path

DIRECT = {"reported_Q_and_CP", "reported_Q_and_CP_cross_source_table", "reported_source_CP_and_enthalpy_change"}

def f(x):
    if x is None or str(x).strip() == "":
        return None
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", type=Path, default=Path("datasets/normalized/stream-energy-balance-audit-detail.csv"))
    p.add_argument("--output", type=Path, default=Path("datasets/normalized/stream-energy-balance-audit-rerun-2026-12-16.csv"))
    p.add_argument("--summary", type=Path, default=Path("datasets/normalized/stream-energy-balance-audit-rerun-summary-2026-12-16.csv"))
    a = p.parse_args()
    with a.input.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        rows = list(reader)
        fields = list(reader.fieldnames or [])
    if len(rows) != 180:
        raise SystemExit(f"Expected 180 audit rows; found {len(rows)}")
    counts = Counter()
    direct_by_dataset = {}
    summary_by_dataset = {}
    for r in rows:
        q, cp, dt = f(r["source_Q_kW"]), f(r["source_CP_kW_per_K"]), f(r["deltaT_K"])
        if r["CP_provenance"] in DIRECT and None not in (q, cp, dt):
            calc = cp * dt
            diff = 100.0 * abs(calc-q) / abs(q) if q else (0.0 if calc == 0 else math.inf)
            r["calculated_Q_kW"] = f"{calc:.12g}"
            r["relative_difference_percent"] = f"{diff:.12g}"
            r["energy_balance_status"] = ("PASS_ROUNDING" if diff <= 0.1 else
                                          "REVIEW_SMALL_MISMATCH" if diff <= 1.0 else
                                          "FAIL_MAJOR_MISMATCH")
            direct_by_dataset[r["dataset_id"]] = direct_by_dataset.get(r["dataset_id"], 0) + 1
        else:
            r["calculated_Q_kW"] = ""
            r["relative_difference_percent"] = ""
        status = r["energy_balance_status"]
        counts[status] += 1
        s = summary_by_dataset.setdefault(r["dataset_id"], {"rows":0,"direct":0,"derived":0,"missing":0,"maxdiff":0.0,"over01":0})
        s["rows"] += 1
        if status in {"PASS_ROUNDING","REVIEW_SMALL_MISMATCH","FAIL_MAJOR_MISMATCH"}:
            s["direct"] += 1
            d = f(r["relative_difference_percent"]) or 0.0
            s["maxdiff"] = max(s["maxdiff"], d)
            s["over01"] += int(d > 0.1)
        elif status == "NOT_CHECKABLE_SOURCE_CP_MISSING":
            s["missing"] += 1
        else:
            s["derived"] += 1
    a.output.parent.mkdir(parents=True, exist_ok=True)
    with a.output.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(rows)
    summary_fields = ["dataset_id","source_rows","direct_source_CP_Q_checks","derived_not_independent","source_CP_missing_or_other","max_direct_difference_percent","streams_over_0.1_percent"]
    with a.summary.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=summary_fields); w.writeheader()
        for ds, s in sorted(summary_by_dataset.items()):
            w.writerow({"dataset_id":ds,"source_rows":s["rows"],"direct_source_CP_Q_checks":s["direct"],"derived_not_independent":s["derived"],"source_CP_missing_or_other":s["missing"],"max_direct_difference_percent":("" if not s["direct"] else f'{s["maxdiff"]:.12g}'),"streams_over_0.1_percent":s["over01"]})
    print(f"Rows audited: {len(rows)}")
    for k,v in sorted(counts.items()): print(f"{k}: {v}")
    print(f"Wrote: {a.output}")
    print(f"Wrote: {a.summary}")

if __name__ == "__main__":
    main()
