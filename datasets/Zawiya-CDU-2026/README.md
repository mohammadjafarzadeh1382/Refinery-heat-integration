# Zawiya refinery atmospheric distillation unit (CDU), 2026 publication

## Source
Ali, A. M., Sultan, R. H., Omar, N. M. A., & Abduallah, A.-B. (2026). *Heat-Exchanger Network Design for the Atmospheric Distillation Unit at Zawiya Refinery: A Comparison of Pinch Analysis and a Simplified Superstructure Approach*. Alqalam Almoner Journal of Humanities and Applied Sciences, Vol. 2, Issue 2, September 2026, printed pp. 154–177. DOI as displayed by the journal: https://doi.org/10.5281/bjwzfy38

- Journal landing page: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/view/181
- PDF: https://alqalamalmoner.journalhub.ly/index.php/AlqalamAlmoner/en/article/download/181/170/311
- Stream inputs: Table 1, printed pp. 157–158 (PDF page indices 3–4).
- PTA target: Table 2, printed p. 163 (PDF page index 9).
- License shown on the journal page: CC BY-NC 4.0. Preserve attribution and non-commercial restriction.

## Archived input
- `processed/published-stream-table.csv`: nine published stream rows (six hot, three cold).
- The CSV preserves the published CP and source enthalpy-change magnitude separately. The PTA loader uses stream role, supply/target temperatures and CP; it does not use source enthalpy-change values as model inputs.

## Evidence class and limits
This is a published-table transcription of a refinery case, not a raw DCS/SCADA/Historian export. The paper describes the CDU (Unit 10), PFD/process context and thermal inputs, but no timestamped tag-level series, uncertainty distribution, pressure/composition data or fouling history is provided in the published stream table. Arithmetic agreement between CP×|ΔT| and source ΔH is not independent duty-meter validation.

## Version lineage
- Rahouma et al. (2022), *Optimizing Design of Heat Exchanger Network Grassroots for Crude Oil Distillation Unit at Zawia Oil Refining Plant*, reports ΔTmin=20 °C, QH,min=23,831.5 kW and QC,min=10,882.8 kW.
- Rashed et al. (2024), *Simplified Superstructure Approach for Designing Heat Exchanger Network in Heating Systems of Distillation Crude Oil Unit: Zawiya Refinery Plant Case Study*, reports QH,min=23,457.156 kW and QC,min=10,882.814 kW.
- Ali et al. (2026) republishes the same targets and supplies a complete nine-stream table. It explicitly notes a 374 kW difference in hot-utility target versus Rahouma et al. (2022), attributing it to differences in stream data/net heat balance, not ΔTmin.

These publications are a related source lineage for the same refinery CDU, not independent refinery replications. Do not merge their stream tables or treat them as independent plant cohorts without a stream/tag crosswalk.

## Reproduction
Run from repository root:
```bash
python pta.py --input datasets/Zawiya-CDU-2026/processed/published-stream-table.csv --dtmin 20 --case-id ZAWIYA_CDU_2026 --source-ref "Ali et al. (2026), Table 1, printed pp.157-158" --output results/pta/zawiya-cdu-2026-dtmin-20.json
```

Expected targeting from the archived CP and temperature inputs: QHmin=23,457.156 kW; QCmin=10,882.814 kW; heat recovery=47,800.391 kW. These are reproducible PTA outputs from the published table, not independent operational validation.
