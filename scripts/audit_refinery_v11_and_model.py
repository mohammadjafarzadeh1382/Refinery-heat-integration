#!/usr/bin/env python3
"""Static profile of refinery decarbonization data v11 and its model archive."""
from __future__ import annotations
import csv, json, hashlib, statistics, re, zipfile, difflib
from io import BytesIO
from pypdf import PdfReader
from collections import Counter
from pathlib import Path
from openpyxl import load_workbook

ROOT=Path("datasets/open-data-2022-plus")
V11=ROOT/"raw/18142145"
V3=ROOT/"raw/14059681"
CODE=ROOT/"raw/18142127/refinery cost.zip"
OUT_DATA=ROOT/"validation/18142145"
OUT_CODE=ROOT/"validation/18142127"

def clean(v):
    if v is None:return ""
    if isinstance(v,(str,int,float,bool)):return v
    return str(v)

def nonempty(v):
    return v is not None and str(v).strip()!=""

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
    return h.hexdigest()

def xlsx_profile(path:Path):
    wb=load_workbook(path,read_only=True,data_only=True)
    wbf=load_workbook(path,read_only=True,data_only=False)
    profiles=[]; exports=[]
    for ws in wb.worksheets:
        rows=list(ws.iter_rows(values_only=True))
        nonempty_rows=[i for i,r in enumerate(rows) if any(nonempty(v) for v in r)]
        candidates=[]
        for i in nonempty_rows[:30]:
            vals=[v for v in rows[i] if nonempty(v)]
            strings=sum(1 for v in vals if isinstance(v,str))
            if len(vals)>=3 and strings>=3 and strings/len(vals)>=0.5:
                candidates.append({"row":i+1,"nonempty":len(vals),"string_cells":strings,"preview":[clean(v) for v in rows[i][:20]]})
        header_idx=max((x["row"]-1 for x in candidates),key=lambda i:sum(nonempty(v) for v in rows[i]),default=(nonempty_rows[0] if nonempty_rows else None))
        if header_idx is None:
            profiles.append({"sheet":ws.title,"data_rows":0,"max_row":ws.max_row,"max_column":ws.max_column,"header_candidates":candidates})
            continue
        header=rows[header_idx]
        last=max((j for j,v in enumerate(header) if nonempty(v)),default=-1)
        unit_idx=None
        if header_idx+1<len(rows):
            unit_values=[str(v).strip() for v in rows[header_idx+1] if nonempty(v)]
            known={"°C","℃","K","bar","kPa","MPa","Pa","%","W","kW","kg/s","kg/h","kg·h-1","kg·m-3","m3/h","L/min","rpm","s","min","m/s","m","mm","Mt","MtCO2","tCO2","US$/tCO2","billion US$","million US$","year"}
            hits=sum(1 for v in unit_values if v in known)
            if len(unit_values)>=4 and hits>=3 and hits/len(unit_values)>=0.5:unit_idx=header_idx+1
        data_start=unit_idx+1 if unit_idx is not None else header_idx+1
        headers=[]
        seen=Counter()
        for j in range(last+1):
            h=str(header[j]).strip() if j<len(header) and nonempty(header[j]) else f"column_{j+1}"
            seen[h]+=1;headers.append(h if seen[h]==1 else f"{h}_{seen[h]}")
        units=[str(rows[unit_idx][j]).strip() if unit_idx is not None and j<len(rows[unit_idx]) and nonempty(rows[unit_idx][j]) else "" for j in range(last+1)]
        data=[r for r in rows[data_start:] if any(nonempty(v) for v in r[:last+1])]
        stats=[]
        for j,h in enumerate(headers):
            vals=[r[j] for r in data if j<len(r) and r[j] is not None]
            nums=[float(v) for v in vals if isinstance(v,(int,float)) and not isinstance(v,bool)]
            markers=dict(Counter(str(v) for v in vals if isinstance(v,str) and not re.fullmatch(r"[-+]?\d*\.?\d+",v.strip())))
            item={"column":h,"unit":units[j],"nonempty_count":len(vals),"numeric_count":len(nums),"nonnumeric_markers":markers}
            if nums:item.update({"min":min(nums),"max":max(nums),"mean":statistics.fmean(nums)})
            distinct={str(v) for v in vals}
            if 1<len(distinct)<=30 and not nums:item["category_counts"]=dict(Counter(str(v) for v in vals))
            stats.append(item)
        keys=[tuple(clean(v) for v in r[:last+1]) for r in data]
        duplicates=len(keys)-len(set(keys))
        wsf=wbf[ws.title]
        formulas=sum(1 for row in wsf.iter_rows() for c in row if isinstance(c.value,str) and c.value.startswith("="))
        footnotes=[]
        for ri,r in enumerate(rows[data_start:],start=data_start+1):
            for j in range(last+1,len(r)):
                if nonempty(r[j]):footnotes.append({"row":ri,"column":j+1,"value":str(r[j])})
        out=OUT_DATA/(re.sub(r"[^A-Za-z0-9_-]+","_",path.stem+"_"+ws.title)+".csv")
        with out.open("w",newline="",encoding="utf-8-sig") as f:
            writer=csv.writer(f);writer.writerow(["source_row_1based"]+headers)
            if unit_idx is not None:writer.writerow(["UNITS"]+units)
            for ri,r in enumerate(rows[data_start:],start=data_start+1):
                if any(nonempty(v) for v in r[:last+1]):writer.writerow([ri]+[clean(r[j]) if j<len(r) else "" for j in range(last+1)])
        exports.append({"sheet":ws.title,"csv":out.name,"data_rows":len(data)})
        profiles.append({"sheet":ws.title,"max_row":ws.max_row,"max_column":ws.max_column,"nonempty_rows":len(nonempty_rows),"header_row_1based":header_idx+1,"unit_row_1based":unit_idx+1 if unit_idx is not None else None,"data_rows":len(data),"effective_columns":sum(1 for j in range(last+1) if any(j<len(r) and nonempty(r[j]) for r in rows)),"headers":headers,"units":units,"duplicate_full_rows":duplicates,"formula_cells":formulas,"columns":stats,"header_candidates":candidates,"footnotes":footnotes,"preview":[[clean(v) for v in r[:min(last+1,20)]] for r in rows[:8]]})
    wb.close();wbf.close()
    return profiles,exports

