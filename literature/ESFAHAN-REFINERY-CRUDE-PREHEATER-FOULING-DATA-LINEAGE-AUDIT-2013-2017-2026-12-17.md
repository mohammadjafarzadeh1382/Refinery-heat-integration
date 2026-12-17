# Esfahan Oil Refinery — CDU preheater fouling evidence and cross-paper lineage audit (2013–2017)

**Audit date:** 2026-12-17  
**Scope:** Reconcile the 2013 24-preheater field study, the 2015 operating-period model study, and the 2017 end-of-run deposit characterization. Distinguish plant history, maintenance reports, derived fouling rates and direct deposit-material evidence.

## 1. Executive conclusion

The literature identifies a useful Esfahan refinery CDU preheat-train evidence cluster:
- A 2013 field study describes fouling in **24 crude-oil preheaters** and analyzes operating/maintenance records and plant-data trends. Its accessible publisher text reports that temperature data were not available for the full historical period and that some operating-condition information was reconstructed/estimated from daily crude throughput and available maintenance records.
- A 2015 study by the same research group investigates fouling at post-desalter and preflash-drum exchangers in the Esfahan CDU over **two operating periods**, using operating data and the Ebert–Panchal model. It reports that a model calibrated on one period does not necessarily predict the second period unless feed/process conditions are represented.
- A 2017 study characterizes fouling deposits from end-of-run exchangers of a CDU preheat train at Esfahan Oil Refinery, applying SEM and EDX. This provides direct material evidence for deposits, but the sampled deposits should not be misrepresented as a continuous time-series label.

These sources are strongly linked by Esfahan refinery identity, unit scope and research continuity. However, the available publications do not provide an explicit exchanger-tag/date crosswalk proving that the 2013 24-preheater records, both 2015 operating periods and 2017 sampled deposits all belong to exactly the same assets or cleaning cycles. They are therefore one **high-confidence related refinery evidence cluster with multiple evidence modalities**, but not yet one confirmed merged row-level dataset.

## 2. Primary sources

### 2.1 2013: 24-preheater field study

**Citation:** Mozdianfard, M. R., & Behranvand, E. (2013). “A Field Study of Fouling in CDU Preheaters.” *Applied Thermal Engineering*, 51, 908–917. DOI: https://doi.org/10.1016/j.applthermaleng.2012.08.025. *Applied Thermal Engineering*, 50(1), 908–917; published 10 January 2013.  
**Publisher page:** https://www.sciencedirect.com/science/article/pii/S1359431112005480

The study is based on operational and maintenance data from **24 crude-oil preheaters** in an Iranian refinery, identified in related research as Esfahan Oil Refinery. The article examines fouling-rate variation between preheaters and between preheater types. The study also discusses possible fouling mechanisms, including particulate and chemical/organic contributions and the role of operating conditions.

The accessible publisher text indicates that temperature data were not available for the entire operating history. Certain process conditions were estimated/reconstructed using available daily crude-oil throughput and maintenance records. Thus the paper should not be treated as a fully instrumented, complete temperature/pressure/flow historian for all 24 preheaters.

No downloadable raw 24-exchanger CSV, exact per-exchanger row counts, full tag dictionary, exact sampling cadence or timestamp-level cleaning log was located.

### 2.2 2015: post-desalter and preflash-drum exchangers over two operating periods

**Citation:** Mozdianfard, M. R., & Behranvand, E. (2015). “Fouling at Post Desalter and Preflash Drum Heat Exchangers of CDU Preheat Train.” *Applied Thermal Engineering*, 89, 783–794. DOI: https://doi.org/10.1016/j.applthermaleng.2015.06.045.  
**Publisher record / full text:** https://www.sciencedirect.com/science/article/pii/S1359431115005883

The 2015 study explicitly describes the operational performance and fouling of preheat exchangers in **two operating periods** at Esfahan Oil Refinery. It applies the Ebert–Panchal fouling model to a post-desalter exchanger and a preflash-drum exchanger. The article finds that the fouling-rate response is dependent on the operating period and feed/process conditions; a model fitted to one period does not automatically transfer to another.

This is important as an out-of-period transfer warning, but the paper does not provide an open row-level historian file or a complete tag-to-equipment and date crosswalk with the 2013 study. Keep the two operating periods as two time regimes within the same refinery evidence cluster, not automatically two independent datasets or two independent refineries.

### 2.3 2017: direct characterization of end-of-run deposits

**Citation:** Mozdianfard, M. R., Behranvand, E., & Amani, M. (2017). “Cross Sectional Examination of a Fouled Tube from End of Run Heat Exchanger of Crude Oil Preheat Train at Esfahan Oil Refinery.” *Industrial & Engineering Chemistry Research* (publisher record). DOI: https://doi.org/10.1021/acs.iecr.7b03007.  
**Publisher page:** https://pubs.acs.org/doi/10.1021/acs.iecr.7b03007

This work examines a tube removed from an end-of-run CDU preheat exchanger at Esfahan Oil Refinery. It applies scanning electron microscopy (SEM) and energy-dispersive X-ray spectroscopy (EDX) to characterize deposit structure and elemental composition.

