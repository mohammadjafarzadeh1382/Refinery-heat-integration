#!/usr/bin/env python3
"""Reproduce published minimum-utility targets for an external HEN benchmark."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from pta import Stream
from scripts.independent_pta_validation import independent_interval_targets

CASE = ROOT / "datasets/benchmarks/Tjoe-Linnhoff-modified-Case1-2022/streams.csv"
DTMIN_C = 19.0
PUBLISHED_QHMIN_KW = 12410.0
PUBLISHED_QCMIN_KW = 10323.0
SOURCE_TARGET_TOLERANCE_KW = 1.0


def load_case():
    streams = []
    with CASE.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            streams.append(Stream(
                row["stream_id"], row["role"],
                float(row["supply_temperature_C"]),
                float(row["target_temperature_C"]),
                float(row["heat_capacity_flow_kW_per_K"]),
            ))
    digest = hashlib.sha256(CASE.read_bytes()).hexdigest()
    return streams, digest


def run():
    streams, digest = load_case()
    targets = independent_interval_targets(streams, DTMIN_C)
    qh_diff = abs(targets["QHmin_kW"] - PUBLISHED_QHMIN_KW)
    qc_diff = abs(targets["QCmin_kW"] - PUBLISHED_QCMIN_KW)
    passed = qh_diff <= SOURCE_TARGET_TOLERANCE_KW and qc_diff <= SOURCE_TARGET_TOLERANCE_KW
    return {
        "validation_id": "EXTERNAL-HEN-BENCHMARK-TJOE-LINNHOFF-MODIFIED-CASE1-v1",
        "source": "Xu et al. (2022), Processes 10(8), 1459, Case Study 1, Table 2",
        "doi": "10.3390/pr10081459",
        "input_path": str(CASE.relative_to(ROOT)),
        "input_sha256": digest,
        "stream_count": len(streams),
        "delta_T_min_C": DTMIN_C,
        "published_targets_kW": {"QHmin": PUBLISHED_QHMIN_KW, "QCmin": PUBLISHED_QCMIN_KW},
        "independently_reproduced_targets_kW": targets,
        "absolute_differences_kW": {"QHmin": qh_diff, "QCmin": qc_diff},
        "acceptance_tolerance_kW": SOURCE_TARGET_TOLERANCE_KW,
        "status": "PASS" if passed else "FAIL",
        "interpretation": "External literature benchmark reproduction using displayed rounded CP and temperatures; not plant or sensor validation."
    }


if __name__ == "__main__":
    report = run()
    output = ROOT / "results/validation/EXTERNAL-HEN-BENCHMARK-TJOE-LINNHOFF-v1.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": report["status"], "output": str(output.relative_to(ROOT)),
                      "QHmin_kW": report["independently_reproduced_targets_kW"]["QHmin_kW"],
                      "QCmin_kW": report["independently_reproduced_targets_kW"]["QCmin_kW"]}, indent=2))
    raise SystemExit(0 if report["status"] == "PASS" else 1)
