#!/usr/bin/env python3
"""Verify EPA ICR public binary archive and Component 3 public transcriptions.

Checks repository integrity and reproducibility only. It does not certify EPA
measurements, establish CBI status beyond the cited public release, or turn
feed-chemistry records into process-stream/HEN data.
"""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
import zipfile
from pathlib import Path, PurePosixPath
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]
DATASET = ROOT / "datasets" / "EPA-2011-Refinery-ICR"
BINARY_ROOT = ROOT / "datasets" / "raw-public-binaries"
MANIFEST = BINARY_ROOT / "ACQUISITION-MANIFEST.csv"
CROSSWALK = DATASET / "EPA-DOCKET-ITEM-CROSSWALK.csv"
EXPECTED_EPA_FILES = 15
EXPECTED_PDF_IDS = {"0074", "0076", "0078", "0079", "0080", "0081", "0082", "0083", "0084", "0085", "0086"}
ACCDB_SIGNATURE = bytes.fromhex("000100005374616E6461726420414345204442")
VALIDATION = DATASET / "validation"
COMPONENT2_ZIPS = {
    "EPA/Component-2/non-cbi-all-pollutants.zip": "all_pollutants_emissions_inventory",
    "EPA/Component-2/hem-input-files.zip": "HEM_risk_model_inputs",
    "EPA/Component-2/refinery-aerial-maps.zip": "refinery_aerial_maps",
}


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


def stream_sha256(archive: zipfile.ZipFile, member: str) -> str:
    digest = hashlib.sha256()
    with archive.open(member, "r") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect_component2_zips() -> tuple[list[dict], list[dict]]:
    member_rows: list[dict] = []
    zip_profiles: list[dict] = []
    for rel, package_class in COMPONENT2_ZIPS.items():
        path = BINARY_ROOT / rel
        if not path.is_file():
            raise AssertionError(f"Component 2 ZIP missing: {rel}")
        with zipfile.ZipFile(path) as archive:
            infos = archive.infolist()
            names = [x.filename for x in infos]
            duplicates = [name for name, count in Counter(names).items() if count > 1]
            if duplicates:
                raise AssertionError(f"Duplicate ZIP member names in {rel}: {duplicates[:10]}")
            bad_paths = []
            extensions = Counter()
            nested_archives = 0
            encrypted_members = 0
            directory_count = 0
            uncompressed_total = 0
            compressed_total = 0
            for info in infos:
                member = PurePosixPath(info.filename)
                safe_path = not member.is_absolute() and ".." not in member.parts
                if not safe_path:
                    bad_paths.append(info.filename)
                if info.is_dir():
                    directory_count += 1
                    continue
                suffix = Path(info.filename).suffix.lower() or "[no extension]"
                extensions[suffix] += 1
                nested_archives += int(suffix in {".zip", ".7z", ".rar", ".gz", ".tar"})
                encrypted_members += int(bool(info.flag_bits & 0x1))
                uncompressed_total += info.file_size
                compressed_total += info.compress_size
                member_rows.append({
                    "package_class": package_class,
                    "archive_path": rel,
                    "member_path": info.filename,
                    "extension": suffix,
                    "compressed_bytes": info.compress_size,
                    "uncompressed_bytes": info.file_size,
                    "crc32": f"{info.CRC:08x}",
                    "encrypted": bool(info.flag_bits & 0x1),
                    "sha256": stream_sha256(archive, info.filename),
                    "safe_member_path": safe_path,
                })
            if bad_paths:
                raise AssertionError(f"Unsafe paths in {rel}: {bad_paths[:10]}")
            if encrypted_members:
                raise AssertionError(f"Encrypted members found in {rel}: {encrypted_members}")
            zip_profiles.append({
                "package_class": package_class,
                "archive_path": rel,
                "archive_bytes": path.stat().st_size,
                "zip_member_count": len(infos),
                "file_member_count": len(infos) - directory_count,
                "directory_member_count": directory_count,
                "uncompressed_file_bytes": uncompressed_total,
                "compressed_member_bytes": compressed_total,
                "extension_counts_json": json.dumps(dict(sorted(extensions.items())), ensure_ascii=False),
                "nested_archive_count": nested_archives,
                "encrypted_member_count": encrypted_members,
                "duplicate_member_name_count": len(duplicates),
                "unsafe_member_path_count": len(bad_paths),
                "zip_crc_status": "PASS",
            })
    return zip_profiles, member_rows


def validate_component1_schema_outputs() -> dict:
    generated = DATASET / "component1-schema" / "generated"
    def count_csv(name: str) -> list[dict]:
        with (generated / name).open("r", encoding="utf-8-sig", newline="") as stream:
            return list(csv.DictReader(stream))
    tables = count_csv("table-inventory.csv")
    fields = count_csv("field-inventory.csv")
    types = count_csv("field-type-summary.csv")
    if len(tables) != 209:
        raise AssertionError(f"Expected 209 Component 1 user tables, found {len(tables)}")
    if len(fields) != 1010:
        raise AssertionError(f"Expected 1,010 Component 1 fields, found {len(fields)}")
    if not types:
        raise AssertionError("Component 1 field-type summary is empty")
    if not (generated / "SCHEMA-SUMMARY.md").is_file():
        raise AssertionError("Component 1 schema summary missing")
    return {
        "component1_tables": len(tables),
        "component1_fields": len(fields),
        "component1_field_type_categories": len(types),
        "component1_row_values_exported": False,
        "component1_schema_output_status": "PASS",
    }


