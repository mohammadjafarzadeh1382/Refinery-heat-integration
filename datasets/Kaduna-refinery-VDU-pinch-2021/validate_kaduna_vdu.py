#!/usr/bin/env python3
"""Independent QA for the published Kaduna VDU stream transcription.

This validator checks transcription structure, temperature shifting,
unit conversions and the source's own CP*DeltaT arithmetic. The source
duties are formula-derived and are NEVER treated as independent measurements.
"""
from __future__ import annotations

import csv
import json
import math
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STREAMS = ROOT / "streams" / "published-stream-table.csv"
RECON = ROOT / "validation" / "stream-duty-reconciliation.csv"
OUT = ROOT / "validation"
FACTOR = 1_000_000.0 / 3_600.0
EXPECTED_IDS = [
    "Cold 1", "Cold 2", "Cold 3", "Cold 4",
    "Hot 1", "Hot 2", "Hot 3", "Hot 4",
]
TOL = 1e-6


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def number(row: dict[str, str], field: str) -> float:
    value = float(row[field])
    if not math.isfinite(value):
        raise AssertionError(f"Non-finite {field} in {row.get('stream_id')}")
    return value


def close(actual: float, expected: float, *, tolerance: float = TOL, label: str) -> None:
    if not math.isclose(actual, expected, rel_tol=0.0, abs_tol=tolerance):
        raise AssertionError(f"{label}: actual={actual:.12g}, expected={expected:.12g}")


