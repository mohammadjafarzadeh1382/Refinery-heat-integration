#!/usr/bin/env python3
"""Re-run prequalified published refinery stream-table PTA cases.

Only source stream tables already archived in this repository are used.
No Q-to-CP inference, missing-value imputation or synthetic refinery records.
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pta import __version__, analyze_streams, load_streams_csv  # noqa: E402

RUNS = [
    {
        "case_id": "SHIRAZ_DISTILLATION_2016",
        "relative_input": "datasets/Shiraz-refinery-distillation-2016/processed/published-stream-table.csv",
        "delta_T_min_C": 22.3,
        "source_reference": "Khorshidi, Zare & Khademi (2016), Table I, printed p.1270; DOI not assigned in repository source record.",
        "source_url": "https://zenodo.org/records/1128147/files/10006068.pdf",
        "source_blob_sha1": "517449f5b97118bf472761694cd8baef8b596498",
        "evidence_class": "published_operating_data_table_transcription; stream duties author-calculated from operating inputs",
        "claim_limit": "Published steady-state case; not raw Historian or independent measured-duty validation. Preserve the exchanger-side segment residuals in the case QA report.",
        "dTmin_basis": "source-reported optimum ΔTmin = 22.3 °C",
    },
    *[
        {
            "case_id": "ZAWIA_REFORMER_2026",
            "relative_input": "datasets/Zawia-refinery-2026/processed/streams.csv",
            "delta_T_min_C": dt,
            "source_reference": "Eltnay et al. (2026), Table 1; DOI 10.26629/jtr.2026.03.",
            "source_url": "https://doi.org/10.26629/jtr.2026.03",
            "source_blob_sha1": "ab75cf4ec235c31723a4887d4d2b08a4b92519b0",
            "evidence_class": "published_table_transcription from operating/PFD inputs; Q arithmetic consistency is not independent sensor validation",
            "claim_limit": "Published steady-state refinery case; no raw timestamped Historian, uncertainty series or fouling history.",
            "dTmin_basis": "declared sensitivity grid value; not asserted as source-reported optimum",
        }
        for dt in (10.0, 15.0, 20.0, 25.0, 30.0)
    ],
    {
        "case_id": "ZAWIYA_CDU_2026",
        "relative_input": "datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv",
        "delta_T_min_C": 20.0,
        "source_reference": "Ali et al. (2026), Table 1, printed pp.157-158; Table 2, printed p.163; DOI as displayed by journal: 10.5281/bjwzfy38.",
        "source_url": "https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/view/181",
        "source_blob_sha1": "43756ac2f8000cfc8e6afa002b7a5a6ef28bee08",
        "evidence_class": "published_table_transcription from refinery CDU process/PFD data; source enthalpy changes preserved separately",
        "claim_limit": "Published steady-state case; not raw Historian or independent sensor validation. Same Zawiya CDU lineage as Rahouma et al. (2022) and Rashed et al. (2024), not an independent refinery replication.",
        "dTmin_basis": "source-reported TAC optimum ΔTmin = 20 °C",
    },
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def git_blob_sha1(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def main() -> int:
    out_dir = ROOT / "results" / "pta"
    out_dir.mkdir(parents=True, exist_ok=True)
    runs: list[dict[str, Any]] = []
    summary_rows: list[dict[str, Any]] = []
    source_manifest: dict[str, Any] = {}

    for spec in RUNS:
        input_path = ROOT / spec["relative_input"]
        if not input_path.is_file():
            raise FileNotFoundError(f"required archived source table not found: {spec['relative_input']}")
        actual_blob = git_blob_sha1(input_path)
        if actual_blob != spec["source_blob_sha1"]:
            raise RuntimeError(
                f"Git blob SHA mismatch for {spec['relative_input']}: "
                f"expected {spec['source_blob_sha1']}, got {actual_blob}"
            )
        streams, input_meta = load_streams_csv(input_path)
        # Store a repository-relative source path so generated JSON is portable across runners.
        input_meta["path"] = spec["relative_input"]
        input_meta.update({
            "source_reference": spec["source_reference"],
            "source_url": spec["source_url"],
            "source_blob_sha1": spec["source_blob_sha1"],
            "evidence_class": spec["evidence_class"],
            "dTmin_basis": spec["dTmin_basis"],
        })
        result = analyze_streams(
            streams,
            spec["delta_T_min_C"],
            case_id=spec["case_id"],
            input_metadata=input_meta,
        )
        result["case_claim_limit"] = spec["claim_limit"]
        runs.append(result)
        t = result["targets"]
        summary_rows.append({
            "case_id": spec["case_id"],
            "delta_T_min_C": spec["delta_T_min_C"],
            "dTmin_basis": spec["dTmin_basis"],
            "stream_count": result["counts"]["stream_count"],
            "total_hot_process_duty_kW": t["total_hot_process_duty_kW"],
            "total_cold_process_duty_kW": t["total_cold_process_duty_kW"],
            "QHmin_kW": t["minimum_hot_utility_QHmin_kW"],
            "QCmin_kW": t["minimum_cold_utility_QCmin_kW"],
            "heat_recovery_kW": t["maximum_process_heat_recovery_kW"],
            "pinch_point_count": len(result["pinch"]["pinch_points"]),
            "pinch_zone_count": len(result["pinch"]["pinch_zones"]),
            "energy_identity_residual_kW": t["energy_identity_residual_kW"],
            "input_sha256": input_meta["sha256"],
            "input_git_blob_sha1": input_meta["source_blob_sha1"],
        })
        source_manifest[spec["relative_input"]] = {
            "source_url": spec["source_url"],
            "source_reference": spec["source_reference"],
            "source_blob_sha1": actual_blob,
            "input_sha256": input_meta["sha256"],
            "evidence_class": spec["evidence_class"],
            "dTmin_values_run": sorted({
                item["delta_T_min_C"] for item in RUNS if item["relative_input"] == spec["relative_input"]
            }),
        }

    batch = {
        "batch_id": "PTA-REFERENCE-CASES-2026-12-18-v0.1.0",
        "engine_version": __version__,
        "method": "constant-CP sensible-heat Problem Table Algorithm",
        "run_count": len(runs),
        "runs": runs,
        "non_claims": [
            "No raw Historian cohort was used.",
            "No result is independent sensor-level energy-balance validation.",
            "No external academic benchmark result is asserted in this batch.",
            "No Q-to-CP inference, imputation or synthetic refinery stream was used.",
        ],
    }
    batch_path = out_dir / "CASE-RUNS-2026-12-18.json"
    batch_path.write_text(json.dumps(batch, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")

    summary_path = out_dir / "CASE-SUMMARY-2026-12-18.csv"
    with summary_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(summary_rows[0]))
        writer.writeheader()
        writer.writerows(summary_rows)

    artifact_paths = [
        ROOT / "pta.py",
        ROOT / "tests" / "test_pta.py",
        ROOT / "scripts" / "run_pta_reference_cases.py",
        ROOT / "schema" / "pta_output_schema.json",
    ]
    manifest = {
        "manifest_id": "PTA-PROVENANCE-2026-12-18-v0.1.0",
        "generated_by": "scripts/run_pta_reference_cases.py",
        "engine_version": __version__,
        "source_files": source_manifest,
        "software_artifacts": {
            str(path.relative_to(ROOT)): {"sha256": sha256(path), "git_blob_sha1": git_blob_sha1(path)}
            for path in artifact_paths
        },
        "result_files": {
            str(path.relative_to(ROOT)): {"sha256": sha256(path), "git_blob_sha1": git_blob_sha1(path)}
            for path in sorted(out_dir.glob("*.json"))
            if path.name != "PROVENANCE-MANIFEST-2026-12-18.json"
        },
        "result_csv_files": {
            str(path.relative_to(ROOT)): {"sha256": sha256(path), "git_blob_sha1": git_blob_sha1(path)}
            for path in sorted(out_dir.glob("*.csv"))
        },
        "reproducible_command": "python scripts/run_pta_reference_cases.py",
        "note": "Hashes identify exact source bytes and generated artifacts; Git blob SHA-1s are integrity identifiers, not cryptographic authenticity proofs.",
    }
    manifest_path = out_dir / "PROVENANCE-MANIFEST-2026-12-18.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": "COMPLETED",
        "run_count": len(runs),
        "summary_path": str(summary_path.relative_to(ROOT)),
        "batch_path": str(batch_path.relative_to(ROOT)),
        "manifest_path": str(manifest_path.relative_to(ROOT)),
        "summary_rows": summary_rows,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
