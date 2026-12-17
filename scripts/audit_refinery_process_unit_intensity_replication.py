#!/usr/bin/env python3
"""Audit replication/cardinality of process-unit emission intensity vectors."""
import csv, hashlib, json
from collections import defaultdict, Counter
from pathlib import Path

ROOT = Path("datasets/open-data-2022-plus/validation/18142145")
SOURCE = ROOT / "REFINERY-ID-CROSSWALK.csv"
OUT = ROOT / "process-unit-intensity-replication"

FIELDS = [
    "furnace_boiler_co2_kg_per_bbl",
    "smr_co2_kg_per_bbl",
    "fcc_co2_kg_per_bbl",
    "h2_produced_kg_per_bbl",
    "coke_produced_kg_per_bbl",
    "rfg_co2_kg_per_bbl",
]

def read_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = read_rows(SOURCE)
    assert len(rows) == 1062, f"expected 1,062 process-unit records, got {len(rows)}"
    ids = [r["refinery_number"] for r in rows]
    assert len(set(ids)) == 1062, "refinery_number must be unique"

    vector_rows = defaultdict(list)
    by_config = defaultdict(list)
    for r in rows:
        vector = tuple(r[f] for f in FIELDS)
        digest = hashlib.sha256("|".join(vector).encode("utf-8")).hexdigest()
        vector_rows[digest].append(r)
        by_config[r["process_unit_configuration_raw"]].append((digest, r))

    frequencies = []
    for digest, group in sorted(vector_rows.items(), key=lambda x: (-len(x[1]), x[0])):
        frequencies.append({
            "vector_sha256":digest,
            "refinery_rows":len(group),
            "raw_configurations":"|".join(sorted({r["process_unit_configuration_raw"] for r in group})),
            "refinery_id_min":min(int(r["refinery_number"]) for r in group),
            "refinery_id_max":max(int(r["refinery_number"]) for r in group)
        })
    diversity = []
    for config, group in sorted(by_config.items()):
        counts = Counter(digest for digest, _ in group)
        diversity.append({
            "process_unit_configuration_raw":config,
            "refinery_rows":len(group),
            "unique_intensity_vectors":len(counts),
            "rows_in_repeated_vectors":sum(n for n in counts.values() if n > 1),
            "singleton_vectors":sum(1 for n in counts.values() if n == 1),
            "largest_vector_group":max(counts.values())
        })
    cardinality = []
    for field in FIELDS:
        values = {r[field] for r in rows}
        cardinality.append({"field":field,"distinct_values":len(values),"rows":len(rows)})

    vector_count = len(vector_rows)
    repeated_rows = sum(len(group) for group in vector_rows.values() if len(group) > 1)
    singleton_vectors = sum(1 for group in vector_rows.values() if len(group) == 1)
    largest_group = max(len(group) for group in vector_rows.values())
    assert vector_count == 52, f"expected 52 unique six-field vectors, got {vector_count}"
    assert repeated_rows == 1052, f"expected 1,052 rows in repeated vectors, got {repeated_rows}"
    assert singleton_vectors == 10, f"expected 10 singleton vectors, got {singleton_vectors}"
    assert largest_group == 166, f"expected largest vector group 166, got {largest_group}"

    technology_map = [
        {"efficiency_measure":"Distillation efficiency improvement","main_process_boundary":"CDU/VDU distillation and preheat train; condensers/reboilers","heat_integration_relevance":"Preheat-train recovery, hot/cold stream matching, column side-draw heat recovery","minimum_missing_data":"stream temperatures; mass flow; Cp; duty; exchanger mapping; pressure; crude assay; fouling/cleaning history","current_dataset_support":"Configuration and process-unit emissions context only; no stream-level data"},
        {"efficiency_measure":"Flue-gas waste-heat recovery","main_process_boundary":"Furnaces and boilers; flue gas, combustion air, boiler feedwater and other heat sinks","heat_integration_relevance":"Waste-heat boiler, air preheater, feedwater/preheat integration and stack-heat recovery","minimum_missing_data":"flue-gas flow/composition/temperature; O2; dewpoint/corrosion limits; sink temperatures/flows; pressure drop","current_dataset_support":"Furnace/boiler CO2 intensity only; no flue-gas state or exchanger duty"},
        {"efficiency_measure":"Circulating cooling-water optimization","main_process_boundary":"Cooling-water circuits, condensers, pumps and cooling towers","heat_integration_relevance":"Cooling-load reduction, cooling-water return temperature, condenser-network optimization and heat cascading","minimum_missing_data":"cooling-water supply/return temperatures; flow; pump power; ambient wet-bulb; condenser duties; water chemistry","current_dataset_support":"No cooling-water measurements or circuit-level records"},
        {"efficiency_measure":"Furnace and boiler efficiency improvement","main_process_boundary":"Fired heaters and boilers; fuel, combustion air and flue gas","heat_integration_relevance":"Reduce fired duty after heat recovery; assess stack losses and fuel displacement","minimum_missing_data":"fuel composition/flow; fired duty; excess O2; stack temperature; combustion efficiency; radiant/convection section data","current_dataset_support":"Furnace/boiler emissions intensity only; no operating measurements"}
    ]

    summary = {
        "dataset_id":"ZENODO_18142145_V11",
        "source_file":"REFINERY-ID-CROSSWALK.csv",
        "rows":len(rows),
        "unique_refinery_ids":len(set(ids)),
        "intensity_fields":FIELDS,
        "unique_six_field_vectors":vector_count,
        "rows_belonging_to_repeated_vectors":repeated_rows,
        "singleton_vectors":singleton_vectors,
        "largest_vector_group":largest_group,
        "replication_fraction":repeated_rows/len(rows),
        "per_configuration":diversity,
        "interpretation":"These six process-unit intensity fields are highly repeated across refinery IDs. Treat them as model/archetype-derived intensity features, not 1,062 independent measured sensor observations. Group-aware validation is mandatory.",
        "source_method_note":"The associated 2026 paper describes its 2020 baseline process-unit emissions inventory as PRELIM-model-based; these fields are not exchanger historian measurements."
    }
    write_csv(OUT/"INTENSITY-VECTOR-FREQUENCY.csv",frequencies,["vector_sha256","refinery_rows","raw_configurations","refinery_id_min","refinery_id_max"])
    write_csv(OUT/"CONFIGURATION-INTENSITY-DIVERSITY.csv",diversity,["process_unit_configuration_raw","refinery_rows","unique_intensity_vectors","rows_in_repeated_vectors","singleton_vectors","largest_vector_group"])
    write_csv(OUT/"FIELD-CARDINALITY.csv",cardinality,["field","distinct_values","rows"])
    write_csv(OUT/"PROCESS-UNIT-TECHNOLOGY-MAP.csv",technology_map,["efficiency_measure","main_process_boundary","heat_integration_relevance","minimum_missing_data","current_dataset_support"])
    (OUT/"validation-summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    report = [
        "# Process-unit intensity replication and heat-integration relevance",
        "",
        "## Structural finding",
        f"- Process-unit crosswalk rows: {len(rows)}; unique refinery IDs: {len(set(ids))}.",
        f"- Distinct six-field intensity vectors: {vector_count}.",
        f"- Rows belonging to a vector repeated at least twice: {repeated_rows} ({repeated_rows/len(rows)*100:.2f}%).",
        f"- Singleton vectors: {singleton_vectors}; largest repeated vector group: {largest_group}.",
        "- The ten detailed configurations contain only 3–6 unique six-field vectors each.",
        "",
        "## Scientific interpretation",
        "- The six intensity columns are not 1,062 independent plant sensor measurements. Their strong repetition indicates a limited set of configuration/archetype-derived intensity profiles assigned across refinery records.",
        "- The associated 2026 paper describes the baseline process-unit emissions inventory as PRELIM-model-based (Ma et al., Nature Chemical Engineering, 2026, DOI 10.1038/s44286-026-00394-z).",
        "- Do not randomly split refinery rows for ML. A random split can place identical intensity vectors in both train and test. Use grouped splits by six-field vector, raw configuration and region; report the number of unique groups.",
        "- The process-unit emissions data are useful for emissions baseline and decarbonization screening, not for estimating exchanger duty, Cp-flow, heat-transfer coefficient, fouling resistance or transient operation.",
        "",
        "## Heat-integration mapping",
        "- Four mature efficiency measures identified in the paper are mapped in PROCESS-UNIT-TECHNOLOGY-MAP.csv: distillation efficiency, flue-gas waste-heat recovery, circulating cooling-water optimization, and furnace/boiler efficiency.",
        "- Each measure requires process-stream temperatures, flows, heat capacities, duties, exchanger mapping and operating constraints that are absent from this dataset.",
        "",
        "## Reproducibility",
        "- Raw crosswalk is unchanged; derived vector hashes and counts are stored separately.",
        "- Validation asserts 1,062 unique refinery IDs, 52 vectors, 1,052 rows in repeated vectors, 10 singleton vectors and a largest vector group of 166."
    ]
    (OUT/"QA-REPORT.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in summary.items() if k!="per_configuration"},ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
