#!/usr/bin/env python3
"""Run the NRCan composite delayed-coker arithmetic and local PTA regression."""
import json

from nrcan_benchmark import run_nrcan_regression


if __name__ == "__main__":
    result = run_nrcan_regression()
    print(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True))
