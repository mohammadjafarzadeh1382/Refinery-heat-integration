#!/usr/bin/env python3
"""Profile immutable OpenHENS source cases and create reproducible derived views."""
from __future__ import annotations
import csv, hashlib, json, math
from collections import Counter
from pathlib import Path

BASE=Path(__file__).resolve().parent
RAW=BASE/"raw"
OUT=BASE/"processed"
MANIFEST=BASE/"case-manifest.csv"

def read_manifest():
    with MANIFEST.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def finite(value, label):
    x=float(value)
    if not math.isfinite(x): raise ValueError(f"{label} is not finite")
    return x

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    manifest=read_manifest()
    csv_names={r["filename"] for r in manifest}
    raw_csv_names={p.name for p in RAW.glob("*.csv")}
    if csv_names!=raw_csv_names:
        raise AssertionError(f"manifest/raw CSV mismatch; missing={sorted(csv_names-raw_csv_names)} extra={sorted(raw_csv_names-csv_names)}")

    canonical=[]
    profiles=[]
    flags=[]
    integrity=[]
    for p in sorted(RAW.iterdir()):
        if p.is_file():
            integrity.append({"filename":p.name,"bytes":p.stat().st_size,"sha256":sha256(p)})
    for m in manifest:
        name=m["filename"]; delim=";" if m["delimiter"]=="semicolon" else ","
        hot=cold=utilities=other=extra_rows=0
        qhot=qcold=0.0
        temps=[]
        seen=set()
        with (RAW/name).open(encoding="utf-8-sig",newline="") as f:
            reader=csv.reader(f,delimiter=delim)
            for row_no,row in enumerate(reader,start=1):
                if len(row)<4: continue
                designation=row[3].strip()
                if designation not in ("Hot","Cold"):
                    if "Utility" in designation: utilities+=1
                    elif designation: other+=1
                    continue
                if len(row)<9:
                    flags.append({"file":name,"row":row_no,"stream":row[0] if row else "",
                                  "severity":"critical","issue":"process stream row has fewer than 9 columns"})
                    continue
                try:
                    tin=finite(row[4],f"{name}:{row_no}:T_in")
                    tout=finite(row[5],f"{name}:{row_no}:T_out")
                    fcp=finite(row[6],f"{name}:{row_no}:FCP")
                    htc=finite(row[7],f"{name}:{row_no}:HTC")
                    cost=finite(row[8],f"{name}:{row_no}:cost")
                except Exception as e:
                    flags.append({"file":name,"row":row_no,"stream":row[0],"severity":"critical","issue":str(e)})
                    continue
                key=(designation,row[0].strip(),row[1].strip(),row[2].strip())
                if key in seen:
                    flags.append({"file":name,"row":row_no,"stream":row[0],"severity":"review","issue":"duplicate composite stream key (designation, number, subsystem, description)"})
                seen.add(key)
                if tin<=0 or tout<=0:
                    flags.append({"file":name,"row":row_no,"stream":row[0],"severity":"critical","issue":"non-positive absolute temperature in K"})
                if fcp<0 or htc<=0:
                    flags.append({"file":name,"row":row_no,"stream":row[0],"severity":"critical","issue":"negative FCP or non-positive HTC"})
                if fcp==0:
                    flags.append({"file":name,"row":row_no,"stream":row[0],"severity":"review","issue":"zero process-stream FCP; confirm phase-change/isothermal treatment"})
                if designation=="Hot" and tin<tout:
                    flags.append({"file":name,"row":row_no,"stream":row[0],"severity":"critical","issue":"hot stream target exceeds supply temperature"})
                if designation=="Cold" and tin>tout:
                    flags.append({"file":name,"row":row_no,"stream":row[0],"severity":"critical","issue":"cold stream target below supply temperature"})
                q=fcp*abs(tout-tin)
                if designation=="Hot": hot+=1; qhot+=q
                else: cold+=1; qcold+=q
                temps.extend([tin,tout])
                extras=[x.strip() for x in row[9:]]
                if any(extras): extra_rows+=1
                canonical.append({
                    "case_file":name,"source_row":row_no,"stream_number":row[0].strip(),
                    "subsystem":row[1].strip(),"description":row[2].strip(),"designation":designation,
                    "T_in_K":tin,"T_out_K":tout,"FCP_kW_K":fcp,"HTC_kW_m2_K":htc,
                    "stream_cost_USD_kW_year":cost,"Q_derived_kW":q,
                    "extra_source_columns_json":json.dumps(extras,ensure_ascii=False)
                })
        exp=int(m["stream_count"]); eh=int(m["hot_streams"]); ec=int(m["cold_streams"])
        if hot!=eh or cold!=ec or hot+cold!=exp:
            flags.append({"file":name,"row":"","stream":"","severity":"critical",
                          "issue":f"manifest count mismatch: actual {hot+cold} ({hot} hot/{cold} cold), expected {exp} ({eh}/{ec})"})
        profiles.append({
            "filename":name,"stream_count":hot+cold,"hot_streams":hot,"cold_streams":cold,
            "utility_rows":utilities,"other_nonstream_rows":other,"rows_with_nonempty_extra_columns":extra_rows,
            "Q_hot_process_streams_derived_kW":round(qhot,6),
            "Q_cold_process_streams_derived_kW":round(qcold,6),
            "cold_minus_hot_process_duty_kW":round(qcold-qhot,6),
            "min_temperature_K":round(min(temps),6) if temps else "",
            "max_temperature_K":round(max(temps),6) if temps else "",
            "delimiter":m["delimiter"]
        })
    if len(canonical)!=sum(int(m["stream_count"]) for m in manifest):
        raise AssertionError("Total process stream count differs from case manifest")
    if len(manifest)!=18 or len(canonical)!=213:
        raise AssertionError(f"Expected 18 CSV cases and 213 process streams; got {len(manifest)} and {len(canonical)}")
    if any(x["severity"]=="critical" for x in flags):
        # Keep archive QA non-destructive; structural failures are visible in report/CI summary.
        critical=sum(x["severity"]=="critical" for x in flags)
    else:
        critical=0

    def write_csv(path,rows,fields):
        with path.open("w",encoding="utf-8-sig",newline="") as f:
            w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    write_csv(OUT/"canonical-process-streams.csv",canonical,list(canonical[0]))
    write_csv(OUT/"case-profile.csv",profiles,list(profiles[0]))
    write_csv(OUT/"file-integrity.csv",integrity,["filename","bytes","sha256"])
    write_csv(OUT/"qa-flags.csv",flags,["file","row","stream","severity","issue"])
    summary={
        "upstream_repository":"https://github.com/waikato-ahuora-smart-energy-systems/OpenHENS",
        "upstream_revision":"5081babe185e2b9c415970de7d269849ac02300b",
        "case_csv_count":len(manifest),"process_stream_count":len(canonical),
        "hot_stream_count":sum(x["hot_streams"] for x in profiles),
        "cold_stream_count":sum(x["cold_streams"] for x in profiles),
        "raw_file_count":len(integrity),"raw_bytes":sum(x["bytes"] for x in integrity),
        "qa_flag_count":len(flags),"critical_flag_count":critical,
        "delimiter_counts":dict(Counter(m["delimiter"] for m in manifest)),
        "classification":"mixed-sector academic/industrial HEN benchmark archive; not refinery-only",
        "data_use_boundary":"Original CSV/XLSX files are immutable inputs. MIT software licence does not automatically grant separate rights to underlying third-party literature datasets."
    }
    (OUT/"profile-summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=[
        "# OpenHENS archive — independent profile and QA","",
        f"- Source revision: 5081babe185e2b9c415970de7d269849ac02300b",
        f"- CSV case files: {len(manifest)}",
        f"- Process streams: {len(canonical)} ({summary['hot_stream_count']} hot / {summary['cold_stream_count']} cold)",
        f"- Raw files including practice workbook: {len(integrity)}",
        f"- Raw bytes: {summary['raw_bytes']:,}",
        f"- Delimiters: {summary['delimiter_counts']}",
        f"- QA flags: {len(flags)} ({critical} critical)",
        "",
        "## Parsing and preservation",
        "",
        "- Raw source CSVs and the XLSX practice workbook are not modified.",
        "- CSV delimiter is read from case-manifest.csv; the first three rows are metadata/header/unit rows.",
        "- Only rows whose Designation is Hot or Cold enter canonical-process-streams.csv.",
        "- Utility rows and appended exchanger/result sections remain in raw files and are counted separately.",
        "- Temperatures remain in K, FCP in kW/K, HTC in kW/(m²·K), and stream cost in the source-labelled USD/(kW·year).",
        "- Q_derived_kW = FCP × |T_out − T_in| is a derived screening value, not a publisher-reported duty.",
        "",
        "## Case-level screening",
        "",
        "| Case file | Streams | Hot | Cold | Utility rows | Q hot (kW) | Q cold (kW) |",
        "|---|---:|---:|---:|---:|---:|---:|"
    ]
    for x in profiles:
        lines.append(f"| {x['filename']} | {x['stream_count']} | {x['hot_streams']} | {x['cold_streams']} | {x['utility_rows']} | {x['Q_hot_process_streams_derived_kW']} | {x['Q_cold_process_streams_derived_kW']} |")
    lines += ["","## QA flags",""]
    if flags:
        for x in flags[:100]:
            lines.append(f"- {x['severity'].upper()}: {x['file']} row {x['row']} stream {x['stream']}: {x['issue']}")
    else:
        lines.append("No structural or simple physical-direction flags were detected in the process-stream rows.")
    lines += [
        "",
        "## Scientific and licensing boundary",
        "",
        "OpenHENS is a mixed-sector algorithmic benchmark archive. Some cases are generic process networks and at least one is a spray-dryer/food-process case; do not describe the 213 records as 213 refinery streams or as 18 independent refineries. The upstream MIT licence is the software repository licence and does not automatically relicense third-party benchmark data reproduced from the cited papers. Cite the original source for each case and review its separate reuse terms before redistribution.",
        "",
        "The derived canonical CSV is a convenience view. Original raw files remain the authoritative immutable source."
    ]
    (OUT/"QA-REPORT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"OpenHENS QA completed: {len(manifest)} cases, {len(canonical)} streams, {len(flags)} flags")
    if critical:
        print(f"WARNING: {critical} critical source/physical flags; see processed/qa-flags.csv")
if __name__=="__main__": main()
