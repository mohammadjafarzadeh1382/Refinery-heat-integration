#!/usr/bin/env python3
"""Read-only QA for the Nynas refinery 2011 Table 5 stream transcription.

Preserves all published values, screens sensible-duty arithmetic, and verifies
the one-to-one canonical mapping. No source data are modified.
"""
from __future__ import annotations
import csv, hashlib, json, math
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parent
REPO=ROOT.parents[1]
STREAMS=ROOT/"streams"/"published-stream-table.csv"
DUTY_HISTORY=ROOT/"streams"/"duty-reconciliation.csv"
CANONICAL=REPO/"datasets"/"normalized"/"core-streams-canonical-v1.csv"
VALIDATION=ROOT/"validation"
EXPECTED_IDS={"1A","1B","2","3","4","5A","5B","5C","6","7","8","9","10A","10B","10C","11A","11B","11C","12","13","14","15"}
PHASE_CHANGE={"5B","10B","11B"}
DERIVED_CP={"8"}
HYSYS={"5A","5B","5C","10A","10B","10C","11A","11B","11C"}

def read_csv(path):
    with path.open("r",encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]) if rows else ["status"])
        writer.writeheader()
        writer.writerows(rows)

def num(x):
    v=float(x)
    if not math.isfinite(v): raise AssertionError(f"non-finite numeric: {x}")
    return v

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def close(a,b,tol,label):
    if abs(a-b)>tol: raise AssertionError(f"{label}: {a} != {b}")