def main() -> None:
    streams = read_csv(STREAMS)
    reconciliation = read_csv(RECON)

    required_stream_fields = {
        "stream_id", "source_role", "supply_temperature_C", "target_temperature_C",
        "shifted_supply_temperature_C_at_DeltaTmin10",
        "shifted_target_temperature_C_at_DeltaTmin10",
        "source_CP_million_kJ_per_h_K", "source_enthalpy_change_million_kJ_per_h",
        "normalized_CP_kW_per_K", "normalized_abs_duty_kW",
        "normalized_signed_duty_kW",
    }
    required_recon_fields = {
        "stream_id", "source_role", "deltaT_K", "source_CP_million_kJ_per_h_K",
        "source_abs_deltaH_million_kJ_per_h", "recalculated_CP_deltaT_million_kJ_per_h",
        "absolute_difference_million_kJ_per_h", "relative_difference_percent",
        "Q_provenance", "validation_status",
    }

    if not streams or not required_stream_fields.issubset(streams[0]):
        raise AssertionError("Published stream CSV has missing required columns")
    if not reconciliation or not required_recon_fields.issubset(reconciliation[0]):
        raise AssertionError("Reconciliation CSV has missing required columns")
    if len(streams) != 8 or len(reconciliation) != 8:
        raise AssertionError("Expected exactly eight stream and eight reconciliation rows")

    ids = [row["stream_id"] for row in streams]
    recon_ids = [row["stream_id"] for row in reconciliation]
    if ids != EXPECTED_IDS or recon_ids != EXPECTED_IDS:
        raise AssertionError(f"Unexpected stream IDs/order: {ids} / {recon_ids}")
    if len(set(ids)) != len(ids):
        raise AssertionError("Duplicate stream IDs")

    roles = {"hot": 0, "cold": 0}
    maximum_relative_difference = 0.0
    cold_source_sum = 0.0
    hot_source_sum = 0.0
    detailed_rows: list[dict[str, object]] = []

    for stream, audit in zip(streams, reconciliation, strict=True):
        stream_id = stream["stream_id"]
        role = stream["source_role"].strip().lower()
        if role not in roles or audit["source_role"].strip().lower() != role:
            raise AssertionError(f"Inconsistent source role: {stream_id}")
        roles[role] += 1

        ts = number(stream, "supply_temperature_C")
        tt = number(stream, "target_temperature_C")
        shifted_ts = number(stream, "shifted_supply_temperature_C_at_DeltaTmin10")
        shifted_tt = number(stream, "shifted_target_temperature_C_at_DeltaTmin10")
        cp = number(stream, "source_CP_million_kJ_per_h_K")
        source_q = number(stream, "source_enthalpy_change_million_kJ_per_h")
        normalized_cp = number(stream, "normalized_CP_kW_per_K")
        normalized_q = number(stream, "normalized_abs_duty_kW")
        signed_q = number(stream, "normalized_signed_duty_kW")

        if cp <= 0 or source_q <= 0:
            raise AssertionError(f"Non-positive source CP or duty in {stream_id}")

        sign = 1.0 if role == "cold" else -1.0
        expected_shift = 5.0 * sign
        close(shifted_ts, ts + expected_shift, label=f"{stream_id} shifted supply")
        close(shifted_tt, tt + expected_shift, label=f"{stream_id} shifted target")
        delta_t = abs(tt - ts)
        if delta_t <= 0:
            raise AssertionError(f"Non-positive temperature interval in {stream_id}")

        cp_delta_t = cp * delta_t
        difference = abs(cp_delta_t - source_q)
        relative_difference = difference / source_q * 100.0
        maximum_relative_difference = max(maximum_relative_difference, relative_difference)

        close(number(audit, "deltaT_K"), delta_t, label=f"{stream_id} deltaT")
        close(number(audit, "source_CP_million_kJ_per_h_K"), cp, label=f"{stream_id} source CP")
        close(number(audit, "source_abs_deltaH_million_kJ_per_h"), source_q, label=f"{stream_id} source Q")
        close(number(audit, "recalculated_CP_deltaT_million_kJ_per_h"), cp_delta_t, label=f"{stream_id} CP*deltaT")
        close(number(audit, "absolute_difference_million_kJ_per_h"), difference, label=f"{stream_id} absolute residual")
        close(number(audit, "relative_difference_percent"), relative_difference, tolerance=1e-5, label=f"{stream_id} relative residual")

        expected_normalized_cp = cp * FACTOR
        expected_normalized_q = source_q * FACTOR
        close(normalized_cp, expected_normalized_cp, tolerance=5e-7, label=f"{stream_id} normalized CP")
        close(normalized_q, expected_normalized_q, tolerance=5e-7, label=f"{stream_id} normalized duty")
        close(signed_q, sign * expected_normalized_q, tolerance=5e-7, label=f"{stream_id} signed duty")

        if audit["Q_provenance"] != "source_CP_and_Q_both_published_but_Q_formula_derived":
            raise AssertionError(f"Incorrect Q provenance label for {stream_id}")
        if audit["validation_status"] != "NOT_INDEPENDENT_DERIVED_Q":
            raise AssertionError(f"Incorrect validation status for {stream_id}")

        if role == "cold":
            cold_source_sum += source_q
        else:
            hot_source_sum += source_q

        detailed_rows.append({
            "stream_id": stream_id,
            "source_role": role,
            "deltaT_K": round(delta_t, 6),
            "source_CP_million_kJ_per_h_K": cp,
            "source_Q_million_kJ_per_h": source_q,
            "recalculated_CP_deltaT_million_kJ_per_h": round(cp_delta_t, 6),
            "absolute_difference_million_kJ_per_h": round(difference, 6),
            "relative_difference_percent": round(relative_difference, 6),
            "normalized_CP_kW_per_K": round(normalized_cp, 6),
            "normalized_abs_duty_kW": round(normalized_q, 6),
            "Q_is_independent_measurement": False,
        })

    if roles != {"hot": 4, "cold": 4}:
        raise AssertionError(f"Expected 4 hot and 4 cold streams, got {roles}")

    # The source's TDE column in Table 3 equals the sum of stream enthalpy
    # changes by side. These are source consistency totals, not PDM utility targets.
    close(cold_source_sum, 100.82, tolerance=1e-9, label="Cold stream sum vs TDE Table 3")
    close(hot_source_sum, 77.62, tolerance=1e-9, label="Hot stream sum vs TDE Table 3")

    if maximum_relative_difference > 0.3342:
        raise AssertionError(
            f"Maximum CP*deltaT residual {maximum_relative_difference:.6f}% exceeds 0.3342%"
        )

    generated_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    summary = {
        "status": "PASS",
        "generated_at_utc": generated_at,
        "source": "Bello and Zangeri (2021), Table 1, IOSR Journal of Engineering 11(8), pp. 20-26",
        "source_pdf": "https://www.iosrjen.org/Papers/vol11_issue8/Series-2/D1108022026.pdf",
        "stream_count": len(streams),
        "hot_stream_count": roles["hot"],
        "cold_stream_count": roles["cold"],
        "initial_deltaTmin_C": 10,
        "temperature_shift_C": {"hot": -5, "cold": 5},
        "source_Q_sum_million_kJ_per_h": {
            "hot": round(hot_source_sum, 6),
            "cold": round(cold_source_sum, 6),
        },
        "source_TDE_Table3_million_kJ_per_h": {"hot": 77.62, "cold": 100.82},
        "maximum_CP_deltaT_relative_difference_percent": round(maximum_relative_difference, 6),
        "all_Q_values_independent_measurements": False,
        "all_rows_classified_as": "NOT_INDEPENDENT_DERIVED_Q",
        "checks": [
            "exact stream count, IDs and roles",
            "source and reconciliation row alignment",
            "10 C initial DeltaTmin shifting (hot -5 C / cold +5 C)",
            "original unshifted temperature intervals",
            "source CP times absolute DeltaT arithmetic",
            "source-Q, absolute and relative residual consistency",
            "million-kJ/h and million-kJ/(h K) to kW and kW/K conversions",
            "signed duty convention (cold positive / hot negative)",
            "hot and cold stream sums against TDE values in source Table 3",
            "explicit non-independent Q provenance labels",
        ],
        "limitations": [
            "The paper states that stream thermodynamic data were extracted from the PFD and estimates duty as CP*(Tt-Ts); the published Q values are formula-dependent, not independent duty measurements.",
            "No raw historian tags, timestamps, uncertainty bounds, compositions, exchanger-level records or fouling/cleaning series are published in this extract.",
            "The source does not identify an explicit open-data licence; redistribution rights require separate review.",
            "Reported PDM utility targets and TAC are literature-reported values, not independently reproduced by this stream-table validator.",
            "The article reports optimum TAC as 1.662e6 USD/y in the trade-off prose but 1.663e6 USD/y in the abstract, evaluation text and Figure 6; preserve the discrepancy.",
            "The article metadata says received 10 August 2021 and accepted 05 August 2021, an internally inconsistent chronology.",
        ],
        "rows": detailed_rows,
    }

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "validation-summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    lines = [
        "# Kaduna VDU stream-table validation",
        "",
        f"- Status: **{summary['status']}**",
        f"- Generated (UTC): {generated_at}",
        "- Source: Bello and Zangeri (2021), Table 1, IOSR Journal of Engineering 11(8), pp. 20–26.",
        "- Scope: arithmetic / transcription / unit-conversion validation only; not independent measurement validation.",
        "",
        "## Stream-level checks",
        "",
        "| Stream | Role | ΔT (K) | CP (million kJ/h/K) | Source ΔH (million kJ/h) | CP×ΔT | Relative residual (%) |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for row in detailed_rows:
        lines.append(
            f"| {row['stream_id']} | {row['source_role']} | {row['deltaT_K']:.3f} | "
            f"{row['source_CP_million_kJ_per_h_K']:.6g} | {row['source_Q_million_kJ_per_h']:.6g} | "
            f"{row['recalculated_CP_deltaT_million_kJ_per_h']:.6f} | {row['relative_difference_percent']:.6f} |"
        )
    lines.extend([
        "",
        "## Aggregate cross-check",
        "",
        "| Side | Sum of source stream ΔH (10⁶ kJ/h) | TDE Table 3 (10⁶ kJ/h) |",
        "|---|---:|---:|",
        f"| Hot | {hot_source_sum:.2f} | 77.62 |",
        f"| Cold | {cold_source_sum:.2f} | 100.82 |",
        "",
        "These totals are source TDE-side stream sums. They are **not** the minimum PDM utility targets. At ΔTmin=25°C, the paper reports PDM hot/cold utility targets of 49.62/26.44 × 10⁶ kJ/h.",
        "",
        "## Source and scientific boundaries",
        "",
        "- The source specifies four hot and four cold streams from the VDU PFD; its equation defines ΔH = CP×(Tt−Ts).",
        "- The maximum row-wise CP×|ΔT| residual is "
        f"**{maximum_relative_difference:.6f}%**. This indicates internal arithmetic consistency only.",
        "- Every duty remains tagged as formula-derived / non-independent. It must not be used as an independently measured heat-duty target.",
        "- No raw historian tags/timestamps, uncertainty bounds, compositions, exchanger geometry/connectivity, fouling resistance or cleaning history are supplied by this extract.",
        "- No explicit open redistribution licence was identified; citation and rights review remain required.",
        "",
        "## Source-reported PDM targets and literature discrepancy register",
        "",
        "| Quantity | Source value | Evidence location | Status |",
        "|---|---:|---|---|",
        "| Initial ΔTmin | 10°C | Table 1 shifted temperatures / methods | Source reported |",
        "| Optimum ΔTmin | 25°C | Abstract / trade-off section / results | Source reported |",
        "| Initial PDM hot utility | 41.26 × 10⁶ kJ/h | Fig. 3 / Fig. 5 | Source reported |",
        "| Initial PDM cold utility | 18.08 × 10⁶ kJ/h | Fig. 3 / Fig. 5 | Source reported |",
        "| Optimum PDM hot utility | 49.62 × 10⁶ kJ/h | Fig. 4 / Fig. 6 / Table 3 | Source reported |",
        "| Optimum PDM cold utility | 26.44 × 10⁶ kJ/h | Fig. 4 / Fig. 6 / Table 3 | Source reported |",
        "| TAC at 10°C | 1.690 × 10⁶ USD/y | Fig. 5 / results | Source reported |",
        "| TAC at 25°C | 1.662 × 10⁶ USD/y | Trade-off prose, printed p. 22 | Conflicts with abstract and Fig. 6 |",
        "| TAC at 25°C | 1.663 × 10⁶ USD/y | Abstract / results / Fig. 6 | Source reported; preserve alongside 1.662 |",
        "",
        "Additional source metadata issue: the PDF front matter states “Received 10 August 2021; Accepted 05 August 2021”, where the acceptance date precedes the received date.",
        "",
        "## Reproducibility",
        "",
        "Run: `python datasets/Kaduna-refinery-VDU-pinch-2021/validate_kaduna_vdu.py`",
        "Generated machine-readable output: `validation/validation-summary.json`.",
        "",
    ])
    (OUT / "VALIDATION-REPORT.md").write_text("\n".join(lines), encoding="utf-8")

    print("Kaduna VDU validation: PASS")
    print(f"Streams: {len(streams)} (hot={roles['hot']}, cold={roles['cold']})")
    print(f"Maximum relative CP*DeltaT residual: {maximum_relative_difference:.6f}%")
    print(f"Hot/cold stream sums: {hot_source_sum:.2f} / {cold_source_sum:.2f} million kJ/h")
    print("All Q values explicitly retained as formula-derived, not independent measurements.")


if __name__ == "__main__":
    main()
