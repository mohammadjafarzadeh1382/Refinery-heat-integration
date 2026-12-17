#!/usr/bin/env python3
"""Independent structural profiling of the pinned OIL-019 synthetic sample."""
from __future__ import annotations
import csv, json, math, statistics
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "datasets/synthetic-refinery-data/OIL-019-XpertSystems"
RAW, OUT = BASE / "raw", BASE / "processed"
SCHEMAS = {
 "refinery_units.csv": (360, ["refinery_id","unit_id","unit_type","throughput_bpd","operating_status"]),
 "distillation_columns.csv": (25500, ["column_id","tray_number","temperature_f","pressure_psi","reflux_ratio","timestamp"]),
 "cracking_operations.csv": (18400, ["unit_id","reactor_temp_f","catalyst_activity_pct","conversion_pct","coke_deposition_pct","timestamp"]),
 "process_control_loops.csv": (108000, ["loop_id","pv_value","sp_value","controller_output_pct","mode","timestamp"]),
 "heat_exchanger_network.csv": (43200, ["exchanger_id","inlet_temp_f","outlet_temp_f","fouling_factor","heat_duty_mmbtu_hr"]),
 "refinery_alarm_events.csv": (5000, ["alarm_id","unit_id","priority","alarm_type","duration_sec","timestamp"]),
 "blending_operations.csv": (10000, ["blend_id","product_grade","octane_rating","sulfur_content_ppm","blend_volume_bbl"]),
 "refinery_labels.csv": (360, ["unit_id","optimization_score","anomaly_flag","shutdown_risk"]),
}
def load(name):
 with (RAW/name).open(encoding="utf-8-sig",newline="") as f:
  rd=csv.DictReader(f); rows=list(rd)
  if rd.fieldnames != SCHEMAS[name][1]: raise AssertionError(f"{name}: schema mismatch")
 if len(rows)!=SCHEMAS[name][0]: raise AssertionError(f"{name}: row-count mismatch")
 return rows
def num(r,k):
 x=float(r[k])
 if not math.isfinite(x): raise AssertionError(f"non-finite {k}")
 return x
def summary(xs):
 xs=list(xs)
 return {"n":len(xs),"min":round(min(xs),6),"max":round(max(xs),6),"mean":round(statistics.fmean(xs),6),"median":round(statistics.median(xs),6),"stdev":round(statistics.stdev(xs),6) if len(xs)>1 else 0}
def corr(x,y):
 mx,my=statistics.fmean(x),statistics.fmean(y); dx=[a-mx for a in x]; dy=[b-my for b in y]
 den=math.sqrt(sum(a*a for a in dx)*sum(b*b for b in dy))
 return round(sum(a*b for a,b in zip(dx,dy))/den,6) if den else None
