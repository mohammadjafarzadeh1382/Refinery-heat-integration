# QA report — open industrial Historian source register

**Audit date:** 2026-12-17  
**Scope:** source discovery, metadata and acquisition status register only; no plant data are stored in this folder.

## Classification controls
The register deliberately separates refinery DCS, non-refinery industrial Historian, oil-well time series, access-gated platforms and large public archives. It must not be treated as a collection of acquired files.
- Motor Oil Greece: refinery compressor DCS source identified; local raw workbook not mirrored; licence must be checked.
- Arab Potash: ABB 800xA Historian source identified; non-petroleum process; record-level licence must be verified before mirroring.
- Aker BP/Cognite: access-gated live industrial source; exports governed by platform terms.
- Petrobras 3W: timestamped offshore well data; real instances must be separated from simulated/drawn instances; not refinery HEN data.
- Equinor Volve: large multi-file offshore archive; select relevant operational time-series components and retain source licence.
- Other register entries must be evaluated using the same evidence/rights gates.

## QA result
- Register is discovery metadata, not raw Historian data.
- A source URL or public article does not establish a local binary, permission to redistribute, or suitability for refinery heat-exchanger validation.
- Do not count non-refinery equipment channels as refinery stream measurements.
- Do not download large archives wholesale without a scoped manifest and licence check.

## Disposition
**ACCEPTED** as an acquisition lead register.  
**NOT ACCEPTED** as raw-data evidence or independent industrial validation.
