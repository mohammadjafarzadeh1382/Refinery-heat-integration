# QA report — Preem Sweden and unnamed US refinery deposit-aging case studies

**Review date:** 2026-12-17  
**Primary source:** Ishiyama et al., 2017 HECF proceedings; journal version *Heat Transfer Engineering* 41(2), 115–126, DOI 10.1080/01457632.2018.1522072.

## 1. Publication lineage and case boundaries
The 2017 conference paper and 2019/2020 journal version describe the same two case studies. They are not independent datasets:
- Preem Göteborg refinery, Sweden.
- One unnamed US refinery.

Keep the two cases separate. The Preem co-author is affiliated with Preem and the journal record acknowledges Preem supplied monitoring data.

## 2. Preem case — published summary checks
- Downstream of the desalter, crude is split into five branches.
- Pressure drop is measured across exchanger groups E45, E5AB and E50ABC.
- Published Table 2 values are transcribed in the CSV: area per shell 730, 405 and 260 m² respectively, with source-reported ranges for clean U, surface temperature and shear stress.
- E45 is reported at about 1,500 tubes per shell and four tube-side passes.
- E45 periods: A = 2015-08-09 to 2015-09-03; B = 2015-09-25 to 2015-10-07.
- Pressure-drop measurement uncertainty is assumed ±10%; deposit roughness is bracketed at 43 and 200 μm.
- Deposit thermal conductivity is inferred through λf=δ/Rf; thickness and fouling resistance are calculated from thermal/hydraulic performance. These are not direct measurements of deposit conductivity.
- The source says crude blends varied between observation periods and cannot be disclosed for confidentiality.

## 3. US case — cleaning event checks
The conference paper reports three years of monitoring for one exchanger downstream of the desalter. The five cleaning events are transcribed exactly:
A 17–22 Mar 2006 hydro blasting; B 22 Jul–9 Aug 2006 gas-oil wash; C 25 Mar–5 Apr 2007 gas-oil wash; D 8–17 Jan 2008 gas-oil wash; E 28 Oct 2008–2 Jan 2009 hydro blasting.

The source notes a plant shutdown at end-2008 and says some bypass actions were not recorded and therefore were not included in calculations. This is a material missing-event limitation for reconstructing the US series.

## 4. Data sufficiency
Published summary tables and cleaning dates are available, but no row-level raw Historian series, timestamps, sampling cadence, complete tag dictionary or raw quality flags are publicly supplied. Figures contain derived fouling resistance, deposit thickness, conductivity and heat-transfer coefficient profiles. They are not original process-tag exports.

The Preem estimates depend on pressure-drop measurement and assumed surface roughness. The reported ±10% pressure-drop uncertainty must be propagated in any reproduction. The US cleaning analysis has incomplete bypass-event history.

## 5. Acceptance
**PASS:** 25-row evidence ledger; three Preem group summaries; five US cleaning events; date and asset boundary checks.  
**ACCEPTED AS:** industrial deposit-aging evidence and cleaning-event reference.  
**NOT ACCEPTED AS:** raw Historian, complete time-series training set, or independent external validation.

## 6. Open actions
1. Request separate Preem and US raw exports with timestamps, cadence and tag dictionaries.
2. Obtain Preem crude-blend identifiers or confidentially anonymized composition classes.
3. Obtain the exact pressure-drop measurement locations and instrument uncertainty records.
4. Obtain US bypass logs and reconcile all bypass/cleaning events.
5. Separate measured variables from SmartPM-derived Rf, deposit thickness and thermal conductivity.

## Additional source-boundary and publication-version audit (2026-12-17)

A cross-publication review is stored in [RIJEKA-PREEM-FOULING-LINEAGE-AND-AGEING-AUDIT-2026-12-17.md](../../../literature/RIJEKA-PREEM-FOULING-LINEAGE-AND-AGEING-AUDIT-2026-12-17.md).

### New US-case date-boundary diagnostic
- Table 3 gives event E as 2008-10-28 to 2009-01-02 (hydro blasting).
- Figure 6's displayed x-axis is described as ending around 2008-11-06, while the text also states a plant shutdown at end-2008.
- This is not sufficient evidence to correct the event date. The date remains unchanged in the event CSV. It does mean the published performance plot cannot be assumed to include the full cleaning interval or post-cleaning recovery.
- Some bypass actions were not recorded, further limiting event-aware reconstruction.

### Publication-version and site boundaries
- The 2017 HEFC conference paper and the later journal article are versions of the same two case studies, not independent datasets.
- Preem Göteborg and the unnamed US refinery remain separate sites.
- The 2020 Springer deposit-ageing visualization article is a generic modelled 22-shell network based on Panchal and Huang-Fu (2000), not another measured refinery time series.
- Derived Rf, deposit thickness and conductivity in the Preem/US paper are calculated/inferred from monitoring data, not direct sensors or deposit laboratory measurements. The authors state that deposit samples were not analyzed.

No source values were altered and no raw Historian records were acquired.


## Comprehensive primary-source audit closeout (2026-12-17)

The consolidated review is recorded in literature/PREEM-REFX-COMPREHENSIVE-PRIMARY-SOURCE-AUDIT-2026-12-17.md.

Additional verified distinctions:
- Table 2 E45 surface-temperature range is 220–260 °C, while the E45 period-A discussion gives 220–240 °C; these are different scopes, not a contradiction.
- E45 period-A shear is 7–15 Pa, within the Table 2 broader range 5–15 Pa.
- E45 fitted α = 50 h⁻¹ is conditional on assumed fouling activation energy 43.3 kJ/mol. Period-B age 20–23 days and k_a 0.04–0.07 day⁻¹ are fitted model estimates under λg = 0.1 and λc = 0.9 W/mK and the no-growth interpretation.
- The assumed ±10% pressure-drop uncertainty and roughness scenarios 43/200 μm are sensitivity assumptions; they are not calibration evidence or direct roughness measurements.
- No laboratory deposit analysis was performed; the authors explicitly call for shutdown sampling/lab work for physical confirmation of ageing.
- US event E is retained as printed (2008-10-28 to 2009-01-02); Figure 6 axis boundary around 2008-11-06 and end-2008 shutdown make its plotted coverage unresolved. Some bypass actions were not logged.
- Closeout: available-source review closed; raw process time series and complete event logs not acquired. Do not treat this case as a row-level dataset.