def csv_profile(path:Path):
    text=path.read_text(encoding="utf-8-sig",errors="replace")
    try:dialect=csv.Sniffer().sniff(text[:4096],delimiters=",;\t")
    except csv.Error:dialect=csv.excel
    with path.open(newline="",encoding="utf-8-sig",errors="replace") as f:rows=list(csv.reader(f,dialect))
    nonempty_rows=[r for r in rows if any(nonempty(v) for v in r)]
    header=nonempty_rows[0] if nonempty_rows else []
    data=nonempty_rows[1:] if len(nonempty_rows)>1 else []
    cols=[]
    for j,h in enumerate(header):
        vals=[r[j] for r in data if j<len(r) and r[j]!=""]
        nums=[]
        for v in vals:
            try:nums.append(float(v))
            except ValueError:pass
        cols.append({"column":h,"nonempty_count":len(vals),"numeric_count":len(nums),"min":min(nums) if nums else None,"max":max(nums) if nums else None,"mean":statistics.fmean(nums) if nums else None})
    return {"file":path.name,"bytes":path.stat().st_size,"delimiter":dialect.delimiter,"rows":len(data),"columns":len(header),"headers":header,"duplicate_full_rows":len(data)-len({tuple(r) for r in data}),"column_stats":cols,"preview":nonempty_rows[:5]}

