# PINCHCO Case 15 — primary-source provenance crosswalk

**Case 15 source:** Daniel Declercq, *The 9SP Aromatics Plant revisited using an improved tick-off procedure*, publisher PDF: https://www.pinchco.com/images/site/case15-improvedtick-offprocedure(9sp-aromaticsplantrevisited)v2.pdf, Table 15.1, PDF page 2.

**Independent heat-capacity-flow source:** PINCHCO Case 4, *Example from Linnhoff and Ahmad – The 9SP aromatics plant*, publisher PDF: https://www.pinchco.com/images/site/case4-examplefromlinnhoffandahmad-the9sp-aromaticsplant2013_10_05.pdf, Table 4.1, PDF page 2.

## Cross-source result

Case 15 Table 15.1 reports stream identity, supply/target temperatures, heat duty, shift and U*f, but does not print an mCp column. The same nine-stream 9SP data set is reproduced in Case 4 Table 4.1, which explicitly reports mCp. A row-by-row crosswalk confirms that all nine stream IDs, supply temperatures, target temperatures and heat duties match exactly between the two publisher tables, and the reported mCp values also match the repository transcription:

- H1: 100 kW/K
- H2: 160 kW/K
- H3: 60 kW/K
- H4: 400 kW/K
- C1: 100 kW/K
- C2: 70 kW/K
- C3: 350 kW/K
- C4: 60 kW/K
- C5: 200 kW/K

Thus the mCp values are independently source-reported in Case 4 Table 4.1 and cross-applied to the same unchanged stream dataset in Case 15. They are **not** to be treated as derived from Q/ΔT. The nine rows remain direct arithmetic checks, with explicit cross-source provenance. The source Q/T values and CP values are not altered.

## Audit handling

The canonical CP basis is recorded as `reported_in_source_table_crosswalked`; the audit provenance is `reported_Q_and_CP_cross_source_table`. The source CSV field is explicitly named `mCp_kW_K_reported_in_Case4_Table4_1` to avoid implying it was printed in Case 15 Table 15.1 itself.
