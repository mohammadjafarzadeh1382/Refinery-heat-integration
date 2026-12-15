#!/usr/bin/env python3
"""Acquire only publicly linked, non-CBI source binaries with clear provenance.

Files over the GitHub single-file 100 MB hard limit are intentionally skipped.
No CBI or facility-origin raw submissions are requested by this script.
"""
from __future__ import annotations

import csv
import hashlib
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "datasets" / "raw-public-binaries"
MANIFEST = OUT / "ACQUISITION-MANIFEST.csv"
MAX_BYTES = 99_000_000

SOURCES = [
    # Official US EPA public non-CBI component binaries.
    ("EPA/Component-1/non-cbi-component1.accdb",
     "https://www.epa.gov/sites/default/files/2016-06/petroleumrefineryicr_component1_non-cbi_master_copy_to_post.accdb",
     "US EPA public non-CBI release; government data; 56.75 MB listed",
     "access"),
    ("EPA/Component-2/non-cbi-all-pollutants.zip",
     "https://www.epa.gov/sites/default/files/2016-07/petrefactualemissionshapcapotherthru20140131.zip",
     "US EPA public non-CBI revised final inventory; 31.88 MB listed",
     "zip"),
    ("EPA/Component-2/hem-input-files.zip",
     "https://www.epa.gov/sites/default/files/2016-06/petref_currentheminputs_actualpcallow_thru20140131.zip",
     "US EPA public risk-model supporting inputs; 21.09 MB listed",
     "zip"),
    ("EPA/Component-2/refinery-aerial-maps.zip",
     "https://www.epa.gov/sites/default/files/2016-06/kmz_files_for_website.zip",
     "US EPA public refinery map package; 4.83 MB listed",
     "zip"),
    ("EPA/Docket/0074-component1-nonconfidential-memorandum.pdf",
     "https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0074/content.pdf",
     "US EPA public docket memorandum; Component 1",
     "pdf"),
    ("EPA/Docket/0076-component2-emissions-data-quality-memorandum.pdf",
     "https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0076/content.pdf",
     "US EPA public docket memorandum; Component 2",
     "pdf"),
    ("EPA/Docket/0078-component3-distillation-feed-analysis-memorandum.pdf",
     "https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-0078/content.pdf",
     "US EPA public docket memorandum; Component 3",
     "pdf"),
    *[
      (f"EPA/Docket/{doc}-component4-{name}.pdf",
       f"https://downloads.regulations.gov/EPA-HQ-OAR-2010-0682-{doc}/content.pdf",
       f"US EPA public docket memorandum; Component 4 {name}",
       "pdf")
      for doc, name in [
        ("0086","FCC"),("0085","delayed-coker"),("0084","catalytic-reformer"),
        ("0079","hydrogen-plant"),("0080","sulfur-recovery"),
        ("0083","cooling-water"),("0081","fuel-gas"),("0082","wastewater")
      ]
    ],
    # Open articles/data. The licence/conditions are recorded per item.
    ("Papers/Preem-LYR-2013/Pinch-analysis-at-Preem-LYR-report.pdf",
     "https://publications.lib.chalmers.se/records/fulltext/193621/193621.pdf",
     "Andersson et al. 2013 Chalmers/CIT report; copyright terms not explicit in source register; preserve unchanged for private research use",
     "pdf"),
    ("Papers/Preem-HCU-2015/Preem-HCU-data-analysis-thesis.pdf",
     "https://upcommons.upc.edu/server/api/core/bitstreams/836b6916-707b-453f-8fed-86b033e67bb4/content",
     "Cristina Murcia Mayo 2015 thesis; copyright retained by author; preserve unchanged for private research use",
     "pdf"),
    ("Papers/Swedish-refinery-2020/516933_Fulltext.pdf",
     "https://research.chalmers.se/publication/516933/file/516933_Fulltext.pdf",
     "Svensson et al. 2020; CC BY 4.0; open-access article",
     "pdf"),
    ("Papers/refinery-fouling-2020/processes-08-01623.pdf",
     "https://www.mdpi.com/2227-9717/8/12/1623/pdf",
     "Refinery fouling 2020 paper; publisher open-access licence to be checked in PDF; source unchanged",
     "pdf"),
    ("Papers/Rijeka-fouling-2025/sensors-25-04936.pdf",
     "https://www.mdpi.com/1424-8220/25/16/4936/pdf",
     "Ujević Andrijić and Rimac 2025; CC BY 4.0; open-access article",
     "pdf"),
    ("Papers/Suez-ADU-2023/1-s2.0-S2666016423001950-main.pdf",
     "https://discovery.ucl.ac.uk/id/eprint/10180304/1/1-s2.0-S2666016423001950-main.pdf",
     "Suez ADU 2023 paper; CC BY-NC-ND 4.0; unmodified non-commercial preservation only",
     "pdf"),
    ("Papers/refinery-dynamic-fouling-2022/lozano-macchietto-2022.pdf",
     "https://www.tandfonline.com/doi/pdf/10.1080/01457632.2021.1963537",
     "Lozano-Santamaria and Macchietto 2022; CC BY-NC-ND 4.0; unmodified non-commercial preservation only",
     "pdf"),
    ("Papers/refinery-dynamic-fouling-2020/Lozano-Santamaria-F-2020-PhD-Thesis.pdf",
     "https://files.core.ac.uk/download/511316852.pdf",
     "Lozano-Santamaria 2020 Imperial College PhD thesis; CC BY-NC-ND 4.0; preserve unchanged for non-commercial use",
     "pdf"),
    ("Ancillary-lab-data/TUM-continuous-distillation-2025/ContinuousDistillationData.zip",
     "https://zenodo.org/records/17628963/files/ContinuousDistillationData.zip?download=1",
     "Zenodo 10.5281/zenodo.17628963; CC BY 4.0; laboratory mini-plant, not refinery data",
     "zip"),
    # Publicly downloadable supplemental industrial process / waste-heat data.
    # Mendeley Data public file endpoint redirects to the immutable file object.
    ("EU28-industrial-waste-heat-2020/Dataset_Industrial_Process_and_Waste_Heat.xlsx",
     "https://api.data.mendeley.com/datasets/gyxjmvzbx8/files/f0125906-8741-472c-87be-d39d749b845c/file_downloaded?version=1",
     "Marina et al. 2020, Mendeley Data DOI 10.17632/gyxjmvzbx8.1; CC BY 4.0; multi-sector process and waste-heat data, refinery subset is distillation reboiler/condenser aggregates",
     "zip"),
]

