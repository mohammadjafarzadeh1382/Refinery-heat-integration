#!/usr/bin/env python3
"""Analyze IndustryHeat-EU v1.2.0 without altering any original source files."""
from __future__ import annotations
import csv, json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "datasets" / "IndustryHeat-EU-2026"
EXTRACTED = BASE / "raw/extracted/industry_heat_eu_v1.2.0"
PROCESSED = BASE / "processed"
COUNTRY_CODES = [
    "AT","BE","BG","CY","CZ","DE","DK","EE","EL","ES","EU27","FI","FR","HR",
    "HU","IE","IT","LT","LU","LV","MT","NL","PL","PT","RO","SE","SI","SK",
]
SUBSECTORS = [
    "Primary Steel (TWh)", "Secondary Steel (TWh)", "Chemicals (TWh)",
    "Cement (TWh)", "Pulp and Paper (TWh)", "Food, Beverages and Tobacco (TWh)",
    "Transport Equipment (TWh)", "Machinery and Equipment (TWh)",
    "Textiles and Leather (TWh)", "Wood and Wood Products (TWh)",
    "Non-ferrous Metals (TWh)", "Ceramics and Glass (TWh)",
]
CATEGORIES = [
    "Electricity Other", "Electricity Thermal", "Steam (non-electric boilers)",
    "Non-electric process heat (<100 C)", "Non-electric process heat (100-400 C)",
    "Non-electric process heat (400-1000 C)", "Non-electric process heat (>1000 C)",
]
CATEGORY_KEYS = {
    "Electricity Other": "electricity_other",
    "Electricity Thermal": "electricity_thermal",
    "Steam (non-electric boilers)": "steam",
    "Non-electric process heat (<100 C)": "non_electric_lt100",
    "Non-electric process heat (100-400 C)": "non_electric_100_400",
    "Non-electric process heat (400-1000 C)": "non_electric_400_1000",
    "Non-electric process heat (>1000 C)": "non_electric_gt1000",
}

def read_rows(path):
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def load_table(kind, code):
    path = EXTRACTED / kind / f"{kind}_{code}.csv"
    rows = read_rows(path)
    if len(rows) != 7:
        raise AssertionError(f"{path.name}: expected 7 category rows, found {len(rows)}")
    if list(rows[0].keys()) != ["energy_demand_type"] + SUBSECTORS:
        raise AssertionError(f"{path.name}: unexpected header schema")
    categories = [r["energy_demand_type"] for r in rows]
    if categories != CATEGORIES:
        raise AssertionError(f"{path.name}: unexpected category order or labels: {categories}")
    for row in rows:
        for sector in SUBSECTORS:
            value = float(row[sector])
            if not math.isfinite(value) or value < 0:
                raise AssertionError(f"{path.name}: invalid numeric value in {sector}: {row[sector]}")
    return rows

