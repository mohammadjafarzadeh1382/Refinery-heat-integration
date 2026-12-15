# Azzawiya/Zawiya case relationship and anti-duplication crosswalk

**Review date:** 2026-12-16

This note prevents different publications and process units from being accidentally merged or counted as independent refinery sites.

| Repository folder | Published scope | Relationship to this 2026 exergy case | Handling |
|---|---|---|---|
| `datasets/Azzawiya-refinery-CDU-exergy-2026/` | ARC CDU crude preheat train; six process-to-process exchangers; 312,500 kg/h crude; HEN 15→223°C | Current case | Keep as its own case/version |
| `datasets/Zawiya-refinery-CDU-2022-Rahouma/` | Zawia Oil Refining Plant atmospheric CDU; nine published streams (six hot, three cold); 2022 source table | Possible same broader refinery/site under spelling variants, but no verified proof of same CDU, unit train, data collection date or campaign | Keep separate; do not call independent refinery/site; require unit/tag/time crosswalk before merging |
| `datasets/Zawia-refinery-2026/` | Zawia catalytic naphtha reforming unit; three hot and four cold streams | Different process unit from CDU preheat train | Keep separate process unit; do not merge into CDU stream network |

## Crosswalk evidence

The 2026 paper attributes the current case to Azzawiya Oil Refining Company (ARC), Libya, and states that author Mohamed A. A. Maghtuf is affiliated with ARC's Technical Department. The 2022 Rahouma paper describes an atmospheric CDU at the Zawia Oil Refining Plant with 120,000 BPD stated plant/unit capacity. Both names may refer to the same broader refinery, but the 2026 article does not cite the 2022 stream table or explicitly identify the CDU unit tag as the same asset.

The 2026 case contains six hot-side exchanger services matched to one crude stream, while the 2022 file contains six hot streams and three cold streams. Different stream counts and temperature intervals indicate different dataset boundaries; they do not by themselves prove either a distinct CDU or an updated campaign.

## Decision
- Preserve every publication's original table and values.
- Do not average or merge the 2022 and 2026 stream records.
- Do not count the two studies as two independently confirmed refinery sites until an asset/unit/date crosswalk is obtained.
- Keep the 2026 naphtha reforming unit distinct from both CDU datasets.
