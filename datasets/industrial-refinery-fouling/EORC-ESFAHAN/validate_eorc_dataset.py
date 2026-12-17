#!/usr/bin/env python3
"""Validate EORC published table transcriptions and source lineage; not raw Historian."""
import csv
from pathlib import Path

ROOT = Path(__file__).parent

def read(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

evidence = read("source-evidence.csv")
assert len(evidence) == 32
assert len({r["evidence_id"] for r in evidence}) == 32
assert all(all(v.strip() for v in r.values()) for r in evidence)
by_evidence = {r["evidence_id"]: r for r in evidence}
assert by_evidence["EORC-027"]["value"] == "about_9"
assert by_evidence["EORC-029"]["value"] == "interpolation_and_heat_balance_reconciliation"
assert by_evidence["EORC-031"]["provenance"] == "derived_model_output"

samples = read("eorc-foulant-sample-operating-context.csv")
assert len(samples) == 7
assert len({r["sample_label_as_printed"] for r in samples}) == 7
assert any(r["sample_label_as_printed"] == "VBTI-1" for r in samples)
assert any(r["sample_label_as_printed"] == "VBTO-2" for r in samples)

fractions = read("eorc-foulant-solvent-fractions.csv")
assert len(fractions) == 3
sample_cols = [c for c in fractions[0] if c.startswith("sample_")]
asph = next(r for r in fractions if r["fraction_wt_percent"] == "Asphaltenes")
assert all(asph[c] == "—" for c in sample_cols[:5])
assert asph[sample_cols[5]] == "2.47" and asph[sample_cols[6]] == "3.21"
for col in sample_cols:
    total = sum(0.0 if r[col] == "—" else float(r[col]) for r in fractions)
    assert abs(total - 100.0) <= 0.02, (col, total)

elements = read("eorc-foulant-elemental-analysis.csv")
numeric = [r for r in elements if r["element_or_compound"] != "crystalline_compounds"]
assert len(elements) == 14 and len(numeric) == 13
element_cols = [c for c in elements[0] if c.startswith("sample_")]
for col in element_cols:
    total = sum(float(r[col]) for r in numeric)
    assert abs(total - 100.0) <= 0.03, (col, total)

summary = read("e155x-intact-tube-published-summary.csv")
assert len(summary) == 17
by = {r["parameter"]: r for r in summary}
e155x_doi = "10.1021/acs.iecr.9b01202"
e155ab_doi = "10.1016/j.apenergy.2017.10.018"
assert all(by[k]["source_doi"] == e155x_doi for k in summary[0].keys() if False)
for k in summary:
    expected = e155ab_doi if k["parameter"].startswith("E155AB_") else e155x_doi
    assert k["source_doi"] == expected, (k["parameter"], k["source_doi"])
assert by["tube_count"]["value"] == "529"
assert by["E155X_inorganic_content"]["value"] == "43"
assert by["E155AB_modelled_inorganic_content"]["value"] == "52"
assert by["E155AB_measured_inorganic_content"]["value"] == "59"

print("PASS: 32 source-evidence records; 7 foulant samples; solvent fractions reconcile; 13 elemental rows sum to 100 wt% within rounding; E155X/E155AB DOI lineage verified.")
print("LIMITATION: published table/metadata QA only; no raw E155AB Historian; E155X graph profiles not digitized; 2018 licence is CC BY-NC-ND 4.0.")