def compare_v3_v11():
    records=[]
    for new in sorted(V11.iterdir()):
        old=V3/new.name
        if not new.is_file():continue
        row={"v11_file":new.name,"v11_bytes":new.stat().st_size,"v11_sha256":sha256(new)}
        if not old.exists():
            row.update({"v3_match":"not_present","v3_bytes":"","v3_sha256":"","comparison":"new_file_in_v11"})
        else:
            row.update({"v3_match":"same_filename","v3_bytes":old.stat().st_size,"v3_sha256":sha256(old),"comparison":"same_filename_different_or_same_content"})
            if new.suffix.lower()==".xlsx" and old.suffix.lower()==".xlsx":
                a=load_workbook(old,read_only=True,data_only=True);b=load_workbook(new,read_only=True,data_only=True)
                diffs=[]
                for name in sorted(set(a.sheetnames)|set(b.sheetnames)):
                    if name not in a.sheetnames or name not in b.sheetnames:
                        diffs.append({"sheet":name,"status":"sheet_added_or_removed"});continue
                    ar=list(a[name].iter_rows(values_only=True));br=list(b[name].iter_rows(values_only=True))
                    ar_nonempty=[r for r in ar if any(nonempty(v) for v in r)]
                    br_nonempty=[r for r in br if any(nonempty(v) for v in r)]
                    changed=0
                    for ri in range(max(len(ar_nonempty),len(br_nonempty))):
                        ra=ar_nonempty[ri] if ri<len(ar_nonempty) else ()
                        rb=br_nonempty[ri] if ri<len(br_nonempty) else ()
                        for ci in range(max(len(ra),len(rb))):
                            va=ra[ci] if ci<len(ra) else None;vb=rb[ci] if ci<len(rb) else None
                            if va!=vb:changed+=1
                    diffs.append({"sheet":name,"v3_nonempty_rows":len(ar_nonempty),"v11_nonempty_rows":len(br_nonempty),"changed_nonempty_cells":changed})
                a.close();b.close()
                row["cell_diff_summary"]=json.dumps(diffs,ensure_ascii=False)
                row["comparison"]="xlsx_cell_level_compared"
            else:
                row["comparison"]="content_hash_compared"
            row["identical_sha256"]=row["v11_sha256"]==row["v3_sha256"]
        records.append(row)
    with (OUT_DATA/"RELATED-DEPOSIT-COMPARISON.csv").open("w",newline="",encoding="utf-8-sig") as f:
        fields=list(records[0].keys()) if records else []
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(records)
    return records

