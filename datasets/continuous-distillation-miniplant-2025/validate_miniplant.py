#!/usr/bin/env python3
"""Metadata and archived Zenodo ZIP validation for the TUM continuous distillation dataset.

The source ZIP is kept once under datasets/raw-public-binaries/Ancillary-lab-data/.
This validator uses that immutable repository copy as a fallback; it does not
extract or rewrite the archive. CSV/YAML inventory and per-column screening
outputs are generated separately under validation/.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parents[1]
ARCHIVE_CANDIDATES = [
    ROOT / "raw" / "ContinuousDistillationData.zip",
    REPO_ROOT / "datasets" / "raw-public-binaries" / "Ancillary-lab-data" /
    "TUM-continuous-distillation-2025" / "ContinuousDistillationData.zip",
]
EXPECTED_MD5 = "9d57e894374486e130ff9885cd741f7e"
VALIDATION = ROOT / "validation"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def read_csv(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def hash_file(path: Path, algorithm: str) -> str:
    digest = hashlib.new(algorithm)
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def locate_archive() -> Path | None:
    return next((p for p in ARCHIVE_CANDIDATES if p.is_file()), None)


def delimiter_for(sample: str) -> str:
    try:
        return csv.Sniffer().sniff(sample, delimiters=",;\t|").delimiter
    except csv.Error:
        return ","


def inspect_csv_member(archive: zipfile.ZipFile, info: zipfile.ZipInfo) -> tuple[dict, list[dict]]:
    raw = archive.read(info.filename)
    text = raw.decode("utf-8-sig", errors="replace")
    delim = delimiter_for(text[:8192])
    reader = csv.DictReader(io.StringIO(text, newline=""), delimiter=delim)
    headers = reader.fieldnames or []
    counts = Counter()
    unique = {h: set() for h in headers}
    numeric = {h: [] for h in headers}
    missing = Counter()
    malformed_rows = 0
    row_count = 0
    duplicate_hashes = set()
    duplicate_rows = 0
    timestamp_candidates = [h for h in headers if re.search(r"time|timestamp|zeit|clock", h, re.I)]
    for row in reader:
        row_count += 1
        if None in row:
            malformed_rows += 1
        values = []
        for h in headers:
            value = (row.get(h) or "").strip()
            counts[h] += 1
            if value == "":
                missing[h] += 1
            else:
                unique[h].add(value)
                try:
                    numeric[h].append(float(value))
                except (ValueError, TypeError):
                    pass
            values.append(value)
        row_digest = hashlib.sha256("\x1f".join(values).encode("utf-8")).digest()
        if row_digest in duplicate_hashes:
            duplicate_rows += 1
        duplicate_hashes.add(row_digest)
    profile = {
        "path": info.filename,
        "compressed_bytes": info.compress_size,
        "uncompressed_bytes": info.file_size,
        "sha256": sha256_bytes(raw),
        "delimiter": delim,
        "row_count": row_count,
        "column_count": len(headers),
        "columns_json": json.dumps(headers, ensure_ascii=False),
        "timestamp_candidate_columns_json": json.dumps(timestamp_candidates, ensure_ascii=False),
        "malformed_rows_extra_columns": malformed_rows,
        "duplicate_row_count_exact": duplicate_rows,
    }
    col_profiles = []
    for h in headers:
        nums = numeric[h]
        col_profiles.append({
            "path": info.filename,
            "column": h,
            "nonempty_count": counts[h] - missing[h],
            "missing_count": missing[h],
            "unique_count": len(unique[h]),
            "numeric_value_count": len(nums),
            "numeric_min": min(nums) if nums else "",
            "numeric_max": max(nums) if nums else "",
        })
    return profile, col_profiles


def validate_metadata() -> dict:
    manifest = json.loads((ROOT / "archive-manifest.json").read_text(encoding="utf-8"))
    require(manifest["dataset_doi"] == "10.5281/zenodo.17628963", "Dataset DOI mismatch")
    require(manifest["paper_doi"] == "10.1038/s41597-026-08308-7", "Paper DOI mismatch")
    require(manifest["source_filename"] == "ContinuousDistillationData.zip", "Source filename mismatch")
    require(manifest["source_md5_expected"] == EXPECTED_MD5, "Expected source MD5 mismatch")
    require(manifest["license"] == "CC BY 4.0", "Dataset licence mismatch")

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
    VALIDATION.mkdir(parents=True, exist_ok=True)
    archive_path = locate_archive()
    if archive_path is None:
        print("BLOCKED: original Zenodo ZIP is not present in either canonical raw path or archived public-binary path.")
        return False

    actual_md5 = hash_file(archive_path, "md5")
    actual_sha256 = hash_file(archive_path, "sha256")
    require(actual_md5 == EXPECTED_MD5, f"Source ZIP MD5 mismatch: {actual_md5}")

    member_inventory = []
    csv_profiles = []
    column_profiles = []
    yaml_inventory = []
    with zipfile.ZipFile(archive_path) as archive:
        bad_member = archive.testzip()
        require(bad_member is None, f"ZIP CRC failure in member: {bad_member}")
        infos = archive.infolist()
        require(infos, "ZIP archive is empty")
        names = [x.filename for x in infos]
        require(len(names) == len(set(names)), "Duplicate ZIP member names")
        for info in infos:
            posix = PurePosixPath(info.filename)
            require(not posix.is_absolute() and ".." not in posix.parts, f"Unsafe ZIP member path: {info.filename}")
            member_inventory.append({
                "path": info.filename,
                "compressed_bytes": info.compress_size,
                "uncompressed_bytes": info.file_size,
                "crc": f"{info.CRC:08x}",
                "is_dir": info.is_dir(),
            })
            if info.is_dir():
                continue
            if info.filename.lower().endswith(".csv"):
                profile, columns = inspect_csv_member(archive, info)
                csv_profiles.append(profile)
                column_profiles.extend(columns)
            elif info.filename.lower().endswith((".yaml", ".yml")):
                raw = archive.read(info.filename)
                yaml_inventory.append({
                    "path": info.filename,
                    "compressed_bytes": info.compress_size,
                    "uncompressed_bytes": info.file_size,
                    "sha256": sha256_bytes(raw),
                    "utf8_decode_ok": _utf8_ok(raw),
                })

    def write_csv_file(name: str, data: list[dict]) -> None:
        if not data:
            data = [{"status": "no files of this type"}]
        with (VALIDATION / name).open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(data[0]))
            writer.writeheader()
            writer.writerows(data)

    write_csv_file("archive-member-inventory.csv", member_inventory)
    write_csv_file("csv-file-profile.csv", csv_profiles)
    write_csv_file("csv-column-profile.csv", column_profiles)
    write_csv_file("yaml-file-inventory.csv", yaml_inventory)

    summary = {
        "archive_path_in_repository": str(archive_path.relative_to(REPO_ROOT)),
        "archive_size_bytes": archive_path.stat().st_size,
        "source_md5_expected": EXPECTED_MD5,
        "source_md5_actual": actual_md5,
        "source_sha256_actual": actual_sha256,
        "md5_verified": True,
        "zip_crc_verified": True,
        "member_count": len(member_inventory),
        "csv_file_count": len(csv_profiles),
        "yaml_file_count": len(yaml_inventory),
        "total_csv_rows": sum(x["row_count"] for x in csv_profiles),
        "total_csv_columns": sum(x["column_count"] for x in csv_profiles),
        "duplicate_rows_screened": sum(x["duplicate_row_count_exact"] for x in csv_profiles),
        "malformed_csv_rows_screened": sum(x["malformed_rows_extra_columns"] for x in csv_profiles),
        "archive_committed_in_repository": True,
        "row_level_scientific_validation_status": "initial structural profile only; time-grid, experiment, anomaly-window and material-balance reconciliation still require a deeper pass",
    }
    (VALIDATION / "archive-validation-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    print(f"PASS: ZIP MD5 verified: {actual_md5}")
    print(f"PASS: ZIP CRC check; {len(member_inventory)} members, {len(csv_profiles)} CSV files, {len(yaml_inventory)} YAML files")
    print(f"PASS: SHA-256: {actual_sha256}")
    print(f"PASS: CSV rows: {summary['total_csv_rows']}; exact duplicate rows: {summary['duplicate_rows_screened']}; malformed rows: {summary['malformed_csv_rows_screened']}")
    for info in member_inventory:
        print(f"ARCHIVE_MEMBER: {info['uncompressed_bytes']}\t{info['path']}")
    return True


def _utf8_ok(raw: bytes) -> bool:
    try:
        raw.decode("utf-8-sig")
        return True
    except UnicodeDecodeError:
        return False


def main() -> int:
    manifest = validate_metadata()
    print("PASS: Zenodo and paper identifiers, rights, scenario metadata and discrepancy register")
    print("PASS: direct-versus-derived signal provenance map")
    print("PASS: common/advanced anomaly label schema and domains")
    print("PASS: source duration and displayed data-volume conflicts retained")
    if validate_archive():
        print("ARCHIVE_STATUS: COMMITTED_AND_MD5_VERIFIED; file-level CSV/YAML profile archived")
    else:
        print("ARCHIVE_STATUS: NOT_ACQUIRED; METADATA_ONLY_QA")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
