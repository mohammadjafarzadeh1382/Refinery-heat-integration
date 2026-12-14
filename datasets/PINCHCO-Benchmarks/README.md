# PINCHCO heat-exchanger-network benchmark transcriptions

This archive contains structured transcriptions of process-stream and utility tables from publicly accessible PINCHCO benchmark PDFs. The numerical source tables are recorded in CSV format for repeatable algorithm tests; source PDFs are linked, not mirrored.

## Coverage

There are **20 additional PINCHCO case folders** in this archive, containing **173 process-stream rows when related variants are counted once per case folder**. The original refinery/petrochemical Cases 23 and 24 remain in their separate folders and add another 29 process-stream rows. Across these source-case entries, there are 190 stream rows before deduplication of repeated stream definitions.

| Case folder | Process streams | Hot | Cold | Source |
|---|---:|---:|---:|---|
| `Case-6-MAGNETS-6-stream` | 6 | 5 | 1 | Case 6, Table 6.1 |
| `Case-7-Ciric-Floudas-6-stream` | 6 | 3 | 3 | Case 7, Table 7.1 |
| `Case-8-Shenoy-2H2C` | 4 | 2 | 2 | Case 8, Tables 8.1–8.3 (3 versions of the same four streams) |
| `Case-9-Castillo-11-stream` | 11 | 6 | 5 | Case 9, Table 9.1 |
| `Case-10-Wu-Xiao-20-stream` | 20 | 10 | 10 | Case 10, Table 10.1 |
| `Case-13-Ahmad-Mid-Size` | 5 | 3 | 2 | Case 13, Table 13.1 |
| `Case-14-Multiple-Utilities` | 3 | 2 | 1 | Case 14, Table 14.1 (plus 3 hot and 1 cold utilities) |
| `Case-15-9SP-Aromatics-Revisited` | 9 | 4 | 5 | Case 15, Table 15.1 |
| `Case-16-Bjork-Pettersson-15-stream` | 15 | 8 | 7 | Case 16, Table 16.1 |
| `Case-17-10SP1` | 10 | 5 | 5 | Case 17, Table 17.1 |
| `Case-18-Ahmad-10-stream` | 10 | 6 | 4 | Case 18, Table 18.1 |
| `Case-19-Ahmad-small` | 5 | 3 | 2 | Case 19, Table 19.1 |
| `Case-20-Problem-1` | 6 | 3 | 3 | Case 20, Table 20.1 |
| `Case-20-Problem-3` | 10 | 7 | 3 | Case 20, Table 20.3 |
| `Case-21-Shenoy-4-stream` | 4 | 2 | 2 | Case 21, Table 1 |
| `Case-22-Example-1-Gundersen-Grossmann` | 6 | 3 | 3 | Case 22, Table 1 |
| `Case-22-Example-2-Colberg-Morari` | 7 | 3 | 4 | Case 22, Table 4 |
| `Case-25-Faria-9-stream` | 9 | 4 | 5 | Case 25, Table 25.1 |
| `Case-26-Example-1-isothermal` | 7 | 3 | 4 | Case 26, Table 26.1 |
| `Case-26-Example-2-20-stream` | 20 | 13 | 7 | Case 26, Table 26.3 |

**Counting caveats:** Case 6 has unresolved source unit labels (Table 6.1 says MW while design narrative and diagrams use kW-scale values); use only after resolving the primary-source unit inconsistency. Case 7 stream mCp values are derived from Q/|ΔT| because Table 7.1 does not report mCp. Case 8 is stored as three variants of the same four streams; it is counted once in the table above. The process-stream temperatures and duties in Case 8 and Case 21 describe the same 2H/2C stream system, but have different utility/optimization context, so those rows are repeated across source case folders. Case 13 mid-size and Case 19 small are scale variants of a related stream structure. Case 15 revisits the 9SP Aromatics benchmark; Case 16 revisits Björk–Pettersson; and Case 27 repeats Case 14 and is not included as another folder. None of these should be presented as separate operating refineries.

## Validation summary

The file `validation/energy-balance-summary.csv` records sensible-heat checks. The independently reported `mCp` and heat-duty values permit 84 checks across the transcribed cases. Cases 6 and 7 are not independently balance-checked because their original input tables omit mCp; derived mCp values are labelled as such. The maximum relative difference is 0.0572% (Case 20 Problem 3), consistent with source rounding. Case 9's maximum difference is 0.0145%; Case 10 matches exactly for all 20 streams. Case 8 `mCp` values are printed in the later Table 8.5 and match the original stream duties.