def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def is_expected(path: Path, kind: str) -> bool:
    with path.open("rb") as f:
        head = f.read(32)
    if kind == "pdf":
        return head.startswith(b"%PDF-")
    if kind == "zip":
        return head.startswith(b"PK\x03\x04") or head.startswith(b"PK\x05\x06")
    if kind == "access":
        # ACCDB/JET headers are binary; explicitly reject HTML/text responses.
        return len(head) >= 16 and not head.lstrip().lower().startswith((b"<html", b"<!doctype", b"{"))
    return False

def download(rel: str, url: str, licence: str, kind: str) -> dict[str, str]:
    dest = OUT / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; RefineryHeatIntegrationResearch/1.0)",
            "Accept": "application/pdf,application/zip,application/octet-stream,*/*",
        },
    )
    tmp = dest.with_suffix(dest.suffix + ".part")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as response:
                length = response.headers.get("Content-Length")
                if length and int(length) > MAX_BYTES:
                    return {"path": rel, "status": "skipped_over_99MB", "source_url": url,
                            "bytes": length, "sha256": "", "licence_or_reuse": licence,
                            "http_status": str(response.status), "notes": "GitHub single-file limit"}
                total = 0
                with tmp.open("wb") as out:
                    while True:
                        block = response.read(1024 * 1024)
                        if not block:
                            break
                        total += len(block)
                        if total > MAX_BYTES:
                            out.close()
                            tmp.unlink(missing_ok=True)
                            return {"path": rel, "status": "skipped_over_99MB", "source_url": url,
                                    "bytes": str(total), "sha256": "", "licence_or_reuse": licence,
                                    "http_status": str(response.status), "notes": "GitHub single-file limit"}
                        out.write(block)
                if total == 0 or not is_expected(tmp, kind):
                    tmp.unlink(missing_ok=True)
                    return {"path": rel, "status": "failed_invalid_or_empty", "source_url": url,
                            "bytes": str(total), "sha256": "", "licence_or_reuse": licence,
                            "http_status": str(response.status), "notes": "Unexpected content/signature"}
                tmp.replace(dest)
                return {"path": rel, "status": "downloaded", "source_url": url,
                        "bytes": str(total), "sha256": digest(dest), "licence_or_reuse": licence,
                        "http_status": str(response.status), "notes": "Original file unchanged"}
        except urllib.error.HTTPError as exc:
            tmp.unlink(missing_ok=True)
            if exc.code in {429, 500, 502, 503, 504} and attempt < 2:
                delay = 5 * (attempt + 1)
                print(f"Transient HTTP {exc.code} for {rel}; retrying in {delay}s")
                time.sleep(delay)
                continue
            return {"path": rel, "status": "failed", "source_url": url, "bytes": "",
                    "sha256": "", "licence_or_reuse": licence, "http_status": str(exc.code),
                    "notes": f"HTTPError: {exc}"}
        except Exception as exc:
            tmp.unlink(missing_ok=True)
            return {"path": rel, "status": "failed", "source_url": url, "bytes": "",
                    "sha256": "", "licence_or_reuse": licence, "http_status": "",
                    "notes": f"{type(exc).__name__}: {exc}"}
    return {"path": rel, "status": "failed", "source_url": url, "bytes": "",
            "sha256": "", "licence_or_reuse": licence, "http_status": "",
            "notes": "Retry limit exhausted"}
def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, item in enumerate(SOURCES, 1):
        row = download(*item)
        rows.append(row)
        print(f"[{i}/{len(SOURCES)}] {row['status']}: {row['path']} ({row['bytes']} bytes)")
    fields = ["path","status","source_url","bytes","sha256","licence_or_reuse","http_status","notes"]
    with MANIFEST.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    downloaded = sum(row["status"] == "downloaded" for row in rows)
    failed = sum(row["status"].startswith("failed") for row in rows)
    print(f"Downloaded {downloaded} / {len(rows)}; failed {failed}; manifest: {MANIFEST}")
    # A partial acquisition is still valuable; the manifest records every failure.
    return 0 if downloaded else 1

if __name__ == "__main__":
    sys.exit(main())
