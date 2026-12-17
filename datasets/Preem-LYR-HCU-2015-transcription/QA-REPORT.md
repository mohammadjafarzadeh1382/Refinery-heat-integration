# Preem LYR HCU 2015 transcription — QA and cross-source lineage review

**Source:** Cristina Murcia Mayo (2015), *Process Stream Data Analysis: Data Reconciliation and Gross Error Detection for Process Integration Studies*, Chalmers thesis, Appendix 9.1, Tables 9.1–9.2.  
**Source PDF:** https://upcommons.upc.edu/server/api/core/bitstreams/836b6916-707b-453f-8fed-86b033e67bb4/content  
**Review date:** 17 December 2026  
**Rights:** Thesis copyright is attributed to the author; no open redistribution licence has been established. This is a research transcription with source links, not a licence to republish the thesis tables.

## 1. Structural inventory

| Source table | Rows | Description |
|---|---:|---|
| Table 9.1 | 19 | HCU/ICR stream records: source stream ID/name, start/target temperatures, duty, source ΔT and FCP |
| Table 9.2 | 32 | Temperature measurement values and bounds, associated with stream IDs |
| **Total** | **51** | Two distinct table types; do not treat as 51 process streams |

The 32 temperature readings are not a time series: no timestamps or sampling cadence are supplied. Four source cells contain multiple slash-separated readings; the literal values are preserved without averaging or selecting one.

## 2. Cross-source identity with the 2014 Part II report

A one-to-one crosswalk was made between the 19 rows of thesis Table 9.1 and Åsblad et al. (2014), *Pinch analysis at Preem LYR II — Modifications*, Table 5 (ICR 810):
- 19/19 rows matched by stream identity and source labels.
- 19/19 inlet temperatures match after rounding the 2015 thesis values to the integer precision shown in 2014.
- 19/19 target temperatures match at the same precision.
- 18/19 duties match after rounding the 2015 thesis values to 0.1 MW.
- The sole duty exception is 810-5B: 23.36435 MW in 2015 versus 23.3 MW in 2014; 23.36435 rounds to 23.4 MW at 0.1 MW precision. Difference = +0.06435 MW. Both source values are retained.

Crosswalk file: `datasets/Preem-LYR-2013/part-ii-2014/ICR-810-2014-vs-HCU-2015-LINEAGE-CROSSWALK.csv`.

**Lineage decision:** these are the same 19-row ICR/HCU stream set to a high degree of numerical agreement, not independent refinery datasets. The 2015 thesis provides higher numeric precision for most stream rows and an additional 32-reading temperature table. The 2014 report is itself Part II of the 2013 Preem LYR inventory. Count this as one underlying Preem stream-data family, not three independent datasets.

## 3. Source and arithmetic flags retained

1. **FCP unit conflict:** the appendix tables print `FCP [MJ/Kg]`, while the thesis notation describes FCp as heat-flow capacity with unit `[MJ/s °C]`. The source label remains unchanged. The numeric values closely match `Q / |Ttarget − Tstart|` when interpreted as an effective heat-capacity-flow-like ratio in MW/K, but this numerical relation does not resolve the unit conflict or establish a physical mass-specific heat capacity.
2. **ΔT column conflict:** the Table 9.1 printed `ΔT` values (10 or 15) do not equal the absolute endpoint temperature differences. Both are preserved; the endpoint span and derived ratio remain separate fields.
3. **Truncated stream names:** 810-5B and 810-16 remain source-literal strings from text extraction. Do not silently expand the labels without checking the rendered PDF.
4. **Multiple temperature readings:** T5, T7, T14 and T26 contain slash-separated readings. No average, median, chosen value or uncertainty distribution has been invented.
5. **Estimate highlights:** Table 9.2 indicates that highlighted values are unavailable measurements replaced by estimates, but highlighting could not be established reliably from text extraction. All 32 rows retain `NOT_ASSESSED_FROM_TEXT_EXTRACTION`.
6. **No independent field validation:** numerical consistency between FCP, duty and endpoint temperature span is an internal arithmetic relation, not validation against a separate sensor or historian record.
7. **No timestamp or operating-state metadata:** the table cannot support dynamic fouling/cleaning analysis, temporal splits or event reconstruction.

## 4. Recommended use

- Use Table 9.1 as a published steady-state HEN stream-input transcription with explicit unit and source-label flags.
- Prefer the 2015 thesis's higher-precision source values when a calculation requires more digits, but retain the 2014 rounded values and the 810-5B discrepancy in the crosswalk.
- Use Table 9.2 only for the thesis's measurement-bound/data-reconciliation example after resolving the estimate-highlight issue from a visual review of the source PDF.
- Do not use as raw Historian, fouling time series, independent validation, or a separate site/campaign.
- Do not infer mass flow, Cp, composition, pressure, exchanger area, U, Rf or cleaning events.

## 5. Reproducibility

The companion validator checks:
- 19 stream rows and 32 temperature rows;
- unique stream and temperature IDs;
- FCP numeric consistency with `Q / |ΔT_endpoint|`;
- preservation of four slash-separated temperature literals and two truncated stream labels;
- all estimate-highlight flags remain unassessed;
- 19/19 row crosswalk and temperature rounding agreement;
- 18/19 duty rounding agreement, with 810-5B explicitly flagged.

A passing CI run verifies transcription structure and arithmetic only. It does not resolve source units, visual highlighting, copyright permissions or physical energy balance.
