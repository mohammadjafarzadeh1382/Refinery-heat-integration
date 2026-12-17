#!/usr/bin/env python3
"""Acquire selected open-access thermal/process datasets from Zenodo.

Every downloaded or already-present file is checked against the checksum
published by Zenodo when available, and SHA-256 is recorded for repository
integrity tracking. Files larger than MAX_BYTES are not mirrored.
"""
from __future__ import annotations
import csv, hashlib, json, re, sys
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

ROOT = Path("datasets/open-data-2022-plus")
RAW = ROOT / "raw"
MANIFEST = ROOT / "ACQUISITION-MANIFEST.csv"
MAX_BYTES = 80 * 1024 * 1024
VERSION_LABELS = {"14059681":"v3","18142145":"v11","18142127":"model-code release"}
ZENODO = "https://zenodo.org/api/records/"

SELECTED = {
    "15862451": {
        "CoBra20241125.zip",
        "CoBra20250217.zip",
        "CoBra20250218.zip",
    }
}
RECORDS = [
    ("18755474", "2026", "fouling experimental data; long/short-term pressure-drop and temperature measurements"),
    ("14258572", "2024", "75 variable-capacity heat-pump experiments; temperature, pressure, flow and electric power"),
    ("6405324", "2022", "three brazed-plate CO2 gas-cooler operating modes; pressure, temperature and mass-flow factors"),
    ("14059681", "2024", "2024 v3 of refinery decarbonization dataset; API concept DOI 10.5281/zenodo.11200961; preserve as historical version (landing-page related identifier 10.5281/zenodo.11200978 is distinct)"),
    ("18142145", "2026", "latest v11 refinery plant-level decarbonization data; API concept DOI 10.5281/zenodo.11200961; process-unit emissions, technology costs and uncertainty CSVs; direct refinery context"),
    ("18142127", "2026", "model-code archive supporting the global refinery plant-level decarbonization pathways and mitigation-cost study; API concept DOI 10.5281/zenodo.11200961; landing-page related identifier 10.5281/zenodo.11200978 is distinct"),
    ("15862451", "2025", "DLR CoBra high-temperature heat-pump 1-Hz sensor data; representative tests only, non-refinery validation"),
    ("23158813", "2026", "European plant-level 2023 energy demand, production and CO2 data; industrial context, refinery-sector subset to be checked"),
]

def safe_name(name: str) -> str:
    name = name.replace("/", "_").replace("\\", "_")
    return re.sub(r"[^A-Za-z0-9._() -]+", "_", name).strip(" .")

def digest_file(path: Path, algorithm: str) -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def verify_source_checksum(path: Path, checksum: str) -> tuple[bool, str]:
    if not checksum:
        return False, "no source checksum supplied"
    if ":" not in checksum:
        raise ValueError(f"unrecognized Zenodo checksum format: {checksum}")
    algorithm, expected = checksum.split(":", 1)
    algorithm = algorithm.lower()
    if algorithm not in hashlib.algorithms_available:
        raise ValueError(f"unsupported Zenodo checksum algorithm: {algorithm}")
    actual = digest_file(path, algorithm)
    return actual.lower() == expected.lower(), f"{algorithm}:{actual}"

def download_file(session: requests.Session, url: str, out: Path, expected_size: int) -> None:
    tmp = out.with_suffix(out.suffix + ".part")
    try:
        with session.get(url, stream=True, timeout=(30, 180)) as response:
            response.raise_for_status()
            with tmp.open("wb") as target:
                for chunk in response.iter_content(1024 * 1024):
                    if chunk:
                        target.write(chunk)
        actual_size = tmp.stat().st_size
        if expected_size and actual_size != expected_size:
            raise RuntimeError(f"size mismatch: {actual_size} != {expected_size}")
        tmp.replace(out)
    finally:
        if tmp.exists():
            tmp.unlink()

def main() -> int:
    RAW.mkdir(parents=True, exist_ok=True)
    rows = []
    failures = []
    session = requests.Session()
    retry = Retry(total=5, connect=5, read=5, backoff_factor=3,
                  status_forcelist=[429, 500, 502, 503, 504], allowed_methods=["GET"])
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    session.headers.update({"User-Agent": "Refinery-Heat-Integration-Research/1.1"})

    for record_id, year, use in RECORDS:
        try:
            response = session.get(ZENODO + record_id, timeout=90)
            response.raise_for_status()
            record = response.json()
            metadata = record.get("metadata", {})
            chosen = SELECTED.get(record_id)
            for item in record.get("files", []):
                key = item.get("key") or item.get("filename") or ""
                if chosen is not None and key not in chosen:
                    continue
                size = int(item.get("size") or 0)
                license_obj = metadata.get("license") or {}
                license_id = license_obj.get("id", "") if isinstance(license_obj, dict) else str(license_obj)
                file_url = (item.get("links") or {}).get("self")
                if not file_url:
                    failures.append([record_id, key, "missing file download URL"])
                    continue
                if size > MAX_BYTES:
                    failures.append([record_id, key, f"skipped: {size} bytes exceeds 80 MiB GitHub limit"])
                    continue

                outdir = RAW / record_id
                outdir.mkdir(parents=True, exist_ok=True)
                out = outdir / safe_name(key)
                checksum = item.get("checksum", "")
                valid_existing = out.exists() and (not size or out.stat().st_size == size)
                if valid_existing and checksum:
                    valid_existing, _ = verify_source_checksum(out, checksum)
                if not valid_existing:
                    if out.exists():
                        out.unlink()
                    download_file(session, file_url, out, size)

                source_ok, source_check = verify_source_checksum(out, checksum)
                if checksum and not source_ok:
                    out.unlink(missing_ok=True)
                    raise RuntimeError(f"Zenodo source checksum mismatch for {key}: expected {checksum}, actual {source_check}")
                sha256 = digest_file(out, "sha256")
                status = "downloaded_source_checksum_and_sha256_verified" if checksum else "sha256_computed_no_source_checksum"
                rows.append({
                    "record_id": record_id,
                    "doi": metadata.get("doi", ""),
                    "version_doi": record.get("doi", ""),
                    "concept_doi": record.get("conceptdoi", ""),
                    "version": metadata.get("version") or VERSION_LABELS.get(record_id, ""),
                    "publication_date": metadata.get("publication_date", ""),
                    "publication_year": year,
                    "title": metadata.get("title", ""),
                    "creators": "; ".join(c.get("name", "") for c in metadata.get("creators", [])),
                    "filename": key,
                    "local_path": out.as_posix(),
                    "bytes": out.stat().st_size,
                    "zenodo_checksum": checksum,
                    "sha256": sha256,
                    "license": license_id,
                    "source_url": f"https://zenodo.org/records/{record_id}",
                    "research_use": use,
                    "status": status,
                })
                print(f"OK {record_id} {key} {out.stat().st_size} bytes; {status}")
        except Exception as exc:
            failures.append([record_id, "", f"{type(exc).__name__}: {exc}"])
            print(f"ERROR {record_id}: {exc}", file=sys.stderr)

    fields = ["record_id","doi","version_doi","concept_doi","version","publication_date","publication_year","title","creators","filename","local_path",
              "bytes","zenodo_checksum","sha256","license","source_url","research_use","status"]
    with MANIFEST.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    with (ROOT / "ACQUISITION-ISSUES.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.writer(handle)
        writer.writerow(["record_id","filename","issue"])
        writer.writerows(failures)
    print(f"Verified {len(rows)} files; {len(failures)} acquisition issues.")
    return 0 if rows and not failures else 1

if __name__ == "__main__":
    raise SystemExit(main())
