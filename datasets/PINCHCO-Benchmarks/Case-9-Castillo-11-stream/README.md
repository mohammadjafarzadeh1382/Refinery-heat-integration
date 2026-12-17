# PINCHCO Case 9 – Castillo threshold problem

Source PDF: https://pinchco.com/images/site/case9-examplefromcastillo-2014_09_18.pdf
Source table: Table 9.1, PDF page 1.

The case reproduces a literature example from Castillo et al. (1998), also studied by Ravagnani et al. (2008). It contains six hot and five cold process streams, with cooling-only base targeting. The source reports a target cost of 141,859/year and area 63.13 m². The case also studies waste-heat recovery as 30 bar steam generation; the paper reports 1.16 t/h steam and a net annual cost reduction greater than 35% for that alternative.

## Important details
- The source table includes one cooling utility, BFW heating and steam generation/credit. These roles are kept separate in utilities.csv.
- U*f is in kW/(m² K); mCp in kW/K.
- The source shows very large/small temperature changes for H5, C1 and C5 with corresponding high mCp values. Preserve the printed values, but inspect the primary Castillo source before using these rows for sensitive model calibration.
- The source is a published academic benchmark, not an operating refinery measurement set.


## Enhanced source and process-boundary reconciliation

A later PINCHCO transcription (Section 10, Table 10.1; see ENHANCED-DATA-README.md) supplies source descriptions, mass flow and mCp, identifies utility-related services, and reports corrected BFW stream C4. The enhanced source reports C4 as 90→180°C, 493.21 kW, mCp 5.4801 kW/K and 4.607 t/h. The compact legacy Table 9.1 file in streams.csv has C4 duty 54.87 kW and mCp 0.6097 kW/K. Both source transcriptions are preserved; use the enhanced value for the corrected BFW interpretation and never combine the two C4 values.

The source-defined process boundary is also distinct from the conventional 11-row algorithmic network:
- Seven process streams: H1, H2, H3, H6, C1, C2 and C3.
- Four utility-related rows carried in the old 11-row network: H4, H5, C4 and C5.
- Cooling-water utility CW is separate and is not one of the eleven conventional streams.

Derived convenience views (source CSVs above remain unchanged):
- `streams-process-boundary-view.csv`: seven source-classified process streams only.
- `utility-related-boundary-rows.csv`: four utility-related rows plus CW.
- `energy-balance-reconciliation-enhanced.csv`: independent mCp×|ΔT| checks for the enhanced 11 rows and cooling water.

All enhanced source mCp/Q pairs reproduce within source rounding (maximum relative difference about 0.0145%). This is a literature transcription and process-boundary correction, not raw plant historian data.