This is **direct physical deposit evidence** at the sampled tube, unlike calculated fouling resistance or model-inferred deposit thickness. It is not a continuous plant-time-series dataset and does not by itself label the 24 preheaters' historical records. The exact exchanger tag, sample position, sample count and direct mapping to the 2013/2015 operating histories require author clarification.

## 3. Measurement and evidence provenance

| Evidence | Class | What is actually established |
|---|---|---|
| Historical plant operation / maintenance records for 24 preheaters | M / documentary operational evidence | Plant-origin data are used; full variable matrix and timestamps not publicly released |
| Daily crude throughput | M or reconstructed plant record | Used as an input to estimate some operating conditions where full temperature data were unavailable |
| Missing/estimated thermal operating conditions | R / estimated | Should not be labelled as measured sensor values |
| Fouling rates, heat-transfer behavior and Ebert–Panchal parameters | D | Derived/model-calibrated outputs |
| SEM images and EDX elemental results from an end-of-run tube | M / direct material characterization | Direct physical deposit sample evidence, but only for the sampled material |
| Cross-period model predictions | S / validation | Model transfer across periods; not additional observed data |

## 4. Physical and methodological implications

1. **Non-uniform instrumentation coverage:** the 2013 study's missing temperature history means data completeness differs by signal and period.
2. **Use of maintenance and throughput as proxies:** reconstructed operating conditions depend on assumptions and should carry an origin flag and uncertainty.
3. **Cross-period non-stationarity:** the 2015 study shows that fitted fouling-rate parameters are not automatically transferable between operating periods. This motivates explicit feed-batch, temperature, flow and maintenance regime indicators.
4. **Direct deposits versus derived Rf:** the 2017 SEM/EDX characterization can support physical plausibility of deposit chemistry/structure, but one sample does not provide labels for every row or every exchanger.
5. **No automatic 24-exchanger independent count:** 24 is the source-reported equipment scope, not the number of row-level datasets or independently validated assets.

## 5. Data lineage decision

| Publication | Source scope | Relationship | Counting rule |
|---|---|---|---|
| Mozdianfard & Behranvand (2013) | Esfahan CDU; 24 preheaters; partial/reconstructed operating variables | Broad plant evidence and maintenance record history | One refinery evidence cluster; raw row counts/cadence absent |
| Mozdianfard & Behranvand (2015) | Esfahan CDU; post-desalter and preflash exchangers; two operating periods | Related study in same refinery; same exact equipment/time-series overlap not established | Treat as additional operating-period evidence, not a new refinery |
| Mozdianfard et al. (2017) | Esfahan CDU; one end-of-run fouled tube characterized by SEM/EDX | Direct material evidence likely from the same refinery operating context; exact tag/cycle mapping unresolved | Separate material-characterization sample evidence, not a time-series dataset |

## 6. Limitations and data-acquisition checklist

Not disclosed in the accessible publications:
- complete raw time-stamped data for the 24 exchangers;
- row counts, exact dates and cadence for every signal;
- complete tag dictionary and per-exchanger topology;
- exact periods and tag IDs for the 2015 two-period study;
- exchanger/tag and cycle link between 2013/2015/2017 sources;
- full maintenance/cleaning work orders and exact exchanger-side cleaning scope;
- complete crude blend and laboratory assay history;
- original equations/parameters and uncertainty for all reconstructed values;
- exact sample ID, tube location, sample count and mapping for SEM/EDX deposit sample;
- raw data redistribution/reuse rights.

An authorized data request should seek the 24-exchanger maintenance and historian history, source tags, two 2015 operating-period records, per-exchanger cleaning events, throughput and crude assay time alignment, and the sample ID/inspection report for the 2017 SEM/EDX tube.

No author or Esfahan refinery representative has been contacted by this audit. No row-level raw plant file or sample repository has been acquired/committed.

## 7. Audit status

**Completed:** 2013 24-preheater source review, 2015 two-period operating-model review, 2017 SEM/EDX end-of-run deposit source review, measured/reconstructed/derived/material-sample distinction, and related-refinery lineage assessment.

**Open:** exact tag/date/cycle crosswalk, raw historian acquisition, per-signal completeness and cadence, full cleaning history, sample-to-asset mapping and data-use permission.


## 8.1 Bibliographic cross-check correction — 2026-12-17

A publisher-metadata recheck corrected the 2013 DOI in the earlier audit draft: the correct DOI is **10.1016/j.applthermaleng.2012.08.025** (Applied Thermal Engineering 50(1), 908–917), not 10.1016/j.applthermaleng.2012.10.031. The 2015 source is confirmed as Applied Thermal Engineering 89, 783–794, DOI 10.1016/j.applthermaleng.2015.06.045. The publisher currently identifies the 2015 item as a research paper and reports its abstract and citations; no publisher retraction notice was identified in this check. A third-party metadata label suggesting withdrawal is therefore not adopted as a fact without a formal publisher/Crossmark notice.
