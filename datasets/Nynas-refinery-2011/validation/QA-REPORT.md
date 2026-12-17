# Nynas refinery 2011 — reproducible stream transcription QA

- Generated UTC: 2026-12-17T03:04:12+00:00
- Source: Gunnarsson and Magnusson (2011), Table 5, printed page 22.
- Table 5 rows: 22; original labels 15 Hot / 7 Cold.
- Normalized process roles: 16 hot / 6 cold; stream 9 is provisional and original label remains Cold.
- Canonical store: 223 total rows, including 22 Nynas rows; one-to-one ID/value crosswalk passed.

## Sensible-duty consistency screen

- Eligible rows: 18; excluded phase-change rows: 5B, 10B, 11B; excluded source-derived CP row: 8.
- Relative discrepancy >1%: 9 rows (10A, 10C, 11A, 11C, 12, 1B, 2, 4, 9).
- Relative discrepancy >5%: 3 rows (10C, 11A, 11C).
- This is an arithmetic consistency screen using published flow and Cp values; not independent raw measurement validation.
- HYSYS-derived stream segments remain marked as simulated, not direct Historian measurements.

## Stream 9 source conflict

- Table 5 labels VD gas as Cold, with 110→45°C and signed Q=-83 kW.
- Figure 14 depicts the stream as a red/hot line; temperature decreases and signed duty is negative.
- Canonical role is provisionally hot_process for thermodynamic consistency, while original Table 5 label remains unchanged.

## Provenance and source-period limitations

- Segments 5A/5B/5C, 10A/10B/10C and 11A/11B/11C are associated with Aspen HYSYS condensing-curve simulations.
- 5B, 10B and 11B are phase-change/condensing intervals, excluded from sensible mCpΔT screening.
- Segment 8 specific heating value is derived from process energy balance, not independent Cp.
- The thesis describes average process data collected from 5 May until August 2010 and says the 160/220 mode was active about 65% of operating time; the uncertainty discussion also refers to averaging one summer month and one mode. Treat rows as published averages for a selected condition, not a time series or unequivocal four-month average.
- No raw PI historian export, timestamps, uncertainty bounds or longitudinal fouling/cleaning data are archived.

## Disposition

Accepted as a published refinery distillation-area stream case for Pinch/classification/parser testing, with source-role, provenance and arithmetic review flags. Not raw Historian data, not a time-series dataset and not evidence for fouling/cleaning dynamics.

Source Table 5 SHA-256: 48f6997a9f98d7363101df88f67d60df28a1b7c3c1f1689a14c104f1d00fedab
Canonical store SHA-256: f3ee37dcae928df027b993980801c071f33e952e8ca905fc738b90e48f350f11