def main():
    VALIDATION.mkdir(parents=True,exist_ok=True)
    source=read_csv(STREAMS)
    history=read_csv(DUTY_HISTORY)
    canonical=read_csv(CANONICAL)
    ids=[r["stream_id"] for r in source]
    if len(source)!=22 or len(ids)!=len(set(ids)) or set(ids)!=EXPECTED_IDS:
        raise AssertionError("Table 5 must contain the 22 expected unique stream IDs")
    labels=Counter(r["hot_cold"] for r in source)
    if labels!=Counter({"Hot":15,"Cold":7}):
        raise AssertionError(f"Unexpected Table 5 source-label counts: {dict(labels)}")
    history_by={r["stream_id"]:r for r in history}
    if set(history_by)!=EXPECTED_IDS or len(history_by)!=22:
        raise AssertionError("Duty reconciliation file must contain all 22 source IDs")
    nynas=[r for r in canonical if r["dataset_id"]=="NYNAS_2011"]
    canonical_by={r["stream_id"]:r for r in nynas}
    if len(canonical)!=223: raise AssertionError(f"Canonical store row count changed: {len(canonical)}")
    if len(nynas)!=22 or set(canonical_by)!=EXPECTED_IDS:
        raise AssertionError("Canonical Nynas one-to-one crosswalk failed")

    recalcs=[]
    roles=Counter()
    over1=[]; over5=[]
    for r in source:
        sid=r["stream_id"]
        source_label=r["hot_cold"]
        ts=num(r["T_start_C"]); tt=num(r["T_target_C"])
        flow=num(r["mass_flow_kg_s"]); cp=num(r["Cp_kJ_kgK"])
        qpub=num(r["Q_published_signed_kW"])
        if flow<=0 or cp<=0: raise AssertionError(f"{sid}: nonpositive flow or Cp")
        role="hot_process" if ts>tt else "cold_process" if ts<tt else ""
        if not role: raise AssertionError(f"{sid}: zero temperature change without phase annotation")
        roles[role]+=1
        if role=="hot_process" and qpub>=0: raise AssertionError(f"{sid}: hot stream has nonnegative signed duty")
        if role=="cold_process" and qpub<=0: raise AssertionError(f"{sid}: cold stream has nonpositive signed duty")
        cp_flow=flow*cp
        qcalc=cp_flow*(tt-ts)
        diff=abs(qcalc-qpub)
        rel=diff/max(abs(qpub),1e-12)*100
        scope="excluded_phase_change_segment" if sid in PHASE_CHANGE else "excluded_source_derived_heat_capacity" if sid in DERIVED_CP else "screen_only_not_independent_raw_measurement_validation"
        if scope.startswith("screen_only"):
            if rel>1: over1.append(sid)
            if rel>5: over5.append(sid)
        provenance="hysys_simulated" if sid in HYSYS else "source_energy_balance_derived_cp" if sid in DERIVED_CP else "published_mixed_process_data"

        c=canonical_by[sid]
        if c["stream_role"]!=role: raise AssertionError(f"{sid}: canonical role mismatch")
        pairs=[
            ("supply_temperature_C",ts,1e-9),
            ("target_temperature_C",tt,1e-9),
            ("heat_duty_kW",abs(qpub),1e-9),
            ("heat_duty_signed_kW",qpub,1e-9),
            ("mass_flow_kg_s",flow,1e-9),
            ("cp_kW_per_K",cp_flow,1e-8),
        ]
        for field,expected,tol in pairs:
            close(num(c[field]),expected,tol,f"{sid} canonical {field}")
        if c["source_file"]!="datasets/Nynas-refinery-2011/streams/published-stream-table.csv":
            raise AssertionError(f"{sid}: canonical source path mismatch")
        if c["source_table"]!="Table 5, printed page 22":
            raise AssertionError(f"{sid}: canonical source table mismatch")
        if sid=="9" and not(source_label=="Cold" and role=="hot_process" and qpub==-83):
            raise AssertionError("Stream 9 source conflict not retained")
        if sid in PHASE_CHANGE and "phase_change_or_isothermal" not in c["phase_or_service"]:
            raise AssertionError(f"{sid}: phase-change provenance missing from canonical row")
        if sid=="8" and c["cp_basis"]!="derived_from_source_energy_balance":
            raise AssertionError("Segment 8 source-derived CP basis not preserved")

        # Compare generated arithmetic against the previously archived reconciliation.
        h=history_by[sid]
        close(num(h["Q_recalculated_mCpDeltaT_kW"]),qcalc,0.0011,f"{sid} duty-history recalculation")
        close(num(h["relative_difference_percent"]),rel,0.011,f"{sid} duty-history relative difference")
        if h["Table5_HotCold_label"]!=source_label:
            raise AssertionError(f"{sid}: source label changed in duty history")
        recalcs.append({
            "stream_id":sid,
            "source_label_hot_cold":source_label,
            "normalized_role":role,
            "T_start_C":ts,
            "T_target_C":tt,
            "mass_flow_kg_s":flow,
            "Cp_kJ_kgK":cp,
            "mCp_kW_K":round(cp_flow,9),
            "Q_published_signed_kW":qpub,
            "Q_recalculated_signed_kW":round(qcalc,9),
            "absolute_difference_kW":round(diff,9),
            "relative_difference_percent":round(rel,6),
            "screening_scope":scope,
            "provenance_class":provenance,
            "canonical_crosswalk":"PASS",
        })
    if roles!=Counter({"hot_process":16,"cold_process":6}):
        raise AssertionError(f"Unexpected normalized role counts: {dict(roles)}")
    if len(over1)!=9 or set(over1)!={"1B","2","4","9","10A","10C","11A","11C","12"}:
        raise AssertionError(f"Unexpected >1% screen population: {over1}")
    if len(over5)!=3 or set(over5)!={"10C","11A","11C"}:
        raise AssertionError(f"Unexpected >5% screen population: {over5}")
    write_csv(VALIDATION/"stream-screen-recalculation.csv",recalcs)
    source_hash=sha(STREAMS); canonical_hash=sha(CANONICAL)
    summary={
        "status":"PASS_WITH_REVIEW_FLAGS",
        "generated_at_utc":datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source_stream_rows":22,
        "source_original_labels":dict(labels),
        "normalized_roles":dict(roles),
        "phase_change_rows_excluded":3,
        "source_derived_cp_rows_excluded":1,
        "hysys_simulation_based_rows":sum(1 for x in recalcs if x["provenance_class"]=="hysys_simulated"),
        "eligible_sensible_duty_screen_rows":18,
        "relative_difference_gt_1_percent_stream_ids":sorted(over1),
        "relative_difference_gt_5_percent_stream_ids":sorted(over5),
        "canonical_total_rows":len(canonical),
        "canonical_nynas_rows":len(nynas),
        "canonical_crosswalk_status":"PASS",
        "stream9_source_label":"Cold",
        "stream9_normalized_role":"hot_process_provisional",
        "stream9_source_conflict":"Table 5 label conflicts with Figure 14 depiction; decreasing temperature and negative duty support provisional hot role",
        "source_table_sha256":source_hash,
        "canonical_store_sha256":canonical_hash,
        "data_class":"published_average_refinery_distillation_case_mixed_PI_HYSYS_derived",
        "not_raw_historian":True,
        "not_time_series":True,
        "not_independent_measurement_validation":True,
        "source_period_ambiguity_retained":True,
    }
    (VALIDATION/"validation-summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=[
        "# Nynas refinery 2011 — reproducible stream transcription QA","",
        f"- Generated UTC: {summary['generated_at_utc']}",
        "- Source: Gunnarsson and Magnusson (2011), Table 5, printed page 22.",
        "- Table 5 rows: 22; original labels 15 Hot / 7 Cold.",
        "- Normalized process roles: 16 hot / 6 cold; stream 9 is provisional and original label remains Cold.",
        f"- Canonical store: {len(canonical)} total rows, including 22 Nynas rows; one-to-one ID/value crosswalk passed.",
        "",
        "## Sensible-duty consistency screen","",
        "- Eligible rows: 18; excluded phase-change rows: 5B, 10B, 11B; excluded source-derived CP row: 8.",
        f"- Relative discrepancy >1%: {len(over1)} rows ({', '.join(sorted(over1))}).",
        f"- Relative discrepancy >5%: {len(over5)} rows ({', '.join(sorted(over5))}).",
        "- This is an arithmetic consistency screen using published flow and Cp values; not independent raw measurement validation.",
        "- HYSYS-derived stream segments remain marked as simulated, not direct Historian measurements.",
        "",
        "## Stream 9 source conflict","",
        "- Table 5 labels VD gas as Cold, with 110→45°C and signed Q=-83 kW.",
        "- Figure 14 depicts the stream as a red/hot line; temperature decreases and signed duty is negative.",
        "- Canonical role is provisionally hot_process for thermodynamic consistency, while original Table 5 label remains unchanged.",
        "",
        "## Provenance and source-period limitations","",
        "- Segments 5A/5B/5C, 10A/10B/10C and 11A/11B/11C are associated with Aspen HYSYS condensing-curve simulations.",
        "- 5B, 10B and 11B are phase-change/condensing intervals, excluded from sensible mCpΔT screening.",
        "- Segment 8 specific heating value is derived from process energy balance, not independent Cp.",
        "- The thesis describes average process data collected from 5 May until August 2010 and says the 160/220 mode was active about 65% of operating time; the uncertainty discussion also refers to averaging one summer month and one mode. Treat rows as published averages for a selected condition, not a time series or unequivocal four-month average.",
        "- No raw PI historian export, timestamps, uncertainty bounds or longitudinal fouling/cleaning data are archived.",
        "",
        "## Disposition","",
        "Accepted as a published refinery distillation-area stream case for Pinch/classification/parser testing, with source-role, provenance and arithmetic review flags. Not raw Historian data, not a time-series dataset and not evidence for fouling/cleaning dynamics.",
        "",
        f"Source Table 5 SHA-256: {source_hash}",
        f"Canonical store SHA-256: {canonical_hash}",
        "",
    ]
    (VALIDATION/"QA-REPORT.md").write_text("\n".join(lines),encoding="utf-8")
    print("Nynas Table 5 and canonical crosswalk validation passed.")
    print(f"Source rows=22; canonical rows={len(canonical)}; Nynas crosswalk=22.")
    print(f"Eligible duty checks=18; >1%={len(over1)}; >5%={len(over5)}.")
    print("No source values changed; no raw database/historian rows generated.")

if __name__=="__main__":
    main()