def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def main():
    PROCESSED.mkdir(parents=True, exist_ok=True)
    final_tables, useful_tables, coverage = {}, {}, []
    for code in COUNTRY_CODES:
        final = load_table("industry_final_energy_consumption", code)
        useful = load_table("industry_useful_energy_demand", code)
        final_tables[code], useful_tables[code] = final, useful
        coverage.append({
            "geo_code": code,
            "is_eu27_aggregate": "yes" if code == "EU27" else "no",
            "final_energy_file": f"industry_final_energy_consumption_{code}.csv",
            "useful_energy_file": f"industry_useful_energy_demand_{code}.csv",
            "final_rows": len(final), "useful_rows": len(useful),
            "columns_per_file": len(final[0]),
        })
    write_csv(PROCESSED / "country-coverage.csv",
        ["geo_code","is_eu27_aggregate","final_energy_file","useful_energy_file","final_rows","useful_rows","columns_per_file"], coverage)

    eu_final, eu_useful = final_tables["EU27"], useful_tables["EU27"]
    sector_rows = []
    for sector in SUBSECTORS:
        row = {"subsector": sector}
        for energy_type, table in [("final", eu_final), ("useful", eu_useful)]:
            total = sum(float(r[sector]) for r in table)
            row[f"{energy_type}_total_TWh"] = f"{total:.9f}"
            for source_row in table:
                key = CATEGORY_KEYS[source_row["energy_demand_type"]]
                row[f"{energy_type}_{key}_TWh"] = f"{float(source_row[sector]):.9f}"
        sector_rows.append(row)
    sector_fields = ["subsector"] + [
        f"{kind}_{key}_TWh" for kind in ("final","useful")
        for key in CATEGORY_KEYS.values()
    ] + ["final_total_TWh","useful_total_TWh"]
    # Preserve the declared order: sector, category breakdowns, then totals.
    write_csv(PROCESSED / "eu27-sector-summary.csv", sector_fields, sector_rows)

    category_rows = []
    for category in CATEGORIES:
        frow = next(r for r in eu_final if r["energy_demand_type"] == category)
        urow = next(r for r in eu_useful if r["energy_demand_type"] == category)
        item = {
            "energy_demand_category": category,
            "final_total_all_subsectors_TWh": f"{sum(float(frow[s]) for s in SUBSECTORS):.9f}",
            "useful_total_all_subsectors_TWh": f"{sum(float(urow[s]) for s in SUBSECTORS):.9f}",
            "final_chemicals_TWh": f"{float(frow['Chemicals (TWh)']):.9f}",
            "useful_chemicals_TWh": f"{float(urow['Chemicals (TWh)']):.9f}",
            "final_pulp_paper_TWh": f"{float(frow['Pulp and Paper (TWh)']):.9f}",
            "useful_pulp_paper_TWh": f"{float(urow['Pulp and Paper (TWh)']):.9f}",
        }
        category_rows.append(item)
    write_csv(PROCESSED / "eu27-category-summary.csv", list(category_rows[0].keys()), category_rows)

    final_total = sum(float(r[s]) for r in eu_final for s in SUBSECTORS)
    useful_total = sum(float(r[s]) for r in eu_useful for s in SUBSECTORS)
    chemicals_useful = sum(float(r["Chemicals (TWh)"]) for r in eu_useful)
    chemicals_final = sum(float(r["Chemicals (TWh)"]) for r in eu_final)
    mapping = read_rows(EXTRACTED / "mapping/process_category_mapping.csv")
    if len(mapping) != 313:
        raise AssertionError(f"Expected 313 process-category mappings, found {len(mapping)}")
    mapped_categories = sorted({r["category"] for r in mapping})
    if "Feedstock" not in mapped_categories or not set(CATEGORIES).issubset(mapped_categories):
        raise AssertionError(f"Unexpected mapping categories: {mapped_categories}")

    manifest = json.loads((PROCESSED / "acquisition-manifest.json").read_text(encoding="utf-8"))
    embedded = json.loads((EXTRACTED / "metadata/dataset_description.json").read_text(encoding="utf-8"))
    embedded_doi = embedded.get("methodology", {}).get("citation", "")
    citation_doi = ""
    if "doi.org/" in embedded_doi:
        citation_doi = embedded_doi.split("doi.org/", 1)[1].split()[0].rstrip(" .")
    citation_reconciliation = {
        "api_version_doi": manifest["version_doi"],
        "api_concept_doi": manifest["concept_doi"],
        "embedded_json_citation_doi": citation_doi,
        "embedded_bibtex_doi": "",
        "note": "The original embedded citation fields are preserved unchanged. Use the version DOI from the Zenodo API for v1.2.0; the embedded citation string appears to retain the v1.0.0 version DOI.",
    }
    bib = (EXTRACTED / "metadata/citation.bib").read_text(encoding="utf-8")
    for line in bib.splitlines():
        if line.strip().startswith("doi"):
            citation_reconciliation["embedded_bibtex_doi"] = line.split("=", 1)[1].strip().strip(",{} ")
            break
    (PROCESSED / "citation-reconciliation.json").write_text(json.dumps(citation_reconciliation, indent=2, ensure_ascii=False) + chr(10), encoding="utf-8")
    corrected_bib = """@dataset{gjorgievski_industryheat_eu_2026_v1_2_0,
  author    = {Gjorgievski, Vladimir Z. and Cundeva, Snezana and Markovska, Natasa and Duić, Neven},
  title     = {IndustryHeat-EU: Harmonized Dataset of Industrial Final and Useful Energy Demand by Temperature Level for EU27 and Member States},
  year      = {2026},
  publisher = {Zenodo},
  version   = {1.2.0},
  doi       = {10.5281/zenodo.22728673},
  url       = {https://doi.org/10.5281/zenodo.22728673},
  license   = {CC BY 4.0}
}
"""
    (PROCESSED / "citation-v1.2.0.bib").write_text(corrected_bib, encoding="utf-8")
    citation_note = [
        "# IndustryHeat-EU citation reconciliation", "",
        f"- Zenodo v1.2.0 version DOI (use this for the archived release): {manifest['version_doi']}",
        f"- Zenodo concept DOI: {manifest['concept_doi']}",
        f"- DOI embedded in original dataset_description.json: {citation_doi}",
        f"- DOI embedded in original citation.bib: {citation_reconciliation['embedded_bibtex_doi']}",
        "",
        "The original embedded citation fields point to 10.5281/zenodo.17414346, which is the v1.0.0 record, rather than the v1.2.0 record. The current record API identifies 10.5281/zenodo.22728673 as the version DOI and 10.5281/zenodo.17414345 as the concept DOI.",
        "",
        "The original JSON and BibTeX files are preserved byte-for-byte in the extracted source tree. Use processed/citation-v1.2.0.bib for citations to v1.2.0.",
        "",
    ]
    (PROCESSED / "CITATION-RECONCILIATION.md").write_text(chr(10).join(citation_note), encoding="utf-8")

    quality = {
        "status": "PASS",
        "record_id": manifest["record_id"],
        "version": manifest["version"],
        "archive_bytes": manifest["archive_size_bytes"],
        "archive_md5": manifest["verified_md5"],
        "archive_sha256": manifest["verified_sha256"],
        "zip_members": manifest["archive_member_count"],
        "data_csv_files": 56,
        "geo_files_per_energy_type": len(COUNTRY_CODES),
        "data_rows_per_csv": 7,
        "columns_per_data_csv": 13,
        "category_rows_per_csv": 7,
        "subsectors": len(SUBSECTORS),
        "mapping_rows": len(mapping),
        "mapping_categories": mapped_categories,
        "eu27_final_energy_total_TWh": round(final_total, 9),
        "eu27_useful_energy_total_TWh": round(useful_total, 9),
        "eu27_chemicals_final_energy_TWh": round(chemicals_final, 9),
        "eu27_chemicals_useful_energy_TWh": round(chemicals_useful, 9),
        "citation_reconciliation": citation_reconciliation,
        "scientific_boundary": "EU27 sector-level energy-system context only; no refinery-specific stream, exchanger or historian records.",
    }
    (PROCESSED / "quality-summary.json").write_text(json.dumps(quality, indent=2, ensure_ascii=False) + chr(10), encoding="utf-8")
    report = [
        "# IndustryHeat-EU v1.2.0 — EU27 aggregate analysis", "",
        f"- EU27 final energy consumption across 12 subsectors: {final_total:.3f} TWh.",
        f"- EU27 useful energy demand across 12 subsectors: {useful_total:.3f} TWh.",
        f"- Chemicals final energy consumption: {chemicals_final:.3f} TWh.",
        f"- Chemicals useful energy demand: {chemicals_useful:.3f} TWh.",
        f"- 56 country/aggregate CSV tables; 7 categories × 12 subsectors per table.",
        f"- Process-category mapping: {len(mapping)} rows; Feedstock is excluded from output demand categories.",
        "",
        "## Interpretation boundary",
        "",
        "This is EU27/member-state sectoral final and useful energy demand, not refinery process-stream data. The 12 subsectors do not include a separate petroleum-refining subsector. The Chemicals subsector is not interchangeable with refinery operations. The 100–400°C category cannot be split at 200°C from this dataset; do not infer a 15–200°C subtotal. Final energy consumption and useful energy demand are independent JRC-IDEES outputs, not an efficiency conversion calculated in this repository.",
        "",
        "The archive includes process-category mapping and rebuild code, but the underlying JRC-IDEES-2023 workbooks are not bundled in this Zenodo ZIP. Rebuilding the source CSVs from scratch requires the matching JRC-IDEES-2023 source workbooks.",
        "",
        "## Citation note",
        "",
        f"Use the version DOI {manifest['version_doi']} for v1.2.0 and concept DOI {manifest['concept_doi']}. The original citation.bib and dataset_description.json contain a stale v1.0.0 DOI; the original files are preserved unchanged and a corrected citation is supplied in processed/citation-v1.2.0.bib.",
        "",
    ]
    (PROCESSED / "EU27-AGGREGATE-ANALYSIS.md").write_text(chr(10).join(report), encoding="utf-8")
    print("IndustryHeat-EU analysis PASS")
    print(f"EU27 final energy: {final_total:.6f} TWh")
    print(f"EU27 useful energy: {useful_total:.6f} TWh")
    print(f"Chemicals final/useful: {chemicals_final:.6f}/{chemicals_useful:.6f} TWh")
    print(f"56 CSVs; 392 category rows; 12 subsectors; {len(mapping)} mapping rows")
    print(f"Version DOI: {manifest['version_doi']}; concept DOI: {manifest['concept_doi']}")
    print(f"Embedded citation DOI: {citation_doi}; corrected version DOI recorded.")

if __name__ == "__main__":
    main()
