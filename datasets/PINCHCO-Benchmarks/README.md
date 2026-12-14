# PINCHCO heat-exchanger-network benchmark transcriptions

This archive contains structured transcriptions of stream/utility tables from publicly accessible PINCHCO benchmark PDFs. The numerical tables are recorded in CSV format to support repeatable algorithm tests.

## Included cases

The archive now includes **15 additional case transcriptions** (126 process-stream records: 69 hot and 57 cold). The two original PINCHCO refinery/petrochemical cases 23 and 24 are stored in their dedicated folders. In total, 17 PINCHCO case directories are represented when Cases 23 and 24 are included. Case 13 is a mid-size variant related to Case 19 small; Case 15 revisits the 9SP Aromatics case; Case 16 revisits Björk–Pettersson; and Case 27 repeats the Case 14 multiple-utility example. These related variants are not independent industrial plants.

| Directory | Process streams | Hot | Cold | Source table |
|---|---:|---:|---:|---|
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

Total: **126 process-stream rows** across 15 transcriptions (69 hot, 57 cold). These are literature benchmarks and case-study variants, not 15 independent industrial plants. Across the two additional refinery/petrochemical source cases, Case 23 and 24, another 29 process-stream rows are archived separately.

## Validation summary

Cases 13 and 22 do not report mCp and are therefore not included in sensible-heat balance checks. The validation file `validation/energy-balance-summary.csv` records the independent sensible-heat checks. For the transcribed cases that report both heat duty and mCp, 49 stream rows were checked. The maximum relative difference is 0.0572% (Case 20 Problem 3), consistent with rounding. Cases 16, 17, 19, 21 and 26 Example 2 do not supply mCp in the source stream tables, so no balance check is possible without additional assumptions. Case 26 Example 1 has only two sensible streams with mCp; isothermal phase-change streams are excluded.

## Provenance and source links

- Case 14: https://pinchco.com/images/site/case14-examplemultipleutilities-2015_11_23.pdf
- Case 15: https://pinchco.com/images/site/case15-improvedtick-offprocedure(9sp-aromaticsplantrevisited)v2.pdf
- Case 16: https://pinchco.com/images/site/case16-theimportanceofdrivingforcesinheatexhangernetworkdesign.pdf
- Case 17: https://www.pinchco.com/images/site/case17-newbenchmarkforthe10sp1case2015_06_12.pdf
- Case 22 (Examples 1 and 2): https://pinchco.com/images/site/case22-pinchanalysiswithcrisscrossoptimisation-2019_05_21.pdf
- Case 18: https://www.pinchco.com/images/site/case18-the10streamsliteraturecaseofahmad(1985)-2015_09_13.pdf
- Case 19: https://www.pinchco.com/images/site/case19-examplefromahmad&al-smalll-2015_06_08.pdf
- Case 20: https://www.pinchco.com/images/site/case20-synthesisofheatexchangernetworks-acomparisonofmethods-2016_09_23_v3.pdf
- Case 21: https://www.pinchco.com/images/site/case21-smartoptimisationprocedures2019_01_25.pdf
- Case 25: https://www.pinchco.com/images/site/case25-theimportanceoftargetinginheatexchangernetworksynthesis-examplefromfaria-bagajewicz-v2.pdf
- Case 26: https://www.pinchco.com/images/site/case26-thepowerofcrisscrossoptimisationpriortodesignforheatexchangernetworksynthesis.pdf
- PINCHCO download catalogue: https://www.pinchco.com/nl/pinch-analyse/downloads.aspx

The individual case notes below describe the table numbers and important qualifications. The data are transcribed from the cited source PDFs; the PDFs themselves are not mirrored in this repository.

## Field conventions and interpretation

- Temperature columns retain the unit shown by the original table. Case 25 is in kelvin; the other included case tables are in degrees Celsius.
- Heat duty is in kW. Heat-transfer coefficient (U f) is stored in kW/(m² K); (mCp) is in kW/K.
- Blank cells mean the source table did not state a value. They are not zero.
- For phase-change streams with equal supply and target temperatures, (mCp) is not meaningful in the same way as for sensible-heat streams. Case 26 Example 1 notes are preserved in `phase_note`.
- Where a source table reports multiple shift methodologies, the columns remain separate (e.g. ATM and Crisscross in Case 20 Problem 1).
- No missing (mCp), utility duty or temperature has been silently inferred. Any future derived values must be placed in a separate processed file and labelled as calculated.
- Case 18 utility duties are not stated in Table 18.1; the source narrative separately reports a selected point of 20,255.5 kW heating and 14,650 kW cooling.
- Case 25 reports unusually high utility costs and explicitly says their origin could not be established. Preserve them for source fidelity but do not use them as ordinary economic assumptions without sensitivity analysis.
- Case 26 Example 2 has 13 hot and 7 cold process streams, plus hot and cold utilities. It is related to the Sorak/Sorsak–Kravanja literature case, but the PINCHCO transcription is its own reported variant.

## Rights and citation

The PDFs are publicly accessible from PINCHCO's website, but the download catalogue does not provide an explicit open-data licence for all numerical benchmark tables. This repository therefore records source attribution and links, and does not claim that the tables are separately licensed under MIT or CC BY. Check reuse rights before redistributing the transcriptions outside research use. Cite the PINCHCO case document and the underlying original benchmark paper identified therein.

## Validation status

These CSVs have been checked for basic structure and source fidelity against the corresponding PDF tables (including visual inspection of the table pages). A full independent energy-balance validation and unit harmonization pass is still required before using them in comparative numerical results. Cases with latent heat, missing utility duties, different temperature units, or unusual costs need case-specific treatment.
