#!/usr/bin/env python3
"""Deterministic source-version and printed-precision sensitivity for Zawiya CDU."""
from __future__ import annotations
import csv, hashlib, json, random, statistics, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from pta import Stream, analyze_streams
OLD=ROOT/"datasets/Zawiya-refinery-CDU-2022-Rahouma/streams/published-stream-table.csv"
NEW=ROOT/"datasets/Zawiya-refinery-CDU-2026/streams/published-stream-table.csv"
OUT=ROOT/"results/source-sensitivity"
DT=20.0
N=10000
SEED=20261218

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(encoding="utf-8-sig",newline="") as f:
        r=csv.DictReader(f); rows=list(r); headers=r.fieldnames
    def key(*names): return next(x for x in names if x in headers)
    k_id=key("stream_id","stream_name"); k_role=key("stream_type","role")
    k_s=key("supply_temperature_C"); k_t=key("target_temperature_C")
    k_cp=key("heat_capacity_flow_kW_per_K")
    out=[]
    for x in rows:
        role="hot" if x[k_role].lower().startswith("hot") else "cold"
        out.append(Stream(x[k_id],role,float(x[k_s]),float(x[k_t]),float(x[k_cp])))
    return out, rows, (k_id,k_role,k_s,k_t,k_cp)
def signature(ss):
    return sorted((s.stream_id,s.role,s.supply_temperature_C,s.target_temperature_C,s.CP_kW_per_K) for s in ss)
def half(raw):
    n=len(raw.split(".",1)[1]) if "." in raw else 0
    return 0.5*10**(-n)
def pct(v,p):
    z=sorted(v); q=(len(z)-1)*p; i=int(q); j=min(i+1,len(z)-1)
    return z[i]*(j-q)+z[j]*(q-i)

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    old,old_rows,_=read(OLD); new,new_rows,keys=read(NEW)
    if signature(old)!=signature(new):
        raise SystemExit("2022 and 2026 CP/T tables differ; stop for manual review")
    runs=[]
    for name,ss,path in [("2022_CP_T_arithmetic_reconstruction",old,OLD),("2026_canonical",new,NEW)]:
        r=analyze_streams(ss,DT,case_id=name,input_metadata={"path":str(path.relative_to(ROOT)),"sha256":sha(path)})
        t=r["targets"]
        runs.append({"basis":name,"QHmin_kW":t["minimum_hot_utility_QHmin_kW"],
          "QCmin_kW":t["minimum_cold_utility_QCmin_kW"],"heat_recovery_kW":t["maximum_process_heat_recovery_kW"],
          "energy_identity_residual_kW":t["energy_identity_residual_kW"],"input_sha256":sha(path),
          "note":"2022 CP/T-only reconstruction is not reproduction of the 2022 reported PTA target." if name.startswith("2022") else "Canonical 2026 PTA reproduction."})
    with (OUT/"ZAWIYA-CDU-SOURCE-VERSION-PTA-2026-12-18.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(runs[0])); w.writeheader(); w.writerows(runs)
    k_id,k_role,k_s,k_t,k_cp=keys
    rng=random.Random(SEED)
    samples={k:[] for k in ("QHmin_kW","QCmin_kW","heat_recovery_kW","total_hot_duty_kW","total_cold_duty_kW")}
    for _ in range(N):
        ss=[]
        for row in new_rows:
            role="hot" if row[k_role].lower().startswith("hot") else "cold"
            s=float(row[k_s])+rng.uniform(-half(row[k_s]),half(row[k_s]))
            t=float(row[k_t])+rng.uniform(-half(row[k_t]),half(row[k_t]))
            cp=float(row[k_cp])+rng.uniform(-half(row[k_cp]),half(row[k_cp]))
            ss.append(Stream(row[k_id],role,s,t,cp))
        t=analyze_streams(ss,DT)["targets"]
        vals={"QHmin_kW":t["minimum_hot_utility_QHmin_kW"],"QCmin_kW":t["minimum_cold_utility_QCmin_kW"],
          "heat_recovery_kW":t["maximum_process_heat_recovery_kW"],"total_hot_duty_kW":t["total_hot_process_duty_kW"],
          "total_cold_duty_kW":t["total_cold_process_duty_kW"]}
        for k,v in vals.items(): samples[k].append(v)
    baseline=analyze_streams(new,DT)["targets"]
    base_map={"QHmin_kW":"minimum_hot_utility_QHmin_kW","QCmin_kW":"minimum_cold_utility_QCmin_kW",
      "heat_recovery_kW":"maximum_process_heat_recovery_kW","total_hot_duty_kW":"total_hot_process_duty_kW",
      "total_cold_duty_kW":"total_cold_process_duty_kW"}
    summary=[]
    for k,v in samples.items():
        summary.append({"metric":k,"n":N,"seed":SEED,"baseline":baseline[base_map[k]],"minimum":min(v),
          "p2_5":pct(v,.025),"median":pct(v,.5),"mean":statistics.fmean(v),"p97_5":pct(v,.975),
          "maximum":max(v),"sample_sd":statistics.stdev(v),
          "interpretation":"Printed-digit rounding propagation only; not measurement uncertainty or a confidence interval."})
    with (OUT/"ZAWIYA-CDU-DISPLAY-PRECISION-SENSITIVITY-2026-12-18.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(summary[0])); w.writeheader(); w.writerows(summary)
    report={"experiment_id":"EXP-12","run_id":"EXP-12-ZAWIYA-CDU-2026-12-18","delta_T_min_C":DT,
      "sample_count":N,"random_seed":SEED,"canonical_input":str(NEW.relative_to(ROOT)),
      "historical_input":str(OLD.relative_to(ROOT)),"canonical_sha256":sha(NEW),"historical_sha256":sha(OLD),
      "cp_t_bases_identical":True,"source_version_results":runs,"precision_summary":summary,
      "warning":"Independent uniform perturbations bounded by half the last displayed decimal unit represent a hypothetical rounding model only. They are not empirical measurement uncertainty, confidence intervals, sensor accuracy or process variability."}
    (OUT/"EXP-12-ZAWIYA-CDU-DISPLAY-PRECISION-2026-12-18.json").write_text(json.dumps(report,indent=2,ensure_ascii=False,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps({"status":"COMPLETED","experiment_id":"EXP-12","sample_count":N,"source_version":runs,"precision_summary":summary},indent=2))
if __name__=="__main__": main()
