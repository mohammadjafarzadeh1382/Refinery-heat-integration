# Raw source archive — immutable shared repository location

The original source ZIP is already committed at:

`datasets/raw-public-binaries/Ancillary-lab-data/TUM-continuous-distillation-2025/ContinuousDistillationData.zip`

This folder intentionally does not hold a duplicate copy. The archive was verified:
- Size: 3,563,071 bytes.
- MD5: `9d57e894374486e130ff9885cd741f7e`.
- SHA-256: `8076e5cec0c1137ab0902c305a2603a4c4ec672308db563ff9749a9b9a7a34ec`.
- ZIP CRC: passed; 98 members.

The original ZIP remains unchanged. The validator reads it from the shared archive path and writes only derived file inventories / QA profiles under `../validation/`.

Do not create a second ZIP or overwrite source files. If extracted CSV/YAML members are needed for a future modelling task, store exact copies in a clearly named extraction directory, record each member's source path and hash, and keep all normalized/filtered data in a separate derived directory.
