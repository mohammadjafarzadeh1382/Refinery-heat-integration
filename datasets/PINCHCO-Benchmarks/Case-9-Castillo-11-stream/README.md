# PINCHCO Case 9 – Castillo threshold problem

Source PDF: https://pinchco.com/images/site/case9-examplefromcastillo-2014_09_18.pdf
Source table: Table 9.1, PDF page 1.

The case reproduces a literature example from Castillo et al. (1998), also studied by Ravagnani et al. (2008). It contains six hot and five cold process streams, with cooling-only base targeting. The source reports a target cost of 141,859/year and area 63.13 m². The case also studies waste-heat recovery as 30 bar steam generation; the paper reports 1.16 t/h steam and a net annual cost reduction greater than 35% for that alternative.

## Important details
- The source table includes one cooling utility, BFW heating and steam generation/credit. These roles are kept separate in utilities.csv.
- U*f is in kW/(m² K); mCp in kW/K.
- The source shows very large/small temperature changes for H5, C1 and C5 with corresponding high mCp values. Preserve the printed values, but inspect the primary Castillo source before using these rows for sensitive model calibration.
- The source is a published academic benchmark, not an operating refinery measurement set.
