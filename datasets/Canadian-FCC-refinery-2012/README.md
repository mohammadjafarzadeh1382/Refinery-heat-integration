# FCC refinery heat-recovery and Pinch case – Natural Resources Canada (2012)

## Source
Natural Resources Canada, CanmetENERGY, *Energy Recovery at a Fluid Catalytic Cracking (FCC) Unit*, 2012.
- Official PDF: https://publications.gc.ca/collections/collection_2013/rncan-nrcan/M154-60-2-2012-eng.pdf
- Source PDF pages: printed pp. 9–12 and 15–18; Table 1 on printed p.11; Table 4 on printed p.17.
- The example is based on an existing 35,000 BPD FCC unit and includes a hot feed from a crude unit, a cold tank feed, fractionator pumparounds and product coolers.

## Archived data
- `processed/exchanger-services.csv`: all 15 Table 1 equipment rows with hot/cold sides, stream temperatures, duties, and process/utility classifications from the table shading.
- `processed/utility-targets.csv`: Table 4 existing and target utility duties, process/utility ΔTmin values and energy-price data.
- `processed/operating-and-economic-inputs.csv`: furnace efficiency, on-stream hours, capacity and utility prices.

## Important data extraction correction
The source identifies an existing physical feed-mixing issue: hot feed at 182°C and cold tank feed at 125°C mix before E1. The source recommends representing them separately as E1A (hot feed 182→274°C) and E1B (tank feed 125→274°C). Their combined duty equals the original mixed-feed preheater duty. These separate rows are preserved exactly as the source's final data set; do not merge them back into one mixed stream during targeting without explicitly modelling the mixing correction.

The table shading distinguishes process data from utility data. Fired heater H1 is a hot utility; steam generation, air and cooling water are utility sinks. Process-to-process matches include E1A, E1B, E5 and E7. Other rows exchange process heat with utilities.

## Source-reported targets
For process ΔTmin=30°C, steam and cooling water ΔTmin=10°C, and air-cooling ΔTmin=15°C:
- Furnace duty falls from 20.3 MW to 11.1 MW, a 9.2 MW (45%) target reduction.
- Annual target saving is CAN$1.641 million.
- 17 barg steam generation remains on target at 18.4 MW.
- Air cooling target rises from 20 MW to 32 MW.
- Cooling-water duty falls from 27.5 MW to 6.3 MW.

The selected retrofit design in the publication achieves less than the theoretical target. This distinction must be retained when benchmarking an optimization method.

## What this dataset is and is not
This is a plant-based FCC refinery Pinch study using simplified extended data from an existing unit. It is not a full historian export. The source does not publish mCp values in Table 1; therefore no mCp has been invented or inferred here. Since the exchanger-service table includes process-to-utility and utility-to-process rows, it should not be treated as a flat hot/cold stream table without a consistent utility representation.

## Reuse and attribution
This is a Government of Canada publication. Its front matter states that the information may be reproduced for personal or public non-commercial purposes without permission, provided due care is taken to ensure accuracy and the complete title and author organization are cited, and the copy is identified as reproducing the official Government of Canada work without endorsement. Commercial reproduction requires written permission. This repository's extraction is for non-commercial research. See `REUSE-AND-ATTRIBUTION.txt`.
