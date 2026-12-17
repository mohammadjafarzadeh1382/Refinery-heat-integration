# QA report — recovered-public staging directory

**Audit date:** 2026-12-17  
**Scope:** recovery manifest and single recovered workbook; scientific QA is maintained in the canonical dataset folder.

## Inventory
- One recovered binary: eu28-industrial-process-waste-heat.xlsx.
- One recovery manifest and one manifest copy.
- The workbook corresponds to the canonical EU28 Industrial Waste Heat dataset; it is not an additional independent dataset.

## Checks and limitations
- The workbook size and SHA-256 are recorded in the canonical EU28 QA report and acquisition metadata.
- The recovery manifest includes failed EPA/REF-X attempts; these must not be counted as acquired.
- The current text-only repository audit did not freshly re-hash the XLSX binary.
- Full workbook extraction, worksheet profiling and scientific suitability are assessed under datasets/EU28-industrial-waste-heat-2020/QA-REPORT.md.

## Disposition
**ACCEPTED** as a staging/recovery location only. The canonical EU28 folder remains the authoritative dataset record.
