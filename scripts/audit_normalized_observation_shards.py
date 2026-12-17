#!/usr/bin/env python3
"""Verify shard manifest continuity, byte sizes, SHA-256, gzip and CSV structure."""
import csv, gzip, hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "datasets/processed/quality-and-normalization"
manifest_path = BASE / "normalized-observations-manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
shards = manifest["shards"]
assert shards, "manifest has no shards"
assert len({s["file"] for s in shards}) == len(shards), "duplicate shard filename"
expected_start = 1
total_rows = 0
expected_header = manifest["columns"]
for item in shards:
    path = BASE / item["file"]
    assert path.is_file(), f"missing shard: {item['file']}"
    size = path.stat().st_size
    assert size == item["compressed_bytes"], f"{item['file']}: byte-size mismatch {size} != {item['compressed_bytes']}"
    digest = hashlib.sha256()
    with path.open("rb") as raw:
        for chunk in iter(lambda: raw.read(1024 * 1024), b""):
            digest.update(chunk)
    assert digest.hexdigest() == item["sha256"], f"{item['file']}: SHA-256 mismatch"
    assert item["first_observation_index"] == expected_start, f"{item['file']}: discontinuous start index"
    expected_count = item["data_rows"]
    assert item["last_observation_index"] == expected_start + expected_count - 1, f"{item['file']}: inconsistent last index"
    with gzip.open(path, "rt", encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        header = next(reader, None)
        assert header == expected_header, f"{item['file']}: header mismatch"
        count = 0
        for row in reader:
            count += 1
            assert len(row) == len(expected_header), f"{item['file']}: malformed CSV row {count + 1}"
    assert count == expected_count, f"{item['file']}: row-count mismatch {count} != {expected_count}"
    expected_start += expected_count
    total_rows += count

assert total_rows == manifest["total_data_rows"], f"total rows mismatch {total_rows} != {manifest['total_data_rows']}"
assert expected_start - 1 == manifest["total_data_rows"], "final observation index mismatch"
combined = BASE / "normalized-observations-long.csv.gz"
if combined.exists() and combined.name not in {s["file"] for s in shards}:
    print(f"NOTICE: legacy/unmanifested combined artifact exists ({combined.stat().st_size} bytes); it is excluded from the authoritative shard manifest.")
print(f"PASS: {len(shards)} shards; {total_rows:,} CSV data rows; byte sizes, SHA-256, gzip integrity, headers, row widths and index continuity verified.")
