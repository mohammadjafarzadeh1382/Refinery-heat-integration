#!/usr/bin/env python3
"""Write a deterministic JSON report for the full Nynas stream-table PTA case."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from nynas_pta_benchmark import run_nynas_pta


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dtmin", type=float, default=10.0)
    parser.add_argument("--output", default="results/benchmarks/NYNAS-2011-FULL-STREAM-TABLE.json")
    args = parser.parse_args()
    result = run_nynas_pta(args.dtmin)
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "case_id": result["case_id"],
        "stream_count": result["counts"]["segment_count"],
        "delta_T_min_C": result["parameters"]["delta_T_min_C"],
        "targets": result["targets"],
        "source_sha256": result["input"]["source_sha256"],
        "output": str(path),
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
