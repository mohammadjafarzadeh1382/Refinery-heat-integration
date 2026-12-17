#!/usr/bin/env python3
"""Independent, non-destructive audit of MUC, MNM and GAMS benchmark files."""
from __future__ import annotations
import csv, hashlib, json, math, re
from collections import Counter
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
OUT=BASE/"validation"
VERSION="2026-12-17.1"

def sha256(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def write_csv(p, data, fields=None):
    if fields is None: fields=list(data[0]) if data else ["status"]
    with p.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore"); w.writeheader(); w.writerows(data)

def num(x):
    v=float(x)
    if not math.isfinite(v): raise ValueError(f"non-finite numeric: {x}")
    return v

def parse_muc(path):
    dtmin=None; rec=[]; bad=[]; review=[]; seen=set(); comments=0
    for ln,line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(),1):
        t=line.strip()
        if not t: continue
        if t.startswith(("Test case","Retrieved from","Manually digitized","Randomly generated")):
            comments+=1; continue
        p=t.split()
        if p[0].lower()=="dtmin":
            if len(p)!=2 or dtmin is not None: bad.append((ln,"DTmin","invalid/duplicate DTmin"))
            else: dtmin=num(p[1])
            continue
        m=re.fullmatch(r"(HS|CS|HU|CU)\d+",p[0],re.I)
        if not m or len(p)<4:
            bad.append((ln,p[0],"unknown record or wrong number of columns")); continue
        ident=p[0]; role=m.group(1).upper()
        if ident in seen: bad.append((ln,ident,"duplicate record ID"))
        seen.add(ident)
        try: tin,tout,val=map(num,p[1:4])
        except Exception as e: bad.append((ln,ident,str(e))); continue
        if role=="HS" and tin<tout: bad.append((ln,ident,"hot process inlet below outlet"))
        if role=="CS" and tin>tout: bad.append((ln,ident,"cold process inlet above outlet"))
        if role=="HU" and tin<tout: review.append((ln,ident,f"hot utility inlet below outlet ({tin} -> {tout}); retain source order pending primary-source check"))
        if role=="CU" and tin>tout: review.append((ln,ident,f"cold utility inlet above outlet ({tin} -> {tout}); retain source order pending primary-source check"))
        extra=" ".join(p[4:])
        if extra: review.append((ln,ident,"extra source columns preserved without interpretation: "+extra))
        if val<=0: bad.append((ln,ident,"FCp or utility cost non-positive"))
        rec.append({"id":ident,"role":role,"Tin":tin,"Tout":tout,"value":val,"extra_source_fields":extra,"source_line":ln})
    if dtmin is None or dtmin<=0: bad.append((0,"DTmin","missing or non-positive"))
    counts=Counter(r["role"] for r in rec)
    return {"dtmin":dtmin,"records":rec,"counts":counts,"bad":bad,"review":review,"comments":comments}