def inventory_code():
    OUT_CODE.mkdir(parents=True,exist_ok=True)
    items=[];readmes=[];source_files=[];readme_pdf_pages=0;readme_pdf_text_chars=0
    source_dir=OUT_CODE/"source"
    source_dir.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(CODE) as z:
        for info in z.infolist():
            if info.is_dir():continue
            name=info.filename
            ext=Path(name).suffix.lower()
            item={"path":name,"bytes_compressed":info.compress_size,"bytes_uncompressed":info.file_size,"extension":ext,"crc32":f"{info.CRC:08x}"}
            items.append(item)
            base=Path(name).name
            if base.lower()=="readme.pdf" and info.file_size<=2000000:
                data=z.read(info)
                (OUT_CODE/"README.pdf").write_bytes(data)
                try:
                    reader=PdfReader(BytesIO(data))
                    pages=[page.extract_text() or "" for page in reader.pages]
                    readme_pdf_pages=len(pages);readme_pdf_text_chars=sum(len(x) for x in pages)
                    readmes.append("## README.pdf\n\n"+"\n\n".join(pages)[:50000])
                except Exception as exc:
                    readmes.append(f"## README.pdf\n\nPDF text extraction failed: {exc}")
            elif base.lower() in {"readme","readme.md","readme.txt","requirements.txt","environment.yml","pyproject.toml","package.json","license","license.txt"} and info.file_size<=200000:
                try:readmes.append(f"## {name}\n\n"+z.read(info).decode("utf-8",errors="replace")[:20000])
                except Exception:pass
            if Path(name).suffix.lower() in {".r",".m",".rhistory"}:
                target=source_dir/re.sub(r"[^A-Za-z0-9_.-]+","_",base)
                target.write_bytes(z.read(info))
                source_files.append({"archive_path":name,"extracted_path":str(target.relative_to(OUT_CODE)),"bytes":info.file_size})
    with (OUT_CODE/"archive-inventory.csv").open("w",newline="",encoding="utf-8-sig") as f:
        writer=csv.DictWriter(f,fieldnames=list(items[0].keys()) if items else ["path","bytes_compressed","bytes_uncompressed","extension","crc32"])
        writer.writeheader();writer.writerows(items)
    ext_counts=dict(Counter(x["extension"] or "[no extension]" for x in items))
    summary={"archive":CODE.name,"bytes":CODE.stat().st_size,"sha256":sha256(CODE),"file_count":len(items),"uncompressed_total_bytes":sum(x["bytes_uncompressed"] for x in items),"extension_counts":ext_counts,"largest_files":sorted(items,key=lambda x:x["bytes_uncompressed"],reverse=True)[:30],"executable_or_script_extensions":[x for x in items if x["extension"] in {".exe",".dll",".so",".bat",".ps1",".sh",".py",".ipynb",".r",".m"}],"readme_or_dependency_files":[x["path"] for x in items if Path(x["path"]).name.lower() in {"readme","readme.md","readme.txt","readme.pdf","requirements.txt","environment.yml","pyproject.toml","package.json","license","license.txt"}],"extracted_source_files":source_files,"readme_pdf_pages":readme_pdf_pages,"readme_pdf_text_chars":readme_pdf_text_chars}
    (OUT_CODE/"archive-summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (OUT_CODE/"README-AND-CONFIG-EXCERPTS.md").write_text("\n\n".join(readmes) if readmes else "No README or common dependency manifest was found in the archive inventory.\n",encoding="utf-8")
    return summary


def static_code_audit():
    """Inspect extracted R/MATLAB source text without executing it."""
    source_dir=OUT_CODE/"source"
    inventory_path=OUT_CODE/"archive-inventory.csv"
    with inventory_path.open(newline="",encoding="utf-8-sig") as f:
        inventory=list(csv.DictReader(f))
    archive_names={Path(x["path"].replace("\\","/")).name.casefold() for x in inventory}
    source_paths=sorted(p for p in source_dir.iterdir() if p.is_file() and p.suffix.lower() in {".r",".m"})
    records=[]
    produced=set()
    for path in source_paths:
        text=path.read_text(encoding="utf-8",errors="replace")
        reads=[]
        for m in re.finditer(r"read\.csv\s*\(\s*['\"]([^'\"]+)['\"]",text,re.I):
            raw=m.group(1)
            reads.append({"path":raw,"basename":raw.replace("\\","/").rsplit("/",1)[-1],
                          "line":text.count("\n",0,m.start())+1})
        writes=[]
        for m in re.finditer(r"write\.csv\s*\([^,]+,\s*['\"]([^'\"]+)['\"]",text,re.I):
            raw=m.group(1)
            base=raw.replace("\\","/").rsplit("/",1)[-1]
            writes.append({"path":raw,"basename":base,"line":text.count("\n",0,m.start())+1})
            produced.add(base.casefold())
        packages=sorted(set(x.strip() for x in re.findall(r"(?:library|require)\s*\(\s*['\"]?([A-Za-z0-9._]+)",text,re.I)))
        random_names=["rtriangle","sample","runif","rnorm","rbinom","rgamma","makeCluster","parLapply"]
        random_counts={name:len(re.findall(r"\b"+name+r"\s*\(",text,re.I)) for name in random_names}
        records.append({
            "file":path.name,"extension":path.suffix.lower(),"lines":len(text.splitlines()),
            "absolute_drive_path_occurrences":len(re.findall(r"\b[A-Za-z]:[\\/]",text)),
            "packages":packages,"set_seed_calls":len(re.findall(r"\bset\.seed\s*\(",text,re.I)),
            "random_and_parallel_calls":random_counts,"read_csv":reads,"write_csv":writes
        })
    unresolved=[]
    for rec in records:
        for ref in rec["read_csv"]:
            name=ref["basename"]
            if name.casefold() not in archive_names and name.casefold() not in produced:
                suggestions=difflib.get_close_matches(name,[Path(x["path"]).name for x in inventory],n=3,cutoff=0.45)
                unresolved.append({"source_file":rec["file"],"line":ref["line"],"referenced_path":ref["path"],
                                   "basename":name,"archive_or_script_output_match":False,"similar_archive_names":suggestions})
    packages=sorted({p for rec in records for p in rec["packages"]})
    stochastic=[rec for rec in records if any(rec["random_and_parallel_calls"].get(k,0)>0 for k in ["rtriangle","sample","runif","rnorm","rbinom","rgamma"])]
    summary={
        "execution_performed":False,"source_file_count":len(records),
        "r_script_count":sum(1 for x in records if x["extension"]==".r"),
        "matlab_script_count":sum(1 for x in records if x["extension"]==".m"),
        "absolute_drive_path_occurrences":sum(x["absolute_drive_path_occurrences"] for x in records),
        "packages":packages,"scripts_with_stochastic_calls":len(stochastic),
        "stochastic_scripts_without_set_seed":[x["file"] for x in stochastic if x["set_seed_calls"]==0],
        "unresolved_read_references":unresolved,"scripts":records
    }
    (OUT_CODE/"static-code-audit.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=[
        "# Static code audit — refinery decarbonization model archive","",
        "**Scope:** text-only inspection of extracted R/MATLAB source. No source code, macros, binaries or archived workspace was executed.","",
        f"- Source files reviewed: {summary['source_file_count']} ({summary['r_script_count']} R, {summary['matlab_script_count']} MATLAB).",
        f"- Absolute Windows drive-path occurrences: {summary['absolute_drive_path_occurrences']}.",
        "- Packages referenced by library()/require(): "+(", ".join(packages) if packages else "none detected")+".",
        f"- Stochastic scripts detected: {len(stochastic)}; scripts without set.seed(): {len(summary['stochastic_scripts_without_set_seed'])}.",
        f"- Read-path references not found by exact basename in the ZIP inventory or any extracted write.csv() output: {len(unresolved)}.","",
        "## Unresolved read paths","",
        "| Source file | Line | Referenced file | Similar archived filename(s) |",
        "|---|---:|---|---|"
    ]
    for item in unresolved:
        lines.append(f"| {item['source_file']} | {item['line']} | {item['basename']} | {', '.join(item['similar_archive_names']) or 'None'} |")
    lines += ["","Absence from the archive and extracted producer calls does not prove that a file was never generated; it means the supplied archive does not provide a reproducible provenance chain for that input.","",
              "## Per-script static metrics","","| Source file | Lines | Absolute paths | set.seed() | Random/parallel calls |",
              "|---|---:|---:|---:|---|"]
    for rec in records:
        calls=", ".join(f"{k}={v}" for k,v in rec["random_and_parallel_calls"].items() if v)
        lines.append(f"| {rec['file']} | {rec['lines']} | {rec['absolute_drive_path_occurrences']} | {rec['set_seed_calls']} | {calls or '—'} |")
    lines += ["","## Reproducibility disposition","","Resolve the file-path mismatches, identify missing intermediate inputs, replace absolute workstation paths in a separate reproduction copy, pin package versions and add a documented RNG seed policy before attempting execution. See MODEL-CODE-REVIEW.md for the scientific interpretation and safe next steps."]
    (OUT_CODE/"STATIC-CODE-AUDIT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    return {k:v for k,v in summary.items() if k not in {"scripts","unresolved_read_references"}} | {"unresolved_read_reference_count":len(unresolved)}


def build_refinery_crosswalk():
    """Join process-unit emissions and Figure 4a by the explicit refinery ID."""
    process_path=OUT_DATA/"The_plant-level__process_unit-based_carbon_emission_data_for_global_refineries_Sheet1.csv"
    figure_path=OUT_DATA/"Figure_4_Figure_4a.csv"
    with process_path.open(newline="",encoding="utf-8-sig") as f:
        process=list(csv.DictReader(f))
    with figure_path.open(newline="",encoding="utf-8-sig") as f:
        figure=list(csv.DictReader(f))
    process=[r for r in process if r.get("Refinery number","").strip().isdigit()]
    figure=[r for r in figure if r.get("Refinery number","").strip().isdigit()]
    process_by_id={r["Refinery number"].strip():r for r in process}
    figure_by_id={r["Refinery number"].strip():r for r in figure}
    if len(process)!=1062 or len(figure)!=1062 or len(process_by_id)!=1062 or len(figure_by_id)!=1062:
        raise SystemExit(f"Expected 1,062 unique refinery IDs in both tables; got process={len(process_by_id)} rows={len(process)}, Figure4a={len(figure_by_id)} rows={len(figure)}")
    if set(process_by_id)!=set(figure_by_id):
        missing_figure=sorted(set(process_by_id)-set(figure_by_id))
        missing_process=sorted(set(figure_by_id)-set(process_by_id))
        raise SystemExit(f"Refinery ID crosswalk mismatch; missing Figure4a={missing_figure[:10]}, missing process={missing_process[:10]}")
    config_map={
        "Deep coking (FCC)":"Deep (FCC)",
        "Deep cracking (FCC)":"Deep (FCC)",
        "Deep coking (FCC&GO-HC)":"Deep (FCC&GO-HC)",
        "Deep cracking (FCC&GO-HC)":"Deep (FCC&GO-HC)",
        "Hydroskimming":"Hydroskimming",
        "Mediumn (FCC&GO-HC)":"Medium (FCC&GO-HC)",
        "Medium (FCC)":"Medium (FCC)",
        "Deep coking (GO-HC)":"Deep (GO-HC)",
        "Deep cracking (GO-HC)":"Deep (GO-HC)",
        "Medium (GO-HC)":"Medium (GO-HC)"
    }
    fields=[
        "refinery_number","process_source_row","figure4a_source_row","country_figure4a","region_process_emissions",
        "process_unit_configuration_raw","figure4a_configuration","configuration_crosswalk_status",
        "cumulative_co2_emissions_mt_figure4a","furnace_boiler_co2_kg_per_bbl","smr_co2_kg_per_bbl",
        "fcc_co2_kg_per_bbl","h2_produced_kg_per_bbl","coke_produced_kg_per_bbl","rfg_co2_kg_per_bbl"
    ]
    rows=[];counts=Counter()
    for rid in sorted(process_by_id,key=lambda x:int(x)):
        p=process_by_id[rid];g=figure_by_id[rid]
        raw=p["Configuration Type"].strip();fig=g["Configuration"].strip()
        if config_map.get(raw)!=fig:
            raise SystemExit(f"Configuration crosswalk mismatch for refinery {rid}: {raw} -> {config_map.get(raw)}, Figure4a={fig}")
        status="EXACT_LABEL_MATCH" if raw==fig else "MATCHED_AFTER_CONFIGURATION_AGGREGATION"
        counts[(raw,fig,status)]+=1
        rows.append({
            "refinery_number":rid,"process_source_row":p["source_row_1based"],
            "figure4a_source_row":g["source_row_1based"],"country_figure4a":g["Country"],
            "region_process_emissions":p["Region"],"process_unit_configuration_raw":raw,
            "figure4a_configuration":fig,"configuration_crosswalk_status":status,
            "cumulative_co2_emissions_mt_figure4a":g["Cumulative CO2 emissions (Mt)"],
            "furnace_boiler_co2_kg_per_bbl":p["CO2 emissions from furnace and boilers (kg/bbl)"],
            "smr_co2_kg_per_bbl":p["CO2 emissions from SMR (kg/bbl)"],
            "fcc_co2_kg_per_bbl":p["CO2 emissions from FCC (kg/bbl)"],
            "h2_produced_kg_per_bbl":p["H2 produced by SMR (kg/bbl)"],
            "coke_produced_kg_per_bbl":p["Coke produced by FCC (kg/bbl)"],
            "rfg_co2_kg_per_bbl":p["CO2 emissions from refinery fuel gas (RFG) (kg/bbl)"]
        })
    with (OUT_DATA/"REFINERY-ID-CROSSWALK.csv").open("w",newline="",encoding="utf-8-sig") as f:
        writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(rows)
    with (OUT_DATA/"CONFIGURATION-CROSSWALK.csv").open("w",newline="",encoding="utf-8-sig") as f:
        writer=csv.writer(f);writer.writerow(["process_unit_configuration_raw","figure4a_configuration","refinery_count","mapping_status"])
        for (raw,fig,status),count in sorted(counts.items()):
            writer.writerow([raw,fig,count,status])
    return {"process_rows":len(process),"figure4a_rows":len(figure),"matched_unique_refinery_ids":len(rows),
            "unmatched_ids":0,"configuration_mapping_rows":len(counts),
            "configuration_mappings":[{"process_label":raw,"figure4a_label":fig,"refinery_count":count,"status":status}
                                      for (raw,fig,status),count in sorted(counts.items())]}

def main():
    OUT_DATA.mkdir(parents=True,exist_ok=True);OUT_CODE.mkdir(parents=True,exist_ok=True)
    xlsx_files=sorted(V11.glob("*.xlsx"));csv_files=sorted(V11.glob("*.csv"))
    if len(xlsx_files)!=7 or len(csv_files)!=2:raise SystemExit(f"Expected 7 XLSX and 2 CSV files; found {len(xlsx_files)} XLSX and {len(csv_files)} CSV")
    xlsx_results={};exports=[]
    for path in xlsx_files:
        profiles,outs=xlsx_profile(path);xlsx_results[path.name]=profiles;exports.extend([{"file":path.name,**x} for x in outs])
    csv_results=[csv_profile(p) for p in csv_files]
    comparisons=compare_v3_v11()
    code_summary=inventory_code()
    static_code_summary=static_code_audit()
    crosswalk_summary=build_refinery_crosswalk()
    summary={"status":"PROFILED_WITH_VERSION_LINEAGE_FLAGS","data_record":"18142145","data_version_label":"v11","data_concept_doi":"10.5281/zenodo.11200961","related_2024_deposit":"14059681","related_2024_concept_doi":"10.5281/zenodo.11200961","model_code_record":"18142127","model_code_concept_doi":"10.5281/zenodo.11200961","landing_page_related_identifier":"10.5281/zenodo.11200978","xlsx_file_count":len(xlsx_files),"csv_file_count":len(csv_files),"workbooks":xlsx_results,"csv_profiles":csv_results,"sheet_exports":exports,"related_deposit_comparison":comparisons,"model_code_inventory":code_summary,"model_code_static_audit":static_code_summary,"refinery_id_crosswalk":crosswalk_summary,"raw_files_modified":False,"scientific_boundary":"Plant-level and process-unit-level refinery decarbonization data and mitigation-cost model; not exchanger-level stream or historian data."}
    (OUT_DATA/"workbook-profile.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=["# Refinery decarbonization v11 — data workbook profile","",
           "- Data record: Zenodo 18142145, version label v11, concept DOI 10.5281/zenodo.11200961.",
           "- Historical version: record 14059681 (v3), sharing concept DOI 10.5281/zenodo.11200961 with v11; compare as versions in the same Zenodo concept record.",
           "- Associated model-code record: 18142127, concept DOI 10.5281/zenodo.11200961.",
           "- Landing-page related-work/identifier metadata also displays 10.5281/zenodo.11200978; this is distinct from the API conceptdoi field.",
           f"- Files: {len(xlsx_files)} XLSX and {len(csv_files)} CSV; raw files unchanged.",
           "- The workbook sheets are exported with source row numbers. Candidate headers and units are profiled; verify semantic column definitions against the article before using them.",
           "",
           "## Workbook inventory",""]
    for name,profiles in xlsx_results.items():
        lines.append(f"### {name}")
        for p in profiles:
            lines.append(f"- Sheet {p['sheet']}: {p['data_rows']} candidate data rows; {p['effective_columns']} effective columns; {p['duplicate_full_rows']} duplicate full rows; header row {p['header_row_1based']}; units row {p['unit_row_1based']}.")
            if p.get("headers"):lines.append("  - Candidate columns: "+", ".join(p["headers"]))
            if p.get("footnotes"):lines.append(f"  - Non-table footnote cells: {len(p['footnotes'])}")
        lines.append("")
    lines += ["","## Refinery ID and configuration crosswalk","",f"- Process-unit emissions rows: {crosswalk_summary['process_rows']}; Figure 4a rows: {crosswalk_summary['figure4a_rows']}; matched unique refinery IDs: {crosswalk_summary['matched_unique_refinery_ids']}.","- See REFINERY-ID-CROSSWALK.csv and CONFIGURATION-CROSSWALK.csv for the ID-based join and detailed-to-aggregated configuration mapping.",""]
    lines.append("## Uncertainty CSVs")
    for p in csv_results:lines.append(f"- {p['file']}: {p['rows']} rows × {p['columns']} columns; duplicate rows {p['duplicate_full_rows']}.")
    lines += ["","## Related deposit comparison","","The v3 (record 14059681) and v11 (record 18142145) records share concept DOI 10.5281/zenodo.11200961. The file-level comparison is a version-lineage comparison within one Zenodo concept record.","",
              "## Model code archive","","See `validation/18142127/archive-summary.json`, `archive-inventory.csv` and `README-AND-CONFIG-EXCERPTS.md`. The archive was inventoried statically; no code was executed.","",
              "## Scientific boundary","","This dataset supports plant-level and process-unit-level refinery decarbonization, emissions and mitigation-cost analysis. It does not contain a complete hot/cold stream table or exchanger-level temperatures, mass flows and heat-capacity flow rates. Do not use it as a substitute for process-stream or historian data."]
    (OUT_DATA/"WORKBOOK-PROFILE.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"Profiled {len(xlsx_files)} XLSX, {len(csv_files)} CSV and {code_summary['file_count']} code-archive entries.")

if __name__=="__main__":main()
