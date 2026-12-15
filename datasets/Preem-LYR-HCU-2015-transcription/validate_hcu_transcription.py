#!/usr/bin/env python3
"""Basic structural and arithmetic checks for the Preem HCU appendix transcription."""
from __future__ import annotations
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent
def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))
def main() -> None:
    streams = read_rows(ROOT / "streams-table-9-1-source-transcription.csv")
    temps = read_rows(ROOT / "temperature-measurements-table-9-2-source-transcription.csv")
    assert len(streams) == 19, f"Expected 19 Table 9.1 rows, found {len(streams)}"
    assert len(temps) == 32, f"Expected 32 Table 9.2 rows, found {len(temps)}"
    assert len({r["stream_id"] for r in streams}) == 19, "Duplicate stream IDs"
    assert len({r["temperature_variable"] for r in temps}) == 32, "Duplicate temperature IDs"
    maximum = 0.0
    for row in streams:
        q, t0, t1, fcp = (float(row[k]) for k in ("Q_MW_source","tstart_C_source","ttarget_C_source","FCP_source_value"))
        span = abs(t1-t0)
        assert span > 0, f"Zero endpoint temperature span: {row['stream_id']}"
        diff = abs(fcp-q/span)/abs(fcp)*100
        maximum = max(maximum,diff)
        assert diff < 0.02, f"FCP numeric mismatch for {row['stream_id']}: {diff:.6f}%"
    print(f"PASS: {len(streams)} stream rows; {len(temps)} temperature rows.")
    print(f"PASS: FCP numeric ratio check; maximum relative difference {maximum:.6f}%.")
    print("NOTE: numerical consistency only; not independent plant validation.")
if __name__ == "__main__":
    main()
