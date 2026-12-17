#!/usr/bin/env python3
"""Independent integrity and structural validation for IndustryHeat-EU v1.2.0."""
from __future__ import annotations
import csv, hashlib, json, math, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "datasets/IndustryHeat-EU-2026"
RAW = BASE / "raw"
EXTRACTED = RAW / "extracted/industry_heat_eu_v1.2.0"
PROCESSED = BASE / "processed"
CODES = ["AT","BE","BG","CY","CZ","DE","DK","EE","EL","ES","EU27","FI","FR","HR","HU","IE","IT","LT","LU","LV","MT","NL","PL","PT","RO","SE","SI","SK"]
SUBSECTORS = ["Primary Steel (TWh)","Secondary Steel (TWh)","Chemicals (TWh)","Cement (TWh)","Pulp and Paper (TWh)","Food, Beverages and Tobacco (TWh)","Transport Equipment (TWh)","Machinery and Equipment (TWh)","Textiles and Leather (TWh)","Wood and Wood Products (TWh)","Non-ferrous Metals (TWh)","Ceramics and Glass (TWh)"]
CATEGORIES = ["Electricity Other","Electricity Thermal","Steam (non-electric boilers)","Non-electric process heat (<100 C)","Non-electric process heat (100-400 C)","Non-electric process heat (400-1000 C)","Non-electric process heat (>1000 C)"]

def read_rows(path):
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def md5(path):
    h = hashlib.md5()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    manifest = json.loads((PROCESSED / "acquisition-manifest.json").read_text(encoding="utf-8"))
    archive = RAW / manifest["archive_filename"]
    if archive.stat().st_size != manifest["archive_size_bytes"]:
        raise AssertionError("Original ZIP size mismatch")
    if md5(archive) != manifest["verified_md5"]:
        raise AssertionError("Original ZIP MD5 mismatch")
    if hashlib.sha256(archive.read_bytes()).hexdigest() != manifest["verified_sha256"]:
        raise AssertionError("Original ZIP SHA-256 mismatch")
    with zipfile.ZipFile(archive) as z:
        if len([i for i in z.infolist() if not i.is_dir()]) != 62:
            raise AssertionError("Expected 62 archive members")
        if z.testzip() is not None:
            raise AssertionError("ZIP CRC integrity failure")

    data_files = []
    for kind in ("industry_final_energy_consumption", "industry_useful_energy_demand"):
        for code in CODES:
            path = EXTRACTED / kind / f"{kind}_{code}.csv"
            if not path.is_file():
                raise AssertionError(f"Missing data table: {path}")
            rows = read_rows(path)
            if len(rows) != 7:
                raise AssertionError(f"{path.name}: expected seven data rows")
            if list(rows[0].keys()) != ["energy_demand_type"] + SUBSECTORS:
                raise AssertionError(f"{path.name}: unexpected 13-column schema")
            if [r["energy_demand_type"] for r in rows] != CATEGORIES:
                raise AssertionError(f"{path.name}: category order mismatch")
            for row in rows:
                for col in SUBSECTORS:
                    value = float(row[col])
                    if not math.isfinite(value) or value < 0:
                        raise AssertionError(f"{path.name}: invalid {col} value")
            data_files.append(path)
    if len(data_files) != 56:
        raise AssertionError(f"Expected 56 sector/geo CSVs, found {len(data_files)}")

    mapping = read_rows(EXTRACTED / "mapping/process_category_mapping.csv")
    if len(mapping) != 313:
        raise AssertionError(f"Expected 313 process mapping rows, found {len(mapping)}")
    keys = [(r["sheet_stem"], r["block"], r["row_in_block"]) for r in mapping]
    if len(keys) != len(set(keys)):
        raise AssertionError("Duplicate process mapping key")
    categories = {r["category"] for r in mapping}
    if "Feedstock" not in categories or not set(CATEGORIES).issubset(categories):
        raise AssertionError("Process mapping categories incomplete")

    summary = json.loads((PROCESSED / "quality-summary.json").read_text(encoding="utf-8"))
    if summary["data_csv_files"] != 56 or summary["mapping_rows"] != 313:
        raise AssertionError("Analysis summary does not match archive schema")
    if abs(float(summary["eu27_useful_energy_total_TWh"]) - 1266.0) > 0.2:
        raise AssertionError("EU27 useful-energy headline does not match v1.2.0 metadata (1266.0 TWh)")
    if abs(float(summary["eu27_chemicals_useful_energy_TWh"]) - 299.7) > 0.2:
        raise AssertionError("EU27 Chemicals useful-energy headline does not match v1.2.0 metadata (299.7 TWh)")
    if summary["citation_reconciliation"]["api_version_doi"] != "10.5281/zenodo.22728673":
        raise AssertionError("Version DOI reconciliation missing")
    if summary["citation_reconciliation"]["api_concept_doi"] != "10.5281/zenodo.17414345":
        raise AssertionError("Concept DOI reconciliation missing")
    if summary["citation_reconciliation"]["embedded_json_citation_doi"] != "10.5281/zenodo.17414346":
        raise AssertionError("Expected stale embedded v1.0.0 DOI was not detected")
    if summary["citation_reconciliation"]["embedded_bibtex_doi"] != "10.5281/zenodo.17414346":
        raise AssertionError("Expected stale embedded BibTeX v1.0.0 DOI was not detected")
    if not (PROCESSED / "citation-v1.2.0.bib").is_file() or not (PROCESSED / "CITATION-RECONCILIATION.md").is_file():
        raise AssertionError("Corrected v1.2.0 citation or reconciliation note missing")

    print("IndustryHeat-EU validation PASS")
    print("Original ZIP: MD5/SHA-256 and CRC PASS")
    print("56 CSV tables: 7 rows x 13 columns; 28 geographies per energy type")
    print("All 12-subsector numeric cells finite and non-negative")
    print("Mapping: 313 unique keys; category coverage PASS")
    print(f"EU27 useful energy {summary['eu27_useful_energy_total_TWh']} TWh; Chemicals {summary['eu27_chemicals_useful_energy_TWh']} TWh")
    print("Version/concept DOI and stale embedded citation reconciliation PASS")

if __name__ == "__main__":
    main()
