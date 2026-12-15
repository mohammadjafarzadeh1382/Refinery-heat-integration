# EPA public-file recovery attempt

HTTP results from the GitHub Actions runner. Only signature-validated original XLSX/PDF/ACCDB responses count as downloads.

- **component2-all-pollutants.accdb**: failed; HTTP 200; 597,458,944 bytes; SHA256 n/a. HTTP 200 but file signature is not expected XLSX/PDF/ACCDB; discarded
- **component2-hap-only.accdb**: failed; HTTP 403; 0 bytes; SHA256 n/a. HTTP 403
- **component3-summary.xlsx**: failed; HTTP 403; 0 bytes; SHA256 n/a. HTTP 403
- **component4-fcc-summary.xlsx**: failed; HTTP 403; 0 bytes; SHA256 n/a. HTTP 403
- **component4-delayed-coker-summary.xlsx**: failed; HTTP 403; 0 bytes; SHA256 n/a. HTTP 403
- **component4-catalytic-reformer-summary.xlsx**: failed; HTTP 403; 0 bytes; SHA256 n/a. HTTP 403
- **component4-hydrogen-plant-summary.xlsx**: failed; HTTP 403; 0 bytes; SHA256 n/a. HTTP 403
- **component4-sulfur-recovery-summary.xlsx**: failed; HTTP 403; 0 bytes; SHA256 n/a. HTTP 403
- **component4-cooling-water-summary.xlsx**: failed; HTTP 403; 0 bytes; SHA256 n/a. HTTP 403
- **component4-fuel-gas-summary.xlsx**: failed; HTTP 403; 0 bytes; SHA256 n/a. HTTP 403
- **component4-wastewater-summary.xlsx**: failed; HTTP 403; 0 bytes; SHA256 n/a. HTTP 403
- **refx-phd-thesis.pdf**: failed; HTTP 522; 0 bytes; SHA256 n/a. HTTP 522
- **eu28-industrial-process-waste-heat.xlsx**: downloaded; HTTP 200; 83,341 bytes; SHA256 c56926845ace97657d116f5aea2dd0a1c6b36fbd5e6a0a14a8f947c20b3eea8e. Original bytes preserved

Only valid original XLSX/PDF/ACCDB files are accepted. Large ACCDB files are staged for a GitHub Release, not committed as ordinary Git blobs.
