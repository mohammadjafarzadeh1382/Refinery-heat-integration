# Draft data and method clarification request — Algiers refinery E101 CBA, 2019

**Status: DRAFT / NOT SENT.**
**Intended contact:** first/corresponding author of the 2025 Eng study; verify the current official contact address from the publisher record before sending.
**Related publications:** DOI 10.3390/eng6050085 and DOI 10.1177/16878132251344071.

## Subject

Request for anonymized E101 CBA 2019 time-series data and clarification of fouling-resistance units and input-flow ranges

## Draft message

Dear Professor / Dr. Kouidri,

I am conducting a research review of refinery preheat-train heat integration, fouling monitoring and validation methods. I have reviewed your 2025 paper on CFN and recurrent-network estimation of fouling resistance in the Algiers refinery E101 CBA heat-exchanger cell, as well as the related response-surface optimization paper.

Would it be possible to share an anonymized and appropriately authorized version of the underlying E101 CBA data for the reported period 14 March 2019 to 17 December 2019 (290 days), or to advise the approved route for obtaining it?

To make the data scientifically reusable, I would be grateful for the following items where disclosure is permitted:

1. Row-level time-series export, original timestamps/time zone, sampling interval, row count and missing-value codes.
2. Original sensor/tag names and mapping to the four temperature variables and two mass-flow variables; native units, scale factors, calibration/accuracy and any cleaning, resampling or aggregation.
3. Exact derivation of the target fouling-resistance variable at each timestamp: equations, clean and fouled overall heat-transfer coefficients, area basis, LMTD correction factor, fluid heat capacities/properties, heat-duty basis and units.
4. Clarification of the mass-flow ranges. The Eng paper reports crude-oil flow 111.6–439.2 kg/s and head-reflux flow 127.73–499 kg/s, whereas the related Advances in Mechanical Engineering paper reports 23.50–92.72 kg/s and 23.22–91.42 kg/s. Are these different tags, subsets, measurement bases or unit conversions?
5. Clarification of RFC unit basis. The response-surface paper reports overall U in kW/(m²·°C) and defines RFC = 1/Us − 1/Up, while its RFC distribution/target is labelled m²·°C/W. Was a conversion applied before reporting the RFC values?
6. Exact training/test/validation indices or split rule, whether the split was chronological, and the separate verification data described in the paper.
7. Cleaning, overhaul, shutdown and maintenance events that define clean reference/reset periods, if shareable.
8. Sensor accuracy, calibration history, uncertainty and data-quality flags.
9. Written permission and citation requirements for research use, redistribution of derived/transformed data, and any restrictions on commercial use.

An anonymized subset, data dictionary, calculation workbook or written unit clarification would still be valuable if the complete historian export cannot be shared.

I will not redistribute confidential plant information and will follow any conditions attached to an authorized data release.

Thank you for considering the request.

Kind regards,
[Researcher name]
[Institution / contact details]

## Evidence and rationale

- The Eng article reports a 290-day E101 CBA campaign, 14 March–17 December 2019, and says the full data will be made available on request to the first author.
- The Advances in Mechanical Engineering article reports the same cell and dates but different published flow ranges.
- The reciprocal-U equation and stated kW basis imply m²·°C/kW, whereas the RFC bins/target are labelled m²·°C/W. Author confirmation is required before normalization.
- No request has been sent. This file is a preparation artifact only.
