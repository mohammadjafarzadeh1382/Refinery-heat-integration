#!/usr/bin/env python3
"""Independent shifted-temperature heat-cascade reconstruction for Kaduna VDU.

The primary case uses published stream CP values. A secondary sensitivity case
normalizes CP from the published, formula-derived stream duty / absolute dT.
This is a numerical reproduction check, not independent plant validation.
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STREAMS_CSV = ROOT / "streams" / "published-stream-table.csv"
OUT = ROOT / "validation"
SOURCE_TARGETS = {
    10.0: {"hot": 41.26, "cold": 18.08},
    25.0: {"hot": 49.62, "cold": 26.44},
}
MAX_REVIEW_DIFFERENCE_PERCENT = 0.6


def read_streams() -> list[dict[str, object]]:
    with STREAMS_CSV.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 8:
        raise AssertionError(f"Expected 8 streams, found {len(rows)}")

    prepared: list[dict[str, object]] = []
    for row in rows:
        role = row["source_role"].strip().lower()
        if role not in {"hot", "cold"}:
            raise AssertionError(f"Unexpected role: {role}")
        ts = float(row["supply_temperature_C"])
        tt = float(row["target_temperature_C"])
        cp = float(row["source_CP_million_kJ_per_h_K"])
        duty = float(row["source_enthalpy_change_million_kJ_per_h"])
        if abs(tt - ts) <= 0 or cp <= 0 or duty <= 0:
            raise AssertionError(f"Invalid stream inputs: {row['stream_id']}")
        prepared.append({
            "stream_id": row["stream_id"],
            "role": role,
            "ts": ts,
            "tt": tt,
            "cp": cp,
            "source_duty": duty,
        })
    return prepared


def heat_cascade(
    streams: list[dict[str, object]],
    delta_tmin: float,
    *,
    normalize_cp_from_source_duty: bool,
) -> dict[str, float]:
    shifted: list[dict[str, float | str]] = []
    for stream in streams:
        role = str(stream["role"])
        ts = float(stream["ts"])
        tt = float(stream["tt"])
        cp = float(stream["cp"])
        if normalize_cp_from_source_duty:
            cp = float(stream["source_duty"]) / abs(tt - ts)
        shift = delta_tmin / 2.0 if role == "cold" else -delta_tmin / 2.0
        shifted.append({
            "role": role,
            "low": min(ts, tt) + shift,
            "high": max(ts, tt) + shift,
            "cp": cp,
        })

    boundaries = sorted(
        {float(s[key]) for s in shifted for key in ("low", "high")},
        reverse=True,
    )
    cascade = 0.0
    minimum = 0.0
    for high, low in zip(boundaries, boundaries[1:]):
        midpoint = (high + low) / 2.0
        hot_cp = sum(
            float(s["cp"]) for s in shifted
            if s["role"] == "hot" and float(s["low"]) < midpoint < float(s["high"])
        )
        cold_cp = sum(
            float(s["cp"]) for s in shifted
            if s["role"] == "cold" and float(s["low"]) < midpoint < float(s["high"])
        )
        cascade += (hot_cp - cold_cp) * (high - low)
        minimum = min(minimum, cascade)

    return {
        "hot_utility": -minimum,
        "cold_utility": cascade - minimum,
        "final_cascade": cascade,
    }


def main() -> None:
    streams = read_streams()
    rows: list[dict[str, object]] = []
    for dtmin, reported in SOURCE_TARGETS.items():
        for basis, normalize in (
            ("published_CP", False),
            ("CP_normalized_from_published_deltaH", True),
        ):
            result = heat_cascade(
                streams,
                dtmin,
                normalize_cp_from_source_duty=normalize,
            )
            for side in ("hot", "cold"):
                calculated = result["hot_utility" if side == "hot" else "cold_utility"]
                source_value = reported[side]
                difference = calculated - source_value
                relative = abs(difference) / source_value * 100.0
                if relative > MAX_REVIEW_DIFFERENCE_PERCENT:
                    raise AssertionError(
                        f"{dtmin:g} C {side} utility differs by {relative:.6f}% "
                        f"(screen limit {MAX_REVIEW_DIFFERENCE_PERCENT:.1f}%)"
                    )
                rows.append({
                    "deltaTmin_C": int(dtmin),
                    "CP_basis": basis,
                    "utility_side": side,
                    "reconstructed_million_kJ_per_h": f"{calculated:.6f}",
                    "source_reported_million_kJ_per_h": f"{source_value:.2f}",
                    "difference_million_kJ_per_h": f"{difference:.6f}",
                    "absolute_relative_difference_percent": f"{relative:.6f}",
                    "status": "REVIEW_SOURCE_ROUNDING_DIFFERENCE_RETAINED",
                })

    OUT.mkdir(parents=True, exist_ok=True)
    csv_path = OUT / "pdm-target-reconstruction.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    lines = [
        "# Kaduna VDU — independent PDM utility-target reconstruction",
        "",
        "**Purpose:** independently reconstruct the minimum hot/cold utility targets using a shifted-temperature heat cascade over the eight published PFD-derived streams.",
        "",
        "- Source: Bello and Zangeri (2021), Table 1 and Figures 3–6.",
        "- Source PDF: https://www.iosrjen.org/Papers/vol11_issue8/Series-2/D1108022026.pdf",
        "- Units below: million kJ/h.",
        "- Primary basis: CP values printed in Table 1.",
        "- Sensitivity basis: CP = published ΔH / |Tt − Ts|, which forces each stream duty to the source's rounded ΔH.",
        "- The sensitivity basis is not an independent dataset because the paper's ΔH values are themselves defined from CP and temperature difference.",
        "",
        "## Results",
        "",
        "| ΔTmin (°C) | CP basis | Utility | Reconstructed | Paper target | Relative difference (%) |",
        "|---:|---|---|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| {row['deltaTmin_C']} | {row['CP_basis']} | {row['utility_side']} | "
            f"{row['reconstructed_million_kJ_per_h']} | "
            f"{row['source_reported_million_kJ_per_h']} | "
            f"{row['absolute_relative_difference_percent']} |"
        )
    lines.extend([
        "",
        "## Interpretation",
        "",
        "The cascade reconstruction is close to, but not identical to, the utility targets reported by the paper. The primary published-CP basis has differences arising from the limited precision of the published stream table and possibly the source model's unreported internal precision. The duty-normalized CP sensitivity is closer, but it does not provide an independent validation because it is algebraically derived from the same source CP, temperatures and ΔH.",
        "",
        "A 0.6% screen is used only to flag gross reproduction mismatches. It is not a measurement uncertainty interval, confidence interval, or proof of the Aspen model's correctness. All residuals remain explicitly visible in the CSV.",
        "",
        "## Source-reported targets",
        "",
        "| ΔTmin | Hot utility | Cold utility |",
        "|---:|---:|---:|",
        "| 10°C | 41.26 × 10⁶ kJ/h | 18.08 × 10⁶ kJ/h |",
        "| 25°C | 49.62 × 10⁶ kJ/h | 26.44 × 10⁶ kJ/h |",
        "",
        "## Literature discrepancies retained",
        "",
        "- At ΔTmin=25°C, the paper's trade-off prose on printed page 22 gives TAC = 1.662 × 10⁶ USD/year. The abstract, evaluation text and Figure 6 give 1.663 × 10⁶ USD/year. Both are retained; the 1.663 value implies a 27,000 USD/year reduction from 1.690, while 1.662 implies 28,000.",
        "- The front matter lists Received 10 August 2021 and Accepted 05 August 2021, an internally inconsistent chronology.",
        "- The PDF provides PFD-derived values and discusses operating/lab data and Aspen tools, but this stream table does not provide raw historian tags, timestamps, uncertainty bounds or measured exchanger duties.",
        "",
        "## Decision",
        "",
        "**PASS WITH REVIEW FLAGS:** the heat-cascade implementation executes and reproduces the article's order of magnitude within the explicit 0.6% screen. Differences are not silently corrected and must be discussed if the paper uses these results. This does not constitute independent plant-data validation.",
        "",
    ])
    report_path = OUT / "PDM-TARGET-RECONCILIATION.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")

    print("Kaduna PDM target reconstruction: PASS WITH REVIEW FLAGS")
    for row in rows:
        print(
            f"DeltaTmin={row['deltaTmin_C']} C | {row['CP_basis']} | "
            f"{row['utility_side']}={row['reconstructed_million_kJ_per_h']} "
            f"(source {row['source_reported_million_kJ_per_h']}; "
            f"diff {row['absolute_relative_difference_percent']}%)"
        )


if __name__ == "__main__":
    main()
