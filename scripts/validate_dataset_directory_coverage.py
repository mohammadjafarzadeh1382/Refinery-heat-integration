#!/usr/bin/env python3
"""Check that every first-level datasets/ directory is represented in the coverage CSV."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATASETS = ROOT / "datasets"
COVERAGE = DATASETS / "FIRST-LEVEL-DATASET-DIRECTORY-COVERAGE-2026-12-17.csv"
ALIAS = "EU28-Industrial-Waste-Heat"
CANONICAL = "EU28-industrial-waste-heat-2020"


def main() -> int:
    with COVERAGE.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    actual = sorted(p.name for p in DATASETS.iterdir() if p.is_dir())
    listed = [Path(row["folder"]).name for row in rows]

    if len(listed) != len(set(listed)):
        raise ValueError("Duplicate first-level dataset directory in coverage CSV.")

    missing = sorted(set(actual) - set(listed))
    stale = sorted(set(listed) - set(actual))
    if missing or stale:
        raise ValueError(f"Directory coverage mismatch; missing={missing}; stale={stale}")

    for row in rows:
        folder_name = Path(row["folder"]).name
        folder = DATASETS / folder_name
        expected_readme = (folder / "README.md").is_file()
        recorded_readme = row["readme_present"].strip().lower() == "true"
        if expected_readme != recorded_readme:
            raise ValueError(f"README flag mismatch for {folder_name}")

        review_paths = [p.strip() for p in row["review_or_qa_artifacts"].split(";") if p.strip()]
        review_count = int(row["review_or_qa_artifact_count"])
        if review_count != len(review_paths):
            raise ValueError(f"Review-artifact count mismatch for {folder_name}")
        for relative in review_paths:
            if not (folder / relative).is_file():
                raise ValueError(f"Missing review artifact for {folder_name}: {relative}")

        coverage_class = row["coverage_class"]
        if folder_name == ALIAS:
            if coverage_class != "NAVIGATION_ALIAS":
                raise ValueError(f"{ALIAS} must be classified as NAVIGATION_ALIAS")
            if not (DATASETS / CANONICAL / "README.md").is_file():
                raise ValueError(f"Canonical EU28 folder is missing: {CANONICAL}")
            alias_readme = (folder / "README.md").read_text(encoding="utf-8")
            if f"datasets/{CANONICAL}/" not in alias_readme:
                raise ValueError("EU28 alias README does not point to the canonical folder.")
        elif review_count:
            if coverage_class != "HAS_REVIEW_OR_QA_ARTIFACT":
                raise ValueError(f"Expected review/QA class for {folder_name}")
        elif recorded_readme:
            if coverage_class != "README_ONLY":
                raise ValueError(f"Expected README_ONLY class for {folder_name}")
        elif coverage_class != "NO_REVIEW_ARTIFACT":
            raise ValueError(f"Expected NO_REVIEW_ARTIFACT class for {folder_name}")

        for field in ("tracked_files", "tracked_bytes", "data_file_count"):
            if int(row[field]) < 0:
                raise ValueError(f"Negative {field} for {folder_name}")

    print(
        f"PASS: {len(actual)} first-level dataset directories are represented exactly once; "
        "README, review-artifact and alias classifications are consistent."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
