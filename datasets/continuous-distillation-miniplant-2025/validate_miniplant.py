#!/usr/bin/env python3
"""Metadata and optional raw-archive gate for the TUM continuous distillation dataset.

Run from repository root:
    python datasets/continuous-distillation-miniplant-2025/validate_miniplant.py

Without the original Zenodo ZIP, this validates only metadata/audit manifests and
reports the data payload as BLOCKED. If the ZIP is later added at raw/
ContinuousDistillationData.zip, it verifies the source MD5 and ZIP integrity and
prints a safe archive inventory. It does not extract or modify source files.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
RAW_ARCHIVE = ROOT / "raw" / "ContinuousDistillationData.zip"
EXPECTED_MD5 = "9d57e894374486e130ff9885cd741f7e"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def read_csv(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def md5_file(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_metadata() -> dict:
    manifest = json.loads((ROOT / "archive-manifest.json").read_text(encoding="utf-8"))
    require(manifest["dataset_doi"] == "10.5281/zenodo.17628963", "Dataset DOI mismatch")
    require(manifest["paper_doi"] == "10.1038/s41597-026-08308-7", "Paper DOI mismatch")
    require(manifest["source_filename"] == "ContinuousDistillationData.zip", "Source filename mismatch")
    require(manifest["source_md5_expected"] == EXPECTED_MD5, "Expected source MD5 mismatch")
    require(manifest["license"] == "CC BY 4.0", "Dataset licence mismatch")
    require(manifest["archive_acquired"] is False, "Manifest must not claim archive acquired before verification")

    scenarios = read_csv(ROOT / "scenario-scope.csv")
    require({r["scenario_id"] for r in scenarios} == {"A", "B", "C"}, "Scenario inventory must contain A/B/C exactly once")
    require(len(scenarios) == 3, "Scenario inventory row count must be 3")

    variables = read_csv(ROOT / "variable-provenance.csv")
    require(len(variables) >= 10, "Variable provenance map unexpectedly short")
    bottoms = next(r for r in variables if r["variable_family"] == "Bottoms flow")
    require("Derived" in bottoms["measurement_or_derivation"], "Bottoms-flow values must remain classified as derived")
    coriolis = next(r for r in variables if r["variable_family"] == "Coriolis flow meters")
    require("Direct meter" in coriolis["measurement_or_derivation"], "Coriolis flows must remain classified as direct meter readings")

    labels = read_csv(ROOT / "anomaly-label-schema.csv")
    require(len(labels) == 9, "Expected five common, three advanced and one natural-anomaly label definitions")
    common = [r for r in labels if r["label_family"] == "common"]
    advanced = [r for r in labels if r["label_family"] == "advanced"]
    natural = [r for r in labels if r["label_family"] == "natural_anomaly"]
    require(len(common) == 5 and len(advanced) == 3 and len(natural) == 1, "Anomaly-label family counts mismatch")
    require(all(r["allowed_values"] == "0|1" for r in common + natural), "Binary label domains must be 0|1")
    require(all(r["allowed_values"] == "0|1|2|3" for r in advanced), "Advanced label domains must be 0|1|2|3")

    version_log = (ROOT / "SOURCE-VERSION-AND-DISCREPANCY-LOG.md").read_text(encoding="utf-8")
    require("630 hours" in version_log and "580 hours" in version_log, "Duration discrepancy must remain documented")
    require("2.5 GB" in version_log and "263.7 MB" in version_log and "3.6 MB" in version_log, "Displayed volume discrepancy must remain documented")
    scope = (ROOT / "SCIENTIFIC-SCOPE-AND-EXCLUSIONS.md").read_text(encoding="utf-8").lower()
    require("fouling" in scope and "not" in scope, "Fouling exclusion must be documented")

    return manifest


def validate_archive() -> bool:
    if not RAW_ARCHIVE.is_file():
        print("BLOCKED: original Zenodo ZIP is not present; checksum, ZIP, extraction and row-level QA were not run.")
        return False

    actual_md5 = md5_file(RAW_ARCHIVE)
    require(actual_md5 == EXPECTED_MD5, f"Source ZIP MD5 mismatch: {actual_md5}")
    with zipfile.ZipFile(RAW_ARCHIVE) as archive:
        bad_member = archive.testzip()
        require(bad_member is None, f"ZIP CRC failure in member: {bad_member}")
        names = archive.namelist()
        require(names, "ZIP archive is empty")
        safe_names = []
        for name in names:
            posix = PurePosixPath(name)
            require(not posix.is_absolute() and ".." not in posix.parts, f"Unsafe ZIP member path: {name}")
            safe_names.append(name)
        csv_count = sum(name.lower().endswith(".csv") for name in safe_names)
        yaml_count = sum(name.lower().endswith((".yaml", ".yml")) for name in safe_names)
        print(f"PASS: ZIP MD5 verified: {actual_md5}")
        print(f"PASS: ZIP CRC check; {len(names)} members, {csv_count} CSV files, {yaml_count} YAML files")
        print(f"PASS: SHA-256: {sha256_file(RAW_ARCHIVE)}")
        for info in archive.infolist():
            print(f"ARCHIVE_MEMBER: {info.file_size}\t{info.filename}")
    return True


def main() -> int:
    manifest = validate_metadata()
    print("PASS: Zenodo and paper identifiers, rights, scenario metadata and discrepancy register")
    print("PASS: direct-versus-derived signal provenance map")
    print("PASS: common/advanced anomaly label schema and domains")
    print("PASS: source duration and displayed data-volume conflicts retained")
    if validate_archive():
        print("ARCHIVE_STATUS: ACQUIRED_AND_MD5_VERIFIED; row-level CSV/YAML validation is a subsequent gate")
    else:
        print("ARCHIVE_STATUS: NOT_ACQUIRED; METADATA_ONLY_QA")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
