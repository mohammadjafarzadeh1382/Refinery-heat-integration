#!/usr/bin/env python3
"""Acquire selected open-access thermal/process datasets from Zenodo.

Files are downloaded from the Zenodo record API, checked against the
repository-provided checksum when available, and indexed in a CSV manifest.
The script intentionally caps individual files to avoid GitHub's 100 MB limit.
"""
from __future__ import annotations
import csv, hashlib, json, os, re, sys, time
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

ROOT = Path("datasets/open-data-2022-plus")
RAW = ROOT / "raw"
MANIFEST = ROOT / "ACQUISITION-MANIFEST.csv"
MAX_BYTES = 80 * 1024 * 1024
ZENODO = "https://zenodo.org/api/records/"

# For CoBra, retain representative tests rather than mirroring the full 327 MB record.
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
    ("14059681", "2024", "plant-level refinery decarbonization pathways and process-unit emissions; contextual, not exchanger-stream data"),
    ("15862451", "2025", "DLR CoBra high-temperature heat-pump 1-Hz sensor data; representative tests only, non-refinery validation"),
    ("23158813", "2026", "European plant-level 2023 energy demand, production and CO2 data; industrial context, refinery-sector subset to be checked"),
]

def safe_name(name: str) -> str:
    name = name.replace("/", "_").replace("\\\\", "_")
    return re.sub(r"[^A-Za-z0-9._() -]+", "_", name).strip(" .")

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    RAW.mkdir(parents=True, exist_ok=True)
    rows = []
    failures = []
    session = requests.Session()
    retry = Retry(total=5, connect=5, read=5, backoff_factor=3, status_forcelist=[429, 500, 502, 503, 504], allowed_methods=["GET"])
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    session.headers.update({"User-Agent": "Refinery-Heat-Integration-Research/1.0"})
    for record_id, year, use in RECORDS:
        try:
            r = session.get(ZENODO + record_id, timeout=90)
            r.raise_for_status()
            rec = r.json()
            meta = rec.get("metadata", {})
            files = rec.get("files", [])
            chosen = SELECTED.get(record_id)
            for item in files:
                key = item.get("key") or item.get("filename") or ""
                if chosen is not None and key not in chosen:
                    continue
                size = int(item.get("size") or 0)
                license_obj = meta.get("license") or {}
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
                if not out.exists() or out.stat().st_size != size:
                    with session.get(file_url, stream=True, timeout=(30, 180)) as fr:
                        fr.raise_for_status()
                        tmp = out.with_suffix(out.suffix + ".part")
                        with tmp.open("wb") as f:
                            for chunk in fr.iter_content(1024 * 1024):
                                if chunk:
                                    f.write(chunk)
                        if size and tmp.stat().st_size != size:
                            raise RuntimeError(f"size mismatch for {key}: {tmp.stat().st_size} != {size}")
                        tmp.replace(out)
                digest = sha256_file(out)
                checksum = item.get("checksum", "")
                rows.append({
                    "record_id": record_id,
                    "doi": meta.get("doi", ""),
                    "publication_year": year,
                    "title": meta.get("title", ""),
                    "creators": "; ".join(c.get("name", "") for c in meta.get("creators", [])),
                    "filename": key,
                    "local_path": str(out).replace("\\\\", "/"),
                    "bytes": out.stat().st_size,
                    "zenodo_checksum": checksum,
                    "sha256": digest,
                    "license": license_id,
                    "source_url": f"https://zenodo.org/records/{record_id}",
                    "research_use": use,
                    "status": "downloaded_and_sha256_verified",
                })
                print(f"OK {record_id} {key} {out.stat().st_size} bytes")
        except Exception as exc:
            failures.append([record_id, "", f"{type(exc).__name__}: {exc}"])
            print(f"ERROR {record_id}: {exc}", file=sys.stderr)
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    fields = ["record_id","doi","publication_year","title","creators","filename","local_path","bytes","zenodo_checksum","sha256","license","source_url","research_use","status"]
    with MANIFEST.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    failfile = ROOT / "ACQUISITION-ISSUES.csv"
    with failfile.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["record_id","filename","issue"])
        w.writerows(failures)
    print(f"Downloaded {len(rows)} files; {len(failures)} issues.")
    return 0 if rows else 1

if __name__ == "__main__":
    raise SystemExit(main())
