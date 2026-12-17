#!/usr/bin/env python3
"""Acquire the pinned OIL-019 synthetic sample CSVs from Hugging Face."""
from __future__ import annotations
import csv, hashlib, json
from pathlib import Path
from urllib.parse import quote
import requests

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "datasets/synthetic-refinery-data/OIL-019-XpertSystems"
RAW = BASE / "raw"
PROCESSED = BASE / "processed"
HF_REPO = "xpertsystems/oil019-sample"
REVISION = "a57667616d96ded1ea754097b08ae5c0871013b8"
EXPECTED = {
    "refinery_units.csv": (360, 5),
    "distillation_columns.csv": (25500, 6),
    "cracking_operations.csv": (18400, 6),
    "process_control_loops.csv": (108000, 6),
    "heat_exchanger_network.csv": (43200, 5),
    "refinery_alarm_events.csv": (5000, 6),
    "blending_operations.csv": (10000, 5),
    "refinery_labels.csv": (360, 4),
}
HEADERS = {"User-Agent": "Refinery-heat-integration-research/1.0"}

def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()

def get(url):
    response = requests.get(url, headers=HEADERS, timeout=(30, 240))
    response.raise_for_status()
    return response.content

def main():
    RAW.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    (PROCESSED / "ACQUISITION-ERROR.log").unlink(missing_ok=True)
    tree_url = f"https://huggingface.co/api/datasets/{HF_REPO}/tree/{REVISION}?recursive=true&expand=true"
    tree_bytes = get(tree_url)
    tree = json.loads(tree_bytes.decode("utf-8"))
    (RAW / "upstream-tree.json").write_bytes(tree_bytes)

    csv_items = {Path(item["path"]).name: item for item in tree if item.get("type") == "file" and item["path"].lower().endswith(".csv")}
    if set(csv_items) != set(EXPECTED):
        raise AssertionError(f"CSV file set mismatch. Found: {sorted(csv_items)}")
    manifest_files = []
    for filename, (expected_rows, expected_cols) in EXPECTED.items():
        item = csv_items[filename]
        source_path = item["path"]
        url = f"https://huggingface.co/datasets/{HF_REPO}/resolve/{REVISION}/{quote(source_path, safe='/')}?download=true"
        data = get(url)
        path = RAW / filename
        path.write_bytes(data)
        actual_sha = sha256_bytes(data)
        if item.get("size") is not None and len(data) != int(item["size"]):
            raise AssertionError(f"{filename}: byte size {len(data)} != HF API size {item['size']}")
        lfs = item.get("lfs") or {}
        expected_oid = lfs.get("oid", "")
        if expected_oid.startswith("sha256:"):
            expected_oid = expected_oid.split(":", 1)[1]
        if expected_oid and expected_oid != actual_sha:
            raise AssertionError(f"{filename}: SHA-256 differs from Hugging Face LFS object id")

        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream)
            header = next(reader, [])
            rows = sum(1 for _ in reader)
        if (rows, len(header)) != (expected_rows, expected_cols):
            raise AssertionError(f"{filename}: expected {expected_rows}x{expected_cols}, found {rows}x{len(header)}")
        manifest_files.append({
            "filename": filename, "upstream_path": source_path,
            "bytes": len(data), "sha256": actual_sha,
            "rows": rows, "columns": len(header), "header": header,
            "upstream_oid": item.get("oid", ""),
            "lfs_sha256": expected_oid,
        })

    readme_url = f"https://huggingface.co/datasets/{HF_REPO}/resolve/{REVISION}/README.md?download=true"
    readme = get(readme_url)
    (RAW / "UPSTREAM-README.md").write_bytes(readme)
    manifest = {
        "source_repo": HF_REPO,
        "revision": REVISION,
        "revision_url": f"https://huggingface.co/datasets/{HF_REPO}/tree/{REVISION}",
        "license": "cc-by-nc-4.0",
        "sample_version": "1.0.0",
        "default_seed": 42,
        "generated_utc": "2026-05-22T14:00:14Z",
        "publisher_reported_total_rows": 210820,
        "downloaded_csv_count": len(manifest_files),
        "downloaded_total_rows": sum(x["rows"] for x in manifest_files),
        "downloaded_total_bytes": sum(x["bytes"] for x in manifest_files),
        "files": manifest_files,
    }
    (PROCESSED / "acquisition-manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + chr(10), encoding="utf-8")
    lines = [
        "# OIL-019 sample — acquired source inventory", "",
        f"- Hugging Face repository: {HF_REPO}",
        f"- Pinned revision: {REVISION}",
        "- License: CC-BY-NC-4.0 (non-commercial only)",
        f"- CSV files: {len(manifest_files)}",
        f"- Rows: {manifest['downloaded_total_rows']:,}",
        f"- Raw CSV bytes: {manifest['downloaded_total_bytes']:,}",
        "",
        "| File | Rows | Columns | Bytes | SHA-256 |",
        "|---|---:|---:|---:|---|",
    ]
    for item in manifest_files:
        lines.append(f"| {item['filename']} | {item['rows']:,} | {item['columns']} | {item['bytes']:,} | {item['sha256']} |")
    lines.extend(["", "The sample is explicitly synthetic. Archiving it does not convert it into measured refinery data. Its CC-BY-NC-4.0 license excludes commercial reuse.", ""])
    (PROCESSED / "ACQUISITION-REPORT.md").write_text(chr(10).join(lines), encoding="utf-8")
    print(f"Downloaded {len(manifest_files)} CSV files from pinned HF revision {REVISION}")
    print(f"Rows: {manifest['downloaded_total_rows']}; raw CSV bytes: {manifest['downloaded_total_bytes']}")
    for item in manifest_files:
        print(f"- {item['filename']}: {item['rows']} rows x {item['columns']} columns; {item['bytes']} bytes; sha256 {item['sha256']}")
    print("All publisher-reported row/column counts and available SHA-256 object IDs verified.")

if __name__ == "__main__":
    main()
