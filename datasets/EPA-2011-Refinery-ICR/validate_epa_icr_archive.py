#!/usr/bin/env python3
"""Verify EPA ICR public binary archive and Component 3 public transcriptions.

Checks repository integrity and reproducibility only. It does not certify EPA
measurements, establish CBI status beyond the cited public release, or turn
feed-chemistry records into process-stream/HEN data.
"""
from __future__ import annotations

import csv
import hashlib
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATASET = ROOT / "datasets" / "EPA-2011-Refinery-ICR"
BINARY_ROOT = ROOT / "datasets" / "raw-public-binaries"
MANIFEST = BINARY_ROOT / "ACQUISITION-MANIFEST.csv"
CROSSWALK = DATASET / "EPA-DOCKET-ITEM-CROSSWALK.csv"
EXPECTED_EPA_FILES = 15
EXPECTED_PDF_IDS = {"0074", "0076", "0078", "0079", "0080", "0081", "0082", "0083", "0084", "0085", "0086"}
ACCDB_SIGNATURE = bytes.fromhex("000100005374616E6461726420414345204442")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_binaries() -> tuple[int, int]:
    rows = [r for r in read_csv(MANIFEST) if r["path"].startswith("EPA/")]
    if len(rows) != EXPECTED_EPA_FILES:
        raise AssertionError(f"Expected {EXPECTED_EPA_FILES} EPA manifest rows, found {len(rows)}")
    seen: set[str] = set()
    total_bytes = 0
    pdf_ids: set[str] = set()
    for row in rows:
        rel = row["path"]
        if rel in seen:
            raise AssertionError(f"Duplicate manifest path: {rel}")
        seen.add(rel)
        if row["status"] != "downloaded" or row["http_status"] != "200":
            raise AssertionError(f"EPA source is not marked as successfully downloaded: {rel}")
        path = BINARY_ROOT / rel
        if not path.is_file():
            raise AssertionError(f"Archived source file is missing: {path}")
        actual_size = path.stat().st_size
        if actual_size != int(row["bytes"]):
            raise AssertionError(f"Byte-size mismatch for {rel}: {actual_size} != {row['bytes']}")
        actual_hash = sha256(path)
        if actual_hash.lower() != row["sha256"].lower():
            raise AssertionError(f"SHA-256 mismatch for {rel}")
        with path.open("rb") as stream:
            signature = stream.read(19)
        suffix = path.suffix.lower()
        if suffix == ".pdf" and not signature.startswith(b"%PDF-"):
            raise AssertionError(f"PDF signature mismatch: {rel}")
        if suffix == ".zip":
            with zipfile.ZipFile(path) as archive:
                bad = archive.testzip()
                if bad is not None:
                    raise AssertionError(f"Corrupt ZIP member {bad} in {rel}")
        if suffix == ".accdb" and signature != ACCDB_SIGNATURE:
            raise AssertionError(f"Access ACE database signature mismatch: {rel}")
        if suffix == ".pdf":
            pdf_ids.add(path.name[:4])
        total_bytes += actual_size
    if pdf_ids != EXPECTED_PDF_IDS:
        raise AssertionError(f"Unexpected EPA docket PDF set: {sorted(pdf_ids)}")
    return len(rows), total_bytes


def validate_crosswalk() -> int:
    rows = read_csv(CROSSWALK)
    if len(rows) < 18:
        raise AssertionError(f"Expected at least 18 EPA crosswalk entries, found {len(rows)}")
    docket_ids = {r["docket_document_id"] for r in rows if r["docket_document_id"]}
    if not EXPECTED_PDF_IDS.issubset(docket_ids):
        raise AssertionError("Crosswalk is missing one or more mirrored docket memorandum IDs")
    if not any(r["component"] == "3" and r["download_status"] == "not_mirrored_excel" for r in rows):
        raise AssertionError("Crosswalk must explicitly retain the missing Component 3 workbook")
    if not any(r["component"] == "1-4" and r["download_status"] == "not_mirrored" for r in rows):
        raise AssertionError("Crosswalk must explicitly retain access/review boundary for facility submissions")
    return len(rows)


def validate_component3() -> None:
    script = DATASET / "validate_component3_public_extracts.py"
    subprocess.run([sys.executable, str(script)], check=True, cwd=ROOT)


def main() -> None:
    binary_count, total_bytes = validate_binaries()
    crosswalk_count = validate_crosswalk()
    validate_component3()
    print("EPA ICR archive validation passed.")
    print(f"Verified original EPA binary files: {binary_count}")
    print(f"Verified original EPA binary bytes: {total_bytes}")
    print(f"EPA docket/component crosswalk rows: {crosswalk_count}")
    print("Verified SHA-256, byte sizes, PDF signatures, ZIP integrity and ACCDB signature.")
    print("Component 3 CSV structural/arithmetic checks passed.")
    print("Scope note: no CBI data; no claim of complete stream-level HEN or historian coverage.")


if __name__ == "__main__":
    main()
