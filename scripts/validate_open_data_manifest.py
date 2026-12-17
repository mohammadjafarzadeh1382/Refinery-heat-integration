#!/usr/bin/env python3
"""Validate the open thermal dataset manifest against all locally archived files."""
from __future__ import annotations
import csv, hashlib, json
from pathlib import Path

ROOT = Path("datasets/open-data-2022-plus")
MANIFEST = ROOT / "ACQUISITION-MANIFEST.csv"
ISSUES = ROOT / "ACQUISITION-ISSUES.csv"
REPORT = ROOT / "VALIDATION-REPORT.json"

def digest(path: Path, algorithm: str) -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    with MANIFEST.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise SystemExit("Manifest is empty")
    seen = set()
    records = {}
    failures = []
    total_bytes = 0
    for row in rows:
        rel = row["local_path"]
        if rel in seen:
            failures.append(f"duplicate manifest path: {rel}")
            continue
        seen.add(rel)
        path = Path(rel)
        if not path.is_file():
            failures.append(f"missing archived file: {rel}")
            continue
        size = path.stat().st_size
        total_bytes += size
        if size != int(row["bytes"]):
            failures.append(f"size mismatch: {rel}: {size} != {row['bytes']}")
        actual_sha = digest(path, "sha256")
        if actual_sha.lower() != row["sha256"].lower():
            failures.append(f"SHA-256 mismatch: {rel}")
        checksum = row.get("zenodo_checksum", "")
        if checksum:
            if ":" not in checksum:
                failures.append(f"invalid source checksum syntax: {rel}: {checksum}")
            else:
                algorithm, expected = checksum.split(":", 1)
                try:
                    actual = digest(path, algorithm.lower())
                    if actual.lower() != expected.lower():
                        failures.append(f"Zenodo {algorithm} mismatch: {rel}")
                except (ValueError, OSError) as exc:
                    failures.append(f"cannot verify source checksum for {rel}: {exc}")
            if row["status"] != "downloaded_source_checksum_and_sha256_verified":
                failures.append(f"incorrect verification status for {rel}: {row['status']}")
        elif row["status"] != "sha256_computed_no_source_checksum":
            failures.append(f"incorrect no-source-checksum status for {rel}: {row['status']}")
        records[row["record_id"]] = records.get(row["record_id"], 0) + 1

    with ISSUES.open(encoding="utf-8-sig", newline="") as f:
        issue_rows = list(csv.DictReader(f))
    report = {
        "status": "PASS" if not failures else "FAIL",
        "manifest_file_count": len(rows),
        "unique_zenodo_records": len(records),
        "files_per_record": records,
        "verified_total_bytes": total_bytes,
        "acquisition_issue_count": len(issue_rows),
        "sha256_and_source_checksum_failures": failures,
        "checks": [
            "manifest paths unique",
            "all manifest files exist",
            "archived file sizes match manifest",
            "SHA-256 values match manifest",
            "Zenodo source checksums match where provided",
            "verification status labels are truthful"
        ]
    }
    REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 1 if failures else 0

if __name__ == "__main__":
    raise SystemExit(main())
