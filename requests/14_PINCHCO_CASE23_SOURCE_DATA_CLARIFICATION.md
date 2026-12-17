# Draft source-data and technical clarification request — PINCHCO Case 23

**Status: DRAFT / NOT SENT**
**Source:** Daniel Declercq, PINCHCO, *Benchmark Solution for the Bandar Imam Aromatics Plant*, Case 23.
**Source PDF:** https://www.pinchco.com/images/site/case23-benchmarksolutionforthebandarimamaromaticsplant.pdf

## Subject

Technical clarification and reproducibility data request for PINCHCO Case 23 — Bandar Imam Aromatics Plant

## Draft message

Dear Dr. Declercq,

I am reviewing the published Case 23 heat-exchanger-network benchmark for a research project on refinery heat integration, data quality and reproducible process-integration methods. I have re-extracted the numerical values in Table 23.1, Tables 23.2–23.4 and Figures 23.2–23.10 and am seeking clarification on several source-level differences before using the benchmark for independent algorithm validation.

Would you be able to clarify or provide, to the extent you are authorized to share, the following items?

1. **Table 23.1 stream-duty consistency:** C4, C8 and especially C10 do not fully satisfy Q = mCp × |Ttarget − Tsupply| using the published entries. The recalculated relative mismatches are approximately 0.11736%, 0.38001% and 13.04442%, respectively. Could you confirm the intended source values and whether any stream duty, endpoint temperature or heat-capacity-flow figure was updated or rounded in a separate version?
2. **C10 source lineage:** Is C10 a measured/design value, an internally calculated value, or a transcription in the published table? Is there an authoritative corrected value or source spreadsheet? We have retained the published values unchanged and have not imputed a replacement.
3. **Figure 23.3 versus Table 23.3:** Figure 23.3 displays 8,714 kW heating, 30,683 m² area and 6,663.17 kUSD/y total cost, whereas the corresponding Table 23.3 one-heater/three-split row displays 8,717 kW, 30,702 m² and 6,657.97 kUSD/y. Which representation should be treated as the final/corrected result, or do they represent different network revisions?
4. **Capital-cost reproducibility:** Could you share the individual exchanger areas and annualized cost calculation underlying the Table 23.2/23.3 capital-cost totals? The published cost expression is area-dependent, so the aggregate area alone is not sufficient to reproduce the sum without the unit-by-unit area vector.
5. **HEN topology reproduction:** If available, could you share machine-readable match tables or network data for the final one-heater and two-heater scenarios, including hot/cold stream pairings, match duties, inlet/outlet temperatures, split fractions, exchanger areas, minimum approach constraints and any utility allocation?
6. **LP/grid details:** Could you provide the 32-band grid, the full LP formulation or variable/constraint export, and the mapping from the initial 153 generated units to the simplified networks?
7. **Benchmark provenance:** Please clarify which values are measured plant data, design/engineering estimates, computed targets or optimization outputs, and which simplifying assumptions distinguish this grass-roots case from actual operating data.
8. **Reuse permissions:** Please state the preferred citation and any rights or restrictions for research use, redistribution of transcribed tables, derived validation files and any supplied supplementary files.

An anonymized subset, correction note, spreadsheet or written answers to the discrepancy questions would already be valuable if the full model files cannot be shared.

Thank you for your time and for considering this request.

Kind regards,
[Researcher name]
[Institution / contact details]

## Audit context

- Aggregate balance from the published Table 23.1 entries closes at 0.00 kW; this does not remove row-level inconsistency in C4/C8/C10.
- Utility-cost arithmetic from Table 23.1 is 1,170.25209 kUSD/year and is consistent with the rounded 1,170 kUSD/year reported in Table 23.2.
- The annual heat-exchanger cost exponent is 0.6, as stated in the source text; an earlier repository README transcription of 0.62 was corrected.
- The two Figure 23.3 / Table 23.3 representations have been retained separately pending clarification.
- No request has been sent, no data have been received, and no contact was made through this workflow.