def parse_mip(path):
    cost=n=m=k=None; qh={}; qc={}; R={}; bad=[]
    for ln,line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(),1):
        t=line.strip()
        if not t: continue
        if t.startswith(("Test case","Retrieved from","Manually digitized","Randomly generated")): continue
        x=re.fullmatch(r"Cost\s*=\s*(\S+)",t,re.I)
        if x: cost=num(x.group(1)); continue
        x=re.fullmatch(r"([nmk])\s*=\s*(\d+)",t,re.I)
        if x:
            if x.group(1).lower()=="n": n=int(x.group(2))
            elif x.group(1).lower()=="m": m=int(x.group(2))
            else: k=int(x.group(2))
            continue
        x=re.fullmatch(r"(QH|QC)\[(\d+)\]\s*:\s*(.*)",t,re.I)
        if x:
            side=x.group(1).upper(); idx=int(x.group(2)); target=qh if side=="QH" else qc
            if idx in target: bad.append((ln,f"{side}[{idx}]","duplicate row"))
            tok=x.group(3).split()
            if len(tok)%2: bad.append((ln,f"{side}[{idx}]","odd number of interval/value tokens"))
            values={}
            for i in range(0,len(tok)-1,2):
                mt=re.fullmatch(r"T(\d+)",tok[i],re.I)
                if not mt: bad.append((ln,tok[i],"invalid interval label")); continue
                it=int(mt.group(1))
                if it in values: bad.append((ln,f"{side}[{idx}] T{it}","duplicate interval"))
                v=num(tok[i+1])
                if v<0: bad.append((ln,f"{side}[{idx}] T{it}","negative interval heat"))
                values[it]=v
            target[idx]=values
            continue
        x=re.fullmatch(r"R\[(\d+)\]\s*=\s*(\S+)",t,re.I)
        if x:
            idx=int(x.group(1))
            if idx in R: bad.append((ln,f"R[{idx}]","duplicate residual index"))
            R[idx]=num(x.group(2))
            continue
        bad.append((ln,"","unrecognized line: "+t[:80]))
    if cost is None or n is None or m is None or k is None: bad.append((0,"header","missing Cost/n/m/k"))
    if cost is not None and cost<0: bad.append((0,"Cost","negative objective"))
    if n is not None and (n<=0 or set(qh)!=set(range(n))): bad.append((0,"QH","n or QH indices inconsistent"))
    if m is not None and (m<=0 or set(qc)!=set(range(m))): bad.append((0,"QC","m or QC indices inconsistent"))
    cascade=[]
    if k is not None:
        if k<=0 or set(R)!=set(range(k+1)): bad.append((0,"R","expected residual indices 0..k"))
        for side,dd in (("QH",qh),("QC",qc)):
            for idx,vals in dd.items():
                for it,v in vals.items():
                    if it<0 or it>=k: bad.append((0,f"{side}[{idx}] T{it}","interval outside 0..k-1"))
        if set(R)==set(range(k+1)) and set(qh)==set(range(n or 0)) and set(qc)==set(range(m or 0)):
            if abs(R[0])>1e-6 or abs(R[k])>1e-6: bad.append((0,"R","initial/final residual is non-zero"))
            for it in range(k):
                h=sum(v.get(it,0) for v in qh.values()); c=sum(v.get(it,0) for v in qc.values())
                calc=R[it]+h-c; diff=R[it+1]-calc; tol=max(0.02,1e-6*max(abs(calc),abs(R[it+1]),1))
                cascade.append({"interval":it,"QH_total":h,"QC_total":c,"R_in":R[it],
                                "R_out_source":R[it+1],"R_out_calculated":calc,
                                "difference":diff,"tolerance":tol,"pass":abs(diff)<=tol})
    return {"cost":cost,"n":n,"m":m,"k":k,"qh":qh,"qc":qc,"R":R,"bad":bad,"cascade":cascade}