def validate_crosswalk() -> int:
    rows = read_csv(CROSSWALK)
    if len(rows) < 18:
        raise AssertionError(f"Expected at least 18 EPA crosswalk entries, found {len(rows)}")
    required = {"repository_path", "archive_match_status"}
    if not required.issubset(rows[0]):
        raise AssertionError("EPA crosswalk is missing repository_path/archive_match_status fields")
    docket_ids = {r["docket_document_id"] for r in rows if r["docket_document_id"]}
    if not EXPECTED_PDF_IDS.issubset(docket_ids):
        raise AssertionError("Crosswalk is missing one or more mirrored docket memorandum IDs")
    if not any(r["component"] == "3" and r["download_status"] == "not_mirrored_excel" for r in rows):
        raise AssertionError("Crosswalk must explicitly retain the missing Component 3 workbook")
    if not any(r["component"] == "1-4" and r["download_status"] == "not_mirrored" for r in rows):
        raise AssertionError("Crosswalk must explicitly retain access/review boundary for facility submissions")
    manifest_rows = [r for r in read_csv(MANIFEST) if r["path"].startswith("EPA/")]
    manifest_paths = {r["path"] for r in manifest_rows}
    crosswalk_paths = []
    for row in rows:
        rel = row["repository_path"].strip()
        match_status = row["archive_match_status"].strip()
        if match_status == "MIRRORED":
            if not rel.startswith("datasets/raw-public-binaries/"):
                raise AssertionError(f"Mirrored crosswalk row lacks repository path: {row['document_title']}")
            target = ROOT / rel
            if not target.is_file():
                raise AssertionError(f"Crosswalk claims a missing binary is mirrored: {rel}")
            manifest_rel = rel.removeprefix("datasets/raw-public-binaries/")
            if manifest_rel not in manifest_paths:
                raise AssertionError(f"Crosswalk path is absent from acquisition manifest: {rel}")
            crosswalk_paths.append(manifest_rel)
        elif match_status == "NOT_MIRRORED":
            if rel:
                raise AssertionError(f"Non-mirrored crosswalk row has a repository path: {rel}")
        else:
            raise AssertionError(f"Unknown archive match status: {match_status}")
    if len(crosswalk_paths) != len(set(crosswalk_paths)):
        raise AssertionError("The same archived EPA binary is referenced more than once in the docket crosswalk")
    if set(crosswalk_paths) != manifest_paths:
        missing = sorted(manifest_paths - set(crosswalk_paths))
        extra = sorted(set(crosswalk_paths) - manifest_paths)
        raise AssertionError(f"EPA manifest/crosswalk mismatch; missing={missing}, extra={extra}")
    return len(rows)


def validate_component3() -> None:
    script = DATASET / "validate_component3_public_extracts.py"
    subprocess.run([sys.executable, str(script)], check=True, cwd=ROOT)


def write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("status\nno rows\n", encoding="utf-8")
        return
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    VALIDATION.mkdir(parents=True, exist_ok=True)
    binary_count, total_bytes = validate_binaries()
    crosswalk_count = validate_crosswalk()
    validate_component3()
    zip_profiles, zip_members = inspect_component2_zips()
    component1_schema = validate_component1_schema_outputs()
    write_csv(VALIDATION / "component2-zip-profile.csv", zip_profiles)
    write_csv(VALIDATION / "component2-zip-member-inventory.csv", zip_members)
    summary = {
        "epa_binary_count": binary_count,
        "epa_binary_bytes": total_bytes,
        "epa_crosswalk_rows": crosswalk_count,
        "component2_zip_count": len(zip_profiles),
        "component2_zip_member_count": len(zip_members),
        "component2_zip_uncompressed_bytes": sum(x["uncompressed_file_bytes"] for x in zip_profiles),
        "component2_zip_nested_archive_members": sum(x["nested_archive_count"] for x in zip_profiles),
        "component2_zip_crc_all_pass": all(x["zip_crc_status"] == "PASS" for x in zip_profiles),
        "component2_zip_member_sha256_count": sum(1 for x in zip_members if x["sha256"]),
        **component1_schema,
        "component3_selected_facility_rows": 9,
        "component3_aggregate_tables": 3,
        "component3_companion_workbook_archived": False,
        "component4_companion_summary_spreadsheets_archived": 0,
        "facility_submissions_0064_0069_screened": False,
        "non_cbi_boundary_preserved": True,
        "complete_stream_level_hen_data": False,
        "raw_refinery_historian_data": False,
    }
    (VALIDATION / "epa-icr-deep-audit-summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print("EPA ICR archive validation passed.")
    print(f"Verified original EPA binary files: {binary_count}")
    print(f"Verified original EPA binary bytes: {total_bytes}")
    print(f"EPA docket/component crosswalk rows: {crosswalk_count}")
    print(f"Component 2 ZIP packages: {len(zip_profiles)}; member files profiled: {len(zip_members)}")
    print(f"Component 2 uncompressed member bytes: {summary['component2_zip_uncompressed_bytes']}")
    print(f"Component 1 schema: {component1_schema['component1_tables']} tables / {component1_schema['component1_fields']} fields (read-only)")
    print("Verified SHA-256, byte sizes, PDF/ZIP/ACCDB signatures and integrity.")
    print("Component 3 CSV structural/arithmetic checks passed.")
    print("Scope note: no CBI data; no claim of complete stream-level HEN or historian coverage.")


if __name__ == "__main__":
    main()
