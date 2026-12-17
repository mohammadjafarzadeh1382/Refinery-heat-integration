#!/usr/bin/env python3
"""Validate metadata-only schema inventory for EPA Component 2 all-pollutants ACCDB."""
import argparse,csv,hashlib
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path

TABLE_COLS={"table_name","row_count","column_count","index_count","hidden","row_count_status","error_class"}
FIELD_COLS={"table_name","ordinal","column_name","access_data_type","sql_type","length","length_in_units","precision","scale","auto_number","calculated","hidden","append_only"}
KEYWORDS={
 "temperature":["temperature","temp","fahrenheit","celsius"],
 "flow":["flow","throughput","rate"],
 "pressure":["pressure","press"],
 "heat_energy_steam":["heat","energy","steam","boiler","btu","enthalpy"],
 "cooling":["cool","condenser"],
 "fuel":["fuel","combustion","gas","oil"],
 "process_unit":["process unit","unit id","unit type","refinery"],
 "emissions":["emission","pollutant","nox","so2","hap","voc","co2"],
 "exchanger":["exchanger","heat transfer","shell","tube"],
}
def read_csv(path):
    with path.open(encoding="utf-8-sig",newline="") as f:
        r=csv.DictReader(f)
        return list(r),set(r.fieldnames or [])
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for c in iter(lambda:f.read(1024*1024),b""):h.update(c)
    return h.hexdigest()
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source",required=True,type=Path)
    p.add_argument("--output",required=True,type=Path)
    p.add_argument("--expected-sha256",required=True)
    a=p.parse_args()
    src=a.source.resolve(); out=a.output.resolve()
    if not src.is_file(): raise FileNotFoundError(src)
    src_hash=sha(src)
    print(f"Component 2 ACCDB SHA-256 after schema scan: {src_hash}")
    print(f"Expected immutable source SHA-256: {a.expected_sha256}")
    if src_hash.lower()!=a.expected_sha256.lower(): raise AssertionError("Temporary ACCDB hash mismatch after read-only schema scan")
    tables,th=read_csv(out/"table-inventory.csv")
    fields,fh=read_csv(out/"field-inventory.csv")
    if th!=TABLE_COLS or fh!=FIELD_COLS: raise AssertionError("Unexpected schema inventory CSV columns")
    if not tables: raise AssertionError("No user tables inventoried")
    failures=[x["table_name"] for x in tables if x["row_count_status"]!="PASS"]
    if failures: raise AssertionError(f"Access metadata errors: {failures[:10]}")
    names=[x["table_name"] for x in tables]
    if len(names)!=len(set(names)): raise AssertionError("Duplicate table names")
    expected=sum(int(x["column_count"]) for x in tables)
    observed=Counter(x["table_name"] for x in fields)
    if len(fields)!=expected: raise AssertionError("Field count mismatch")
    for x in tables:
        if observed[x["table_name"]]!=int(x["column_count"]): raise AssertionError("Per-table field count mismatch")
    seen=set()
    for x in fields:
        k=(x["table_name"],x["column_name"])
        if k in seen: raise AssertionError(f"Duplicate field {k}")
        seen.add(k); int(x["ordinal"])
    type_counts=Counter(x["access_data_type"] for x in fields)
    with (out/"field-type-summary.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f);w.writerow(["access_data_type","field_count"]);w.writerows(sorted(type_counts.items()))
    matches=[]
    table_topic_cache={}
    for x in fields:
        table_text=x["table_name"].lower()
        column_text=x["column_name"].lower()
        if table_text not in table_topic_cache:
            table_topic_cache[table_text]=[k for k,terms in KEYWORDS.items() if any(t in table_text for t in terms)]
        table_tags=table_topic_cache[table_text]
        field_tags=[k for k,terms in KEYWORDS.items() if any(t in column_text for t in terms)]
        if table_tags or field_tags:
            matches.append({
                "table_name":x["table_name"],
                "table_topic_tags":"|".join(table_tags),
                "column_name":x["column_name"],
                "field_topic_tags":"|".join(field_tags),
                "access_data_type":x["access_data_type"],
                "semantic_status":"name_based_screening_only",
            })
    field_keyword_match_count=sum(1 for x in matches if x["field_topic_tags"])
    table_context_only_count=sum(1 for x in matches if not x["field_topic_tags"])
    with (out/"schema-keyword-screening.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["table_name","table_topic_tags","column_name","field_topic_tags","access_data_type","semantic_status"]);w.writeheader();w.writerows(matches)
    with (out/"source-integrity.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f);w.writerow(["source_file","bytes","sha256","access_mode","record_values_exported"]);w.writerow([src.name,src.stat().st_size,src_hash,"read-only","no"])
    rows=["| Table | Rows | Fields | Indexes | Hidden |","|---|---:|---:|---:|---|"]
    for x in sorted(tables,key=lambda y:y["table_name"].casefold()):
        rows.append(f"| {x['table_name'].replace('|','/')} | {x['row_count']} | {x['column_count']} | {x['index_count']} | {x['hidden']} |")
    md=[
      "# EPA Component 2 all-pollutants ACCDB — schema inventory","",
      f"- Generated UTC: {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
      "- Source: public Component 2 all-pollutants ACCDB extracted temporarily from the archived non-CBI ZIP.",
      f"- Source bytes: {src.stat().st_size:,}",f"- Source SHA-256: {src_hash}",
      "- Access mode: read-only","- Raw row values exported: NO",
      f"- User tables: {len(tables)}",f"- Field definitions: {len(fields)}",
      f"- Access field types: {len(type_counts)}",f"- Table metadata errors: {len(failures)}",
      f"- Rows carrying the table-level emissions tag: **{len(matches)}**",
      f"- Field names with their own keyword matches: **{field_keyword_match_count}**",
      f"- Rows tagged only because of table context: **{table_context_only_count}**","",
      "schema-keyword-screening.csv is a name-based discovery aid only. It does not prove that a matching field is a measured process variable, energy balance, heat duty, exchanger record or HEN stream.",
      "This is the public emissions inventory, not a stream-level HEN or refinery Historian database. No source row values were exported. The original ACCDB remains embedded in the immutable ZIP and is not committed as a duplicate binary.","",
      "## Table inventory","",*rows,""
    ]
    (out/"SCHEMA-SUMMARY.md").write_text("\n".join(md),encoding="utf-8")
    print(f"EPA Component 2 schema inventory passed: {len(tables)} tables / {len(fields)} fields / {len(type_counts)} types.")
    print(f"Table-context rows: {len(matches)}; field-name matches: {field_keyword_match_count}; table-context-only rows: {table_context_only_count}; row values exported: no.")
if __name__=="__main__":main()