def inspect_gms(path):
    text=path.read_text(encoding="utf-8-sig",errors="replace"); sets={}
    for key in ("H","C","S","W","K"):
        x=re.search(rf"Set\s+{key}\b[\s\S]*?/\s*([^/;]+?)\s*/\s*;",text,re.I)
        if x:
            val=" ".join(x.group(1).split()); m=re.search(r"(\d+)\s*\*\s*(\d+)",val)
            sets[key]=int(m.group(2))-int(m.group(1))+1 if m else len(val.split())
    x=re.search(r"execseed\s*=\s*([^;]+)",text,re.I)
    seed=x.group(1).strip() if x else ""
    return {"file":str(path.relative_to(BASE)),"bytes":path.stat().st_size,
            "H":sets.get("H",""),"C":sets.get("C",""),"S":sets.get("S",""),
            "W":sets.get("W",""),"K":sets.get("K",""),
            "uses_random_function":bool(re.search(r"\buniform(int)?\s*\(",text,re.I)),
            "execseed":seed,"clock_seed":("gmillisec" in seed.lower())}

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    raw=sorted((BASE/"raw").rglob("*.dat"))
    mip=sorted((BASE/"mip_instances").rglob("*.dat"))
    gms=sorted((BASE/"gms-source").rglob("*.gms"))
    if (len(raw),len(mip),len(gms))!=(51,54,18):
        raise AssertionError(f"Unexpected input inventory: raw/MIP/GMS={len(raw)}/{len(mip)}/{len(gms)}")
    flags=[]; muc_records=[]; muc_profiles=[]; mip_profiles=[]; mip_heat=[]; crosswalk=[]
    rawmap={}
    for p in raw:
        rel=str(p.relative_to(BASE/"raw")); a=parse_muc(p); rawmap[rel]=a
        for ln,rec,issue in a["bad"]:
            flags.append({"file":str(p.relative_to(BASE)),"row":ln,"record":rec,"severity":"critical","issue":issue})
        for ln,rec,issue in a["review"]:
            flags.append({"file":str(p.relative_to(BASE)),"row":ln,"record":rec,"severity":"review","issue":issue})
        c=a["counts"]; counts={x:c.get(x,0) for x in ("HS","CS","HU","CU")}
        muc_profiles.append({"file":rel,"DTmin":a["dtmin"],"HS":counts["HS"],"CS":counts["CS"],
                        "HU":counts["HU"],"CU":counts["CU"],"MNM_n_expected":counts["HS"]+counts["HU"],
                        "MNM_m_expected":counts["CS"]+counts["CU"],"records":len(a["records"]),"comment_lines":a["comments"]})
        for r in a["records"]:
            muc_records.append({"source_file":rel,"record_id":r["id"],"role":r["role"],
                                "Tin_source":r["Tin"],"Tout_source":r["Tout"],
                                "FCp_or_utility_cost_source":r["value"],
                                "extra_source_fields":r["extra_source_fields"],
                                "units":"not explicitly stated in source .dat; not converted"})
    for p in mip:
        rel=str(p.relative_to(BASE/"mip_instances")); a=parse_mip(p)
        for ln,rec,issue in a["bad"]:
            flags.append({"file":str(p.relative_to(BASE)),"row":ln,"record":rec,"severity":"critical","issue":issue})
        fails=[x for x in a["cascade"] if not x["pass"]]
        for x in fails:
            flags.append({"file":str(p.relative_to(BASE)),"row":"","record":f"R[{x['interval']}]",
                          "severity":"critical","issue":f"residual recurrence error {x['difference']} > tolerance {x['tolerance']}"})
        source=rawmap.get(rel)
        if source is None:
            if rel in ("large_scale/large_scale4.dat","large_scale/large_scale5.dat","large_scale/large_scale6.dat"):
                status="generated_from_upstream_large_scale_generator_no_raw_snapshot"
                issue="upstream generator explicitly creates large_scale4-6 from random 80H/80C parameters, but generated MUC snapshots are not archived; retain this as a reproducibility/source-snapshot gap"
            else:
                status="missing_raw_source"
                issue="no same-name raw MUC source in archive; provenance crosswalk missing"
            flags.append({"file":str(p.relative_to(BASE)),"row":"","record":"","severity":"review","issue":issue})
            crosswalk.append({"mip_file":rel,"raw_muc_file":"","raw_hot_plus_HU":"","raw_cold_plus_CU":"",
                              "mip_n":a["n"],"mip_m":a["m"],"status":status})
        else:
            c=source["counts"]; hot_proc=c.get("HS",0); cold_proc=c.get("CS",0)
            hot_max=hot_proc+c.get("HU",0); cold_max=cold_proc+c.get("CU",0)
            # MNM excludes utility streams that receive zero load in the solved MUC optimum.
            ok=(hot_proc<=a["n"]<=hot_max and cold_proc<=a["m"]<=cold_max)
            active_hu=a["n"]-hot_proc; active_cu=a["m"]-cold_proc
            if not ok: flags.append({"file":str(p.relative_to(BASE)),"row":"","record":"","severity":"critical",
                                      "issue":f"MNM n,m={a['n']},{a['m']} outside MUC process/utility range n={hot_proc}..{hot_max}, m={cold_proc}..{cold_max}"})
            status="PASS" if ok and active_hu==c.get("HU",0) and active_cu==c.get("CU",0) else ("PASS_OMITTED_UNUSED_UTILITY" if ok else "dimension_mismatch")
            crosswalk.append({"mip_file":rel,"raw_muc_file":rel,"raw_process_hot":hot_proc,
                              "raw_available_HU":c.get("HU",0),"MNM_active_HU":active_hu,
                              "raw_process_cold":cold_proc,"raw_available_CU":c.get("CU",0),
                              "MNM_active_CU":active_cu,"mip_n":a["n"],"mip_m":a["m"],"status":status})
        mip_profiles.append({"file":rel,"objective_cost":a["cost"],"n":a["n"],"m":a["m"],"k_intervals":a["k"],
                        "QH_rows":len(a["qh"]),"QC_rows":len(a["qc"]),"R_values":len(a["R"]),
                        "cascade_checks":len(a["cascade"]),"cascade_failures":len(fails),"structural_errors":len(a["bad"])})
        for side,dd in (("QH",a["qh"]),("QC",a["qc"])):
            for idx,vals in dd.items():
                for it,v in vals.items(): mip_heat.append({"file":rel,"side":side,"stream_index":idx,"interval":it,"heat_source":v})
    gms_profiles=[inspect_gms(p) for p in gms]
    for r in gms_profiles:
        if r["clock_seed"]:
            flags.append({"file":r["file"],"row":"","record":"execseed","severity":"review",
                          "issue":f"random parameter script uses wall-clock seed: {r['execseed']}; exact regeneration is not deterministic from script alone"})
    files=sorted(p for root in ("raw","mip_instances","gms-source") for p in (BASE/root).rglob("*") if p.is_file())
    integrity=[{"file":str(p.relative_to(BASE)),"bytes":p.stat().st_size,"sha256":sha256(p)} for p in files]
    critical=[x for x in flags if x["severity"]=="critical"]; review=[x for x in flags if x["severity"]=="review"]
    direct=[x for x in crosswalk if x["status"]=="PASS"]
    omitted_utility=[x for x in crosswalk if x["status"]=="PASS_OMITTED_UNUSED_UTILITY"]
    generated_no_snapshot=[x for x in crosswalk if x["status"]=="generated_from_upstream_large_scale_generator_no_raw_snapshot"]
    orphan=[x for x in crosswalk if x["status"]=="missing_raw_source"]
    valid_crosswalk=direct+omitted_utility
    write_csv(OUT/"muc-source-profile.csv",muc_profiles)
    write_csv(OUT/"muc-source-records.csv",muc_records)
    write_csv(OUT/"mip-instance-profile.csv",mip_profiles)
    write_csv(OUT/"mip-interval-heat-long.csv",mip_heat)
    write_csv(OUT/"raw-muc-to-mip-crosswalk.csv",crosswalk)
    write_csv(OUT/"gms-source-profile.csv",gms_profiles)
    write_csv(OUT/"source-file-integrity.csv",integrity)
    write_csv(OUT/"data-quality-flags.csv",flags,["file","row","record","severity","issue"])
    summary={"audit_version":VERSION,"muc_files":len(raw),"mip_files":len(mip),"gms_files":len(gms),
             "hashed_files":len(files),"muc_records":len(muc_records),"valid_same_name_muc_mip_crosswalks":len(valid_crosswalk),
             "crosswalks_with_unused_utility_omissions":len(omitted_utility),
             "mip_missing_raw_source":len(orphan),
             "mip_generated_by_upstream_without_raw_snapshot":len(generated_no_snapshot),"mip_cascade_checks":sum(x["cascade_checks"] for x in mip_profiles),
             "mip_cascade_failures":sum(x["cascade_failures"] for x in mip_profiles),
             "mip_structural_errors":sum(x["structural_errors"] for x in mip_profiles),
             "gms_clock_seed_scripts":sum(1 for x in gms_profiles if x["clock_seed"]),
             "critical_flags":len(critical),"review_flags":len(review),"non_destructive":True}
    (OUT/"audit-summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=[
      "# Minimum-matches benchmark archive — independent audit","",
      f"- MUC original instances: {len(raw)}",f"- MNM derived instances: {len(mip)}",
      f"- GAMS source files: {len(gms)}",f"- MUC records parsed: {len(muc_records)}",
      f"- Files hashed: {len(files)}","",
      "## MUC/MNM provenance crosswalk","",
      f"- Valid same-name raw MUC ↔ MNM crosswalks (including omitted unused utilities): {len(valid_crosswalk)}",
      f"- Crosswalks where one or more utilities are omitted from MNM as unused: {len(omitted_utility)}",
      f"- MNM files without same-name raw MUC source snapshots: {len(orphan)+len(generated_no_snapshot)}",
      f"- Of these, large_scale4–6 are explicitly generated by the upstream large-scale generator, but their generated MUC snapshots are not archived: {len(generated_no_snapshot)}",
      f"- Temperature-interval residual checks: {summary['mip_cascade_checks']}",
      f"- Residual recurrence failures: {summary['mip_cascade_failures']}",
      f"- MIP structural errors: {summary['mip_structural_errors']}","",
      "MNM n/m are checked against MUC hot/cold process streams plus the respective utilities. Each interval checks R[t+1] = R[t] + ΣQH[t] − ΣQC[t]. Source interval heats and residuals are not rescaled or rewritten.","",
      "## GAMS source inspection","",
      f"- GAMS source files: {len(gms)}",
      f"- Random parameter scripts with clock-based execseed: {summary['gms_clock_seed_scripts']}",
      "This is static text inspection, not GAMS compilation or solver execution. Reproducing original workflows requires legacy GAMS/Pyomo and commercial solver versions.","",
      "## Provenance and reproducibility cautions","",
      "- Raw MUC: 51 files = 26 Furman–Sahinidis, 10 Chen–Grossmann–Miller, 12 Grossmann-random, 3 large-scale.",
      "- MNM: 54 files = 26 Furman–Sahinidis, 10 Chen–Grossmann–Miller, 12 Grossmann-random, 6 large-scale.",
      "- Three additional MNM large-scale entries (large_scale4.dat, large_scale5.dat, large_scale6.dat) are explicitly created by upstream lib/instance_generation/large_scale_instance_generator.py (80 hot + 80 cold random process streams, DTmin=10, FCp≤15, utility conditions specified in the generator). Their generated MUC snapshots are not archived, so exact input reconstruction is not possible from these files alone. This is a documented source-snapshot gap, not unknown generator lineage. See UPSTREAM-LARGE-SCALE-GENERATOR-PROVENANCE.md.");
      "- Grossmann-random files are synthetic benchmark data, not plant measurements. Wall-clock-based GAMS seeds do not reproduce the archived random data exactly.",
      "- Furman–Sahinidis files are manually digitized from published literature; Chen et al. are literature examples; MNM is derived interval-network representation, not a new stream dataset.",
      "- Units in source MUC .dat files are not explicitly stated in the file format; the audit does not guess units or convert values.","",
      "## Quality flags",f"- Critical flags: {len(critical)}",f"- Review flags: {len(review)}"
    ]
    for x in flags: lines.append(f"- {x['severity'].upper()}: {x['file']} row {x['row']} {x['record']}: {x['issue']}")
    lines += ["","## Disposition","","This collection is suitable for algorithmic MUC/MNM benchmarking after provenance review. It is not refinery historian evidence. Original .dat/.gms files remain unchanged; all parsed profiles are derived convenience outputs only.",""]
    (OUT/"QA-REPORT.md").write_text("\n".join(lines),encoding="utf-8")
    print(f"min-matches audit: {len(raw)} MUC; {len(mip)} MNM; {len(gms)} GMS")
    print(f"crosswalk={len(direct)}; orphan={len(orphan)}; cascades={summary['mip_cascade_checks']}; fails={summary['mip_cascade_failures']}; critical={len(critical)}; review={len(review)}")
if __name__=="__main__": main()
