#!/usr/bin/env python3
"""Acquire and inventory the exact public IndustryHeat-EU Zenodo v1.2.0 archive."""
from __future__ import annotations
import csv, hashlib, json, mimetypes, zipfile
from pathlib import Path, PurePosixPath
from urllib.parse import quote
import requests

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "datasets" / "IndustryHeat-EU-2026"
RAW = BASE / "raw"
EXTRACTED = RAW / "extracted"
PROCESSED = BASE / "processed"
RECORD_ID = "22728673"
EXPECTED_FILENAME = "industry_heat_eu_v1.2.0.zip"
EXPECTED_MD5 = "cfbd67e25fb59fd0923f93e5f76b6c13"
API_URL = f"https://zenodo.org/api/records/{RECORD_ID}"
HEADERS = {"User-Agent": "Refinery-heat-integration-research/1.0"}

def digest(path, algorithm):
    h = hashlib.new(algorithm)
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def request_bytes(url):
    response = requests.get(url, headers=HEADERS, timeout=(30, 180))
    response.raise_for_status()
    return response.content

def safe_extract(archive):
    EXTRACTED.mkdir(parents=True, exist_ok=True)
    written = []
    root = EXTRACTED.resolve()
    for info in archive.infolist():
        if info.is_dir():
            continue
        rel = PurePosixPath(info.filename)
        if rel.is_absolute() or any(part in ("", ".", "..") for part in rel.parts):
            raise ValueError(f"Unsafe ZIP member path: {info.filename}")
        dest = EXTRACTED.joinpath(*rel.parts)
        resolved = dest.resolve()
        if root not in resolved.parents and resolved != root:
            raise ValueError(f"ZIP member escapes extraction root: {info.filename}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(archive.read(info))
        written.append(dest)
    return written

def inspect_csv(path):
    for encoding in ("utf-8-sig", "utf-8", "cp1252"):
        try:
            with path.open("r", encoding=encoding, newline="") as stream:
                reader = csv.reader(stream)
                header = next(reader, [])
                rows = sum(1 for _ in reader)
            return encoding, header, rows
        except UnicodeDecodeError:
            continue
    return "unreadable-text-encoding", [], None

def main():
    RAW.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    (PROCESSED / "ACQUISITION-ERROR.log").unlink(missing_ok=True)
    metadata_bytes = request_bytes(API_URL)
    record = json.loads(metadata_bytes.decode("utf-8"))
    if str(record.get("id")) != RECORD_ID:
        raise AssertionError(f"Unexpected Zenodo record id: {record.get('id')}")
    files = record.get("files", [])
    matches = [f for f in files if f.get("key") == EXPECTED_FILENAME]
    if len(matches) != 1:
        raise AssertionError(f"Expected one {EXPECTED_FILENAME}; found {len(matches)}")
    item = matches[0]
    expected_checksum = str(item.get("checksum", "")).lower()
    if expected_checksum and expected_checksum != f"md5:{EXPECTED_MD5}":
        raise AssertionError(f"Zenodo MD5 metadata differs from landing-page checksum: {expected_checksum}")
    if not item.get("size"):
        raise AssertionError("Zenodo file metadata has no exact size")
    links = item.get("links", {})
    download_url = links.get("download") or f"https://zenodo.org/records/{RECORD_ID}/files/{quote(EXPECTED_FILENAME)}?download=1"
    archive_bytes = request_bytes(download_url)
    archive_path = RAW / EXPECTED_FILENAME
    archive_path.write_bytes(archive_bytes)
    actual_md5 = digest(archive_path, "md5")
    actual_sha256 = digest(archive_path, "sha256")
    if len(archive_bytes) != int(item["size"]):
        raise AssertionError(f"Downloaded size {len(archive_bytes)} != Zenodo size {item['size']}")
    if actual_md5 != EXPECTED_MD5:
        raise AssertionError(f"Downloaded MD5 {actual_md5} != publisher MD5 {EXPECTED_MD5}")
    if expected_checksum and actual_md5 != expected_checksum.split(":", 1)[1]:
        raise AssertionError("Downloaded MD5 does not match record file checksum")

    with zipfile.ZipFile(archive_path) as archive:
        corrupt = archive.testzip()
        if corrupt is not None:
            raise AssertionError(f"Corrupt ZIP member: {corrupt}")
        members = archive.infolist()
        extracted = safe_extract(archive)

    metadata_path = RAW / "zenodo-record-metadata.json"
    metadata_path.write_bytes(metadata_bytes)
    inventory = []
    for info in members:
        if info.is_dir():
            continue
        path = EXTRACTED.joinpath(*PurePosixPath(info.filename).parts)
        row = {
            "archive_member": info.filename,
            "uncompressed_bytes": info.file_size,
            "compressed_bytes": info.compress_size,
            "crc32": f"{info.CRC:08x}",
            "sha256": digest(path, "sha256"),
            "extension": path.suffix.lower(),
            "mime_guess": mimetypes.guess_type(path.name)[0] or "",
            "csv_encoding": "",
            "csv_data_rows": "",
            "csv_columns": "",
            "csv_header": "",
        }
        if path.suffix.lower() == ".csv":
            encoding, header, rows = inspect_csv(path)
            row.update({
                "csv_encoding": encoding,
                "csv_data_rows": rows if rows is not None else "",
                "csv_columns": len(header),
                "csv_header": json.dumps(header, ensure_ascii=False),
            })
        inventory.append(row)

    meta = record.get("metadata", {})
    file_manifest = {
        "record_id": RECORD_ID,
        "record_url": f"https://zenodo.org/records/{RECORD_ID}",
        "version": meta.get("version", ""),
        "version_doi": meta.get("doi", ""),
        "concept_doi": record.get("conceptdoi", ""),
        "title": meta.get("title", ""),
        "publication_date": meta.get("publication_date", ""),
        "license": (meta.get("license") or {}).get("id", ""),
        "archive_filename": EXPECTED_FILENAME,
        "archive_size_bytes": len(archive_bytes),
        "publisher_checksum": expected_checksum,
        "verified_md5": actual_md5,
        "verified_sha256": actual_sha256,
        "extracted_file_count": len(extracted),
        "archive_member_count": len(inventory),
    }
    (PROCESSED / "acquisition-manifest.json").write_text(json.dumps(file_manifest, indent=2, ensure_ascii=False) + chr(10), encoding="utf-8")
    fields = list(inventory[0].keys()) if inventory else ["archive_member"]
    with (PROCESSED / "ARCHIVE-INVENTORY.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(inventory)

    lines = [
        "# IndustryHeat-EU v1.2.0 archive inventory", "",
        f"- Record: https://zenodo.org/records/{RECORD_ID}",
        f"- Version DOI: {file_manifest['version_doi']}",
        f"- Concept DOI: {file_manifest['concept_doi']}",
        f"- License: {file_manifest['license']}",
        f"- Archive: {EXPECTED_FILENAME}",
        f"- Exact bytes: {len(archive_bytes)}",
        f"- MD5: {actual_md5}",
        f"- SHA-256: {actual_sha256}",
        f"- ZIP members: {len(inventory)}", "",
        "## Extracted file inventory", "",
    ]
    for row in inventory:
        lines.append(f"- {row['archive_member']} — {row['uncompressed_bytes']} bytes; {row['extension'] or 'no extension'}; CSV rows={row['csv_data_rows'] or 'n/a'}; columns={row['csv_columns'] or 'n/a'}")
        if row["csv_header"]:
            lines.append(f"  - Header: {row['csv_header']}")
    lines.extend(["", "Original ZIP is retained unchanged. Extracted members are byte-for-byte copies of ZIP contents. No values are normalized or imputed in this acquisition stage.", ""])
    (PROCESSED / "ARCHIVE-INVENTORY.md").write_text(chr(10).join(lines), encoding="utf-8")
    print(f"Zenodo record {RECORD_ID}; version {file_manifest['version']}; DOI {file_manifest['version_doi']}")
    print(f"Archive verified: {len(archive_bytes)} bytes; MD5 {actual_md5}; SHA-256 {actual_sha256}")
    print(f"ZIP integrity PASS; extracted {len(extracted)} files; inventory rows {len(inventory)}")
    for row in inventory:
        print(f"- {row['archive_member']}: {row['uncompressed_bytes']} bytes, {row['csv_data_rows'] or 'n/a'} CSV rows")
    print("Original ZIP, raw Zenodo metadata, extracted files and archive inventory written.")

if __name__ == "__main__":
    main()
