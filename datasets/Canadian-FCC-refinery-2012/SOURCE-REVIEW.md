# Primary-source review - Canadian FCC refinery heat-recovery case

**Review date:** 2026-12-16  
**Dataset ID:** CANADIAN-FCC-REFINERY-2012

## Primary source
Natural Resources Canada, CanmetENERGY, *Energy Recovery at a Fluid Catalytic Cracking (FCC) Unit* (2012).
Official PDF: https://publications.gc.ca/collections/collection_2013/rncan-nrcan/M154-60-2-2012-eng.pdf

This is a simplified extended data example based on an existing FCC unit with a stated feed capacity of 35,000 BPD. The publication does not identify the refinery/operator or expose original raw operating files. It must not be presented as a fully identified site or as a historian data export.

## Source sections reviewed visually
- Printed p.9: operating and economic inputs (furnace efficiency, operating hours and energy prices).
- Printed pp.10-12: process description, hot/cold feed mixing correction, Table 1 equipment service data and utilities.
- Printed p.14: Table 3 selected and typical DeltaTmin assumptions.
- Printed p.17: Table 4 utility targets and annual furnace-fuel saving.
- Printed p.19: Table 5 cross-pinch equipment contributions.
- Printed pp.20-24: selected retrofit projects, economics and implementation narrative.
The source PDF was inspected as rendered page images; transcribed values are stored separately and do not imply that the PDF itself is licensed for redistribution.

## Table 1 inventory and classification
The source reports 15 equipment service rows:
- Four process-to-process matches: E1A, E1B, E5 and E7.
- One hot utility service: H1 fired heater.
- Ten process-to-utility services, including steam generation, air cooling and cooling water.
- The Table 1 duty column totals 115.11 MW across the listed services; this is a sum of exchanger/service rows and is not an overall net process heat balance because utilities and process matches coexist in the table.

The process stream table does not report mass flow, Cp, mCp, U or area. No mCp values have been back-calculated from service duties because the necessary stream-level flow/property basis is not published.

## Feed mixing correction
The report explains that the existing hot feed at 182 C and tank feed at 125 C mix before the original mixed-feed preheater. For the targeting representation, the authors separate the branches into E1A (Hot Feed 182 to 274 C) and E1B (Tank Feed 125 to 274 C). Their duties sum to 22.74 MW. Preserve those branches independently unless the mixing node and heat balance are explicitly modelled.

## Targets and operating assumptions
- Process/process DeltaTmin: typical 30-40 C; selected 30 C.
- Process/steam: typical 10-20 C; selected 10 C.
- Process/cooling water: typical 10-20 C; selected 10 C.
- Process/cooling air: typical 15-25 C; selected 15 C.
- Table 4 furnace duty: 20.3 MW existing to 11.1 MW target, 9.2 MW target reduction.
- Reported annual target fuel saving: CAD 1.641 million.
- Steam generation: 18.4 MW existing and target.
- Air cooling: 20.0 MW existing to 32.0 MW target.
- Cooling water: 27.5 MW existing to 6.3 MW target.

## Source-internal issues retained
1. E11 is named "Mid Pumparound Cooler" in Table 1 but "Top Pumparound Cooler" in Table 5; its listed hot stream is Top Pumparound. Keep both source literals and do not silently correct the original CSV.
2. E6 cold side is "Cooling Water" in Table 1 and "Cooling Feed" in Table 5. Keep both source literals.
3. One Project 2 sentence refers to steam generator E1, whereas the change list and equipment inventory identify E2. Preserve the wording conflict.
4. Table 4 Cooling Water scope is 21.3 MW while 27.5 minus 6.3 equals 21.2 MW at displayed precision. Sum of cold-utility scopes also differs from the total cold-demand scope by 0.1 MW. Treat as a rounding/source discrepancy.
5. Table 5 displayed row contributions sum to 9.22 MW for steam pinch and 21.36 MW for air pinch, compared with printed 9.2 and 21.3 MW. Rounded source values are retained.

## Source and dataset disposition
The publication supports a plant-based FCC case-study comparison and a cross-pinch reference. Without mCp/flow/property inputs, it does not support full independent reconstruction of composite curves or a raw stream-level HEN solver benchmark. It is not historian or fouling validation data.