def main():
 OUT.mkdir(parents=True,exist_ok=True)
 d={k:load(k) for k in SCHEMAS}
 units=d["refinery_units.csv"]; uid={r["unit_id"]:r for r in units}; ids=set(uid)
 refcounts=Counter(r["refinery_id"] for r in units)
 assert len(ids)==360 and len(refcounts)==30 and set(refcounts.values())=={12}
 types=Counter(r["unit_type"] for r in units); statuses=Counter(r["operating_status"] for r in units)
 dist=d["distillation_columns.csv"]
 assert {r["column_id"] for r in dist}<=ids
 disttypes=Counter(uid[r["column_id"]]["unit_type"] for r in dist); assert set(disttypes)<={"CDU","VDU"}
 tray=[num(r,"tray_number") for r in dist]; traytemp=[num(r,"temperature_f") for r in dist]
 crack=d["cracking_operations.csv"]
 assert {r["unit_id"] for r in crack}<=ids
 cracktypes=Counter(uid[r["unit_id"]]["unit_type"] for r in crack); assert set(cracktypes)<={"FCC","Hydrocracker"}
 quality_flags=[]
 for row_no,r in enumerate(crack,start=2):
  v=num(r,"conversion_pct")
  if v<0 or v>100:
   quality_flags.append({"table":"cracking_operations.csv","row_number":row_no,"record_key":r["unit_id"],"field":"conversion_pct","value":r["conversion_pct"],"severity":"critical","rule":"conversion_pct must be within 0..100 percent"})
 controls=d["process_control_loops.csv"]; control_uids=[]
 for r in controls:
  assert "_LOOP_" in r["loop_id"]; control_uids.append(r["loop_id"].rsplit("_LOOP_",1)[0])
 assert set(control_uids)<=ids and set(Counter(control_uids).values())=={300}
 assert len({r["loop_id"] for r in controls})==len(controls)
 track=[num(r,"pv_value")-num(r,"sp_value") for r in controls]
 hx=d["heat_exchanger_network.csv"]; hx_uids=[]
 for r in hx:
  assert "_HX_" in r["exchanger_id"]; hx_uids.append(r["exchanger_id"].rsplit("_HX_",1)[0])
 assert set(hx_uids)<=ids and set(Counter(hx_uids).values())=={120}
 dt=[num(r,"inlet_temp_f")-num(r,"outlet_temp_f") for r in hx]; assert min(dt)>0
 foul=[num(r,"fouling_factor") for r in hx]; duty=[num(r,"heat_duty_mmbtu_hr") for r in hx]
 alarms=d["refinery_alarm_events.csv"]; assert {r["unit_id"] for r in alarms}<=ids
 assert len({r["alarm_id"] for r in alarms})==len(alarms)
 blends=d["blending_operations.csv"]; assert all("unit_id" not in r and "refinery_id" not in r for r in blends)
 labels=d["refinery_labels.csv"]; assert {r["unit_id"] for r in labels}==ids and len(labels)==len(ids)
 for row_no,r in enumerate(labels,start=2):
  for field in ("optimization_score","shutdown_risk"):
   v=num(r,field)
   if v<0 or v>1:
    quality_flags.append({"table":"refinery_labels.csv","row_number":row_no,"record_key":r["unit_id"],"field":field,"value":r[field],"severity":"critical","rule":f"{field} must be within 0..1"})
  if r["anomaly_flag"] not in ("0","1"):
   quality_flags.append({"table":"refinery_labels.csv","row_number":row_no,"record_key":r["unit_id"],"field":"anomaly_flag","value":r["anomaly_flag"],"severity":"critical","rule":"anomaly_flag must be binary"})
 throughput={r["unit_id"]:num(r,"throughput_bpd") for r in units}
 labelscore=[num(r,"optimization_score") for r in labels]; labelthroughput=[throughput[r["unit_id"]] for r in labels]
 anomaly_rate=statistics.fmean(int(r["anomaly_flag"]) for r in labels)
 times={}
 for filename,field in [("distillation_columns.csv","timestamp"),("cracking_operations.csv","timestamp"),("process_control_loops.csv","timestamp"),("refinery_alarm_events.csv","timestamp")]:
  ts=[datetime.fromisoformat(r[field]) for r in d[filename]]
  times[filename]={"min":min(ts).isoformat(sep=" "),"max":max(ts).isoformat(sep=" ")}
 profile={
  "classification":"synthetic","source_revision":"a57667616d96ded1ea754097b08ae5c0871013b8","license":"CC-BY-NC-4.0",
  "total_rows":sum(map(len,d.values())),"raw_csv_bytes":sum((RAW/k).stat().st_size for k in SCHEMAS),
  "row_counts":{k:len(v) for k,v in d.items()},"refinery_count":len(refcounts),"unit_count":len(ids),
  "unit_type_counts":dict(types),"operating_status_counts":dict(statuses),
  "distillation_unit_type_counts":dict(disttypes),"cracking_unit_type_counts":dict(cracktypes),
  "alarm_type_counts":dict(Counter(r["alarm_type"] for r in alarms)),"alarm_priority_counts":dict(Counter(r["priority"] for r in alarms)),
  "numeric_profiles":{
   "throughput_bpd":summary(num(r,"throughput_bpd") for r in units),
   "distillation_temperature_f":summary(traytemp),"distillation_pressure_psi":summary(num(r,"pressure_psi") for r in dist),
   "cracking_conversion_pct":summary(num(r,"conversion_pct") for r in crack),
   "control_tracking_error":summary(track),"hx_delta_t_f":summary(dt),"hx_fouling_factor":summary(foul),
   "hx_heat_duty_mmbtu_hr":summary(duty),"blend_octane_rating":summary(num(r,"octane_rating") for r in blends),
   "blend_sulfur_content_ppm":summary(num(r,"sulfur_content_ppm") for r in blends)},
  "diagnostic_correlations_not_validation":{
   "distillation_tray_number_vs_temperature":corr(tray,traytemp),
   "hx_fouling_factor_vs_heat_duty":corr(foul,duty),
   "unit_label_optimization_score_vs_throughput":corr(labelscore,labelthroughput)},
  "unit_label_anomaly_rate":round(anomaly_rate,6),"timestamp_ranges":times,
  "quality_flag_count":len(quality_flags),"quality_flags":quality_flags,
  "structural_checks":{"all_schemas_and_rows_match_manifest":True,"30_refineries_12_units_each":True,
   "detail_keys_resolve_to_unit_master":True,"300_control_rows_per_unit":True,"120_hx_rows_per_unit":True,
   "all_hx_inlet_above_outlet":True,"one_label_per_unit":True,"blending_has_no_refinery_linkage":True},
  "disposition":"SYNTHETIC SOFTWARE TEST FIXTURE ONLY; EXCLUDE FROM MEASURED REFINERY DATA AND INDUSTRIAL VALIDATION"}
 with (OUT/"data-quality-flags.csv").open("w",encoding="utf-8-sig",newline="") as f:
  fields=["table","row_number","record_key","field","value","severity","rule"]
  writer=csv.DictWriter(f,fieldnames=fields); writer.writeheader(); writer.writerows(quality_flags)
 (OUT/"profile-summary.json").write_text(json.dumps(profile,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
 lines=["# OIL-019 sample — independent profile and structural QA","","**Classification:** synthetic sample; not measured refinery data.",
  "**Pinned revision:** a57667616d96ded1ea754097b08ae5c0871013b8.","**License:** CC-BY-NC-4.0 (non-commercial only).","",
  "## Dataset totals","",f"- CSV files: {len(d)}",f"- Total rows: {profile['total_rows']:,}",
  f"- Raw CSV bytes: {profile['raw_csv_bytes']:,}",f"- Refinery IDs: {len(refcounts)}",f"- Unit IDs: {len(ids)}",
  "- Exactly 12 units per refinery.","","## Table row counts","","| Table | Rows |","|---|---:|"]
 for k,v in d.items(): lines.append(f"| {k} | {len(v):,} |")
 lines += ["","## Structural QA","",
  "- All eight source schemas and row counts match the pinned manifest.",
  "- All detail-table unit keys resolve to the unit master.",
  "- Exactly 300 control snapshots and 120 exchanger rows occur per unit.",
  "- HX inlet temperature exceeds outlet temperature in every row.",
  "- Labels cover each unit once; blending has no refinery/unit foreign key.",
  "- All supplied timestamps parse; ranges are recorded in profile-summary.json.","",
  "## Data-quality flags","",f"- Critical physical-domain flags: {len(quality_flags)}.",
  "- conversion_pct above 100% is physically impossible and is retained in the source file but excluded from valid-range modelling unless corrected by the publisher.",
  "- Row-level details are in data-quality-flags.csv.","",
  "## Data-quality flags","",f"- Critical physical-domain flags: {len(quality_flags)}.",
  "- conversion_pct above 100% is physically impossible; the original row is retained and flagged, not silently corrected.",
  "- Row-level details are in data-quality-flags.csv.","",
  "## Diagnostic results (not physical validation)","",
  f"- Tray number vs. distillation temperature Pearson r: {profile['diagnostic_correlations_not_validation']['distillation_tray_number_vs_temperature']}.",
  f"- Fouling factor vs. heat duty Pearson r: {profile['diagnostic_correlations_not_validation']['hx_fouling_factor_vs_heat_duty']}.",
  f"- Optimization label vs. throughput Pearson r: {profile['diagnostic_correlations_not_validation']['unit_label_optimization_score_vs_throughput']}.",
  f"- Unit-level anomaly flag rate: {anomaly_rate:.4f}.","",
  "The publisher states that the fields are predominantly marginal Gaussian/uniform samples; labels are independently sampled; fouling is not runtime-conditioned; distillation temperature is not conditioned on tray position; and the control-loop table is a single per-unit sequence rather than a multi-loop network.",
  "These descriptive correlations do not establish physical relationships or predictive validity.","",
  "## Scientific disposition","",
  "**Accept only as a synthetic software/pipeline test fixture. Exclude from measured refinery stream datasets, real-plant ML evidence, independent industrial validation and fouling-progression validation.** The HX table has no timestamps, exchanger geometry, flow/CP, process-service pairing, U-value, area or network connectivity, so it cannot support a defensible HEN energy-balance reconstruction.",
  "Original CSV files are unchanged; this report and profile-summary.json are derived diagnostics only.",""]
 (OUT/"QA-REPORT.md").write_text("\n".join(lines),encoding="utf-8")
 print("OIL-019 structural QA PASS")
 print(f"8 tables; {profile['total_rows']:,} rows; 30 refineries; 360 units")
 print("Foreign keys, 300 controls/unit, 120 HX/unit, cooling direction, labels and timestamps PASS")
 print("Synthetic-only disposition retained; no industrial validation claim")
if __name__=="__main__": main()
