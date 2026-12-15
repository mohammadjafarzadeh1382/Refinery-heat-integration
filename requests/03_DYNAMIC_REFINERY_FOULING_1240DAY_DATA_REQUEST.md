# Email draft – 1,240-day refinery preheat-train operating data

**To:** f.lozano-santamaria16@imperial.ac.uk  
**Subject:** Research data request – 1,240-day refinery preheat-train fouling/operation series

Dear Dr Lozano-Santamaria,

I am conducting academic research on heat-exchanger-network optimization, operating uncertainty and fouling-aware retrofit scheduling. I have studied your paper with Sandro Macchietto, *Assessment of a Dynamic Model for the Optimization of Refinery Preheat Trains under Fouling* (Heat Transfer Engineering, 43(15–16), 1349–1364, 2022; DOI: 10.1080/01457632.2021.1963537).

The 2022 paper and the author's 2020 Imperial College PhD thesis describe the same REF-X industrial hot-end preheat-train case. The thesis states that the measurement period was 3.5 years, with 1,240 daily-average time points, 5 flow indicators and 17 temperature indicators (22 channels, 27,280 point-values). The measurement set is reported per exchanger (not per shell). It also states that abnormal observations were filtered and missing values estimated with a time-series method. The article/thesis describe these data but do not publish the complete row-level historian file as a downloadable table.

Would you be able to provide an anonymized version of the 1,240-day operating time series, subject to the plant owner's approval? The most useful fields would be:

1. Original timestamps/date index for all 1,240 daily-average observations, with exact start/end dates and time basis.
2. All 5 flow-indicator channels and all 17 temperature-indicator channels, with the original 22 historian tag names, units and locations.
3. Raw, pre-filtered, filtered/cleaned and imputed copies as separate files; never overwrite raw values.
4. The complete missing-value mask, imputation log, time-series imputation method, abnormal-point flags and the precise outlier rejection rules.
5. The reported Hodrick–Prescott filter configuration (the thesis describes smoothing parameter 1300 and a 95% confidence interval) plus the separate tube/shell duty-consistency filter and tolerance.
6. Exchanger identifiers and the crosswalk to the five physical exchangers / nine modelled exchanger sections.
7. Cleaning, overhaul, shutdown, bypass and operating-mode event flags.
8. The distinction between measured values, filtered values, imputed values, soft-sensor estimates and model-generated simulation data.
9. Confirmation of whether any pressure was actually measured; the thesis states that direct plant pressure measurements were not available, and pressure-drop comparisons were model-derived/soft-sensed.
10. Permission/licence terms for academic use and publication of derived results.

I understand that the plant time series may be confidential. An anonymized or reduced extract, or a data-use agreement, would be acceptable. I will not redistribute the source data without written permission.

I am aware that the publisher page provides a CSV control for Table 3 and displays Table 4 as an HTML table; the separate Table 4 CSV export has not been verified. I will preserve any publisher source file unchanged in accordance with the CC BY-NC-ND licence. This request is specifically for the longer operating series, its channel/tag crosswalk, and the original filtering/imputation records.

Thank you for considering this request.

Kind regards,

[Your full name]  
[Institution / research group, if applicable]  
[Contact email]
