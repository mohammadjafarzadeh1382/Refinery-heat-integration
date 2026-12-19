# Preem Lysekil Hydrocracker Unit (HCU) — published stream appendix transcription

## Files
- `streams.csv`: 19 stream records transcribed from Table 9.1 of Cristina Murcia Mayo's 2015 Chalmers master's thesis. The table covers the HCU stream list presented in the thesis appendix, not the whole refinery.
- Table 9.2 in the thesis reports 32 temperature variables and bounds; it includes unavailable measurements represented by estimates. Those values are not silently merged into the stream table.

## Provenance
Murcia Mayo, C. (2015). *Process Stream Data Analysis: Data Reconciliation and Gross Error Detection for Process Integration Studies*. Master's thesis, Chalmers University of Technology. Appendix 9.1, Table 9.1 and Appendix 9.1, Table 9.2.
Source: https://upcommons.upc.edu/server/api/core/bitstreams/836b6916-707b-453f-8fed-86b033e67bb4/content

The thesis states that the dataset was provided by Preem for its Lysekil refinery Hydrocracker Unit. It explicitly notes that many streams/units exist but a reduced network was defined for the thesis analysis.

## Columns and handling
- `Tstart_C`, `Ttarget_C`, `Q_MW`, `deltaTmin_C`, and `FCP_as_published` preserve the printed table values.
- `stream_direction_derived` is a simple classification inferred from whether target temperature is above or below start temperature; it is not a source-provided field.
- `FCP_as_published` retains the source's printed label/unit string `FCP [MJ/Kg]`; do not reinterpret it as a directly measured Cp without checking the thesis definitions and dimensional consistency.
- Stream description `V-8102 OH. air he` and `Hydrogen from compressors to` are retained as printed/truncated rather than silently completed.

## Data-quality and eligibility assessment
1. This is a published steady-state/process-stream appendix, not a timestamped historian export.
2. The source's Table 9.2 includes 32 temperature variables; it explicitly marks unavailable measurements whose values are estimates. Some entries show multiple candidate readings (e.g. T5, T7, T14, T26); preserve these as source ambiguity rather than selecting one value.
3. The thesis abstract reports a 32-temperature reconciliation exercise and states that, in the proposed balanced network, all reconciled values except two lie within specified bounds; two temperatures are confirmed gross-error cases. The result is a recommended preliminary reconciliation, not independent validation by this project.
4. The table does not provide a complete public synchronized set of flow, pressure, composition, thermophysical properties and both-side exchanger measurements. The 18 stream records alone cannot establish independent per-exchanger energy-balance closure.
5. Do not combine this HCU case with the 31-row ICR 810/MHC 240 tables from the 2014 Preem report as though they are one identical network or independent sites. They are separate source publications within the same Preem Lysekil refinery lineage; overlap is not fully mapped.
6. Do not confuse this Preem case with the separate 2020 Swedish refinery paper reporting 212 streams. The reviewed sources do not establish that the 212-stream case is Preem Lysekil.

## Recommended use
Use as a source-audited, partially reconstructable HCU stream-table benchmark for PTA and data-reconciliation method development. It is not suitable for claims of raw industrial historian access, temporal prediction, or independent measured HEN validation.