Cases 13, 16, 17, 19, 21, 22 examples, and Case 26 Example 2 do not supply `mCp` values in their source stream tables; no balance check is possible without assumptions. Case 26 Example 1 contains isothermal/phase-change streams, so only its two sensible streams are checked.

## Provenance and source links

- Case 8: https://pinchco.com/images/site/case8-examplefromshenoymodifiedbyfrausto-hernandez_v2.pdf
- Case 9: https://pinchco.com/images/site/case9-examplefromcastillo-2014_09_18.pdf
- Case 10: https://pinchco.com/images/site/case10-examplefromwuxiaoetal-2014_09_21.pdf
- Case 13: https://pinchco.com/images/site/case13-examplefromahmadzamorarevfonioserna&al-2015_06_06.pdf
- Case 14: https://pinchco.com/images/site/case14-examplemultipleutilities-2015_11_23.pdf
- Case 15: https://pinchco.com/images/site/case15-improvedtick-offprocedure(9sp-aromaticsplantrevisited)v2.pdf
- Case 16: https://pinchco.com/images/site/case16-theimportanceofdrivingforcesinheatexhangernetworkdesign.pdf
- Case 17: https://www.pinchco.com/images/site/case17-newbenchmarkforthe10sp1case2015_06_12.pdf
- Case 18: https://www.pinchco.com/images/site/case18-the10streamsliteraturecaseofahmad(1985)-2015_09_13.pdf
- Case 19: https://www.pinchco.com/images/site/case19-examplefromahmad&al-smalll-2015_06_08.pdf
- Case 20: https://www.pinchco.com/images/site/case20-synthesisofheatexchangernetworks-acomparisonofmethods-2016_09_23_v3.pdf
- Case 21: https://www.pinchco.com/images/site/case21-smartoptimisationprocedures2019_01_25.pdf
- Case 22 (Examples 1 and 2): https://pinchco.com/images/site/case22-pinchanalysiswithcrisscrossoptimisation-2019_05_21.pdf
- Case 25: https://www.pinchco.com/images/site/case25-theimportanceoftargetinginheatexchangernetworksynthesis-examplefromfaria-bagajewicz-v2.pdf
- Case 26: https://www.pinchco.com/images/site/case26-thepowerofcrisscrossoptimisationpriortodesignforheatexchangernetworksynthesis.pdf
- PINCHCO downloads catalogue: https://www.pinchco.com/nl/pinch-analyse/downloads.aspx

## Field conventions and interpretation

- Temperature columns retain the unit shown in the original table. Case 25 is in kelvin; other listed cases use degrees Celsius.
- Heat duty is in kW. Heat-transfer coefficient `U*f` is stored in kW/(m² K); `mCp` is in kW/K.
- Blank cells mean the source table did not state a value. They are not zero.
- For phase-change streams with equal or near-equal supply and target temperatures, `mCp` may not be meaningful as a sensible-heat capacity. Case 26 Example 1 preserves phase notes.
- Multiple shift methodologies are kept as separate columns. In Case 10, Wu Xiao and Declercq values must not be mixed; in Case 8, Tables 8.1–8.3 are different variants.
- No missing utility duty, `mCp`, or temperature has been silently inferred. Case 8 has a separate column for mCp calculated as Q/|ΔT|; the same values are also reported in the later Table 8.5.
- Case 9 contains BFW and steam-generation/credit rows; these are not ordinary hot/cold process streams.
- Case 18 utility duties are not stated in Table 18.1; the source narrative separately reports a selected point of 20,255.5 kW heating and 14,650 kW cooling.
- Case 25 reports unusually high utility costs and explicitly says their origin could not be established. Do not use them as normal economic assumptions without sensitivity analysis.
- Case 26 Example 2 has 13 hot and 7 cold process streams, plus hot and cold utilities. It is related to the Sorak/Sorsak–Kravanja literature case, but the PINCHCO transcription is its own reported variant.

## Rights and citation

The PDFs are publicly accessible from PINCHCO's website, but the downloads catalogue does not provide an explicit open-data licence for all numerical benchmark tables. This repository records source attribution and links, and does not claim that the tables are separately licensed under MIT or CC BY. Check reuse rights before redistributing transcriptions outside research use. Cite the case document and the underlying original benchmark paper identified therein.

## Validation status

These CSVs are source-table transcriptions. A full independent unit-harmonization and reproducibility pass remains necessary before numerical comparative results are used in a paper. Cases with latent heat, missing utility duties, multiple utility levels, different temperature units, or unusual costs require case-specific handling.
