# QA report — immutable public-source binary archive

**Audit date:** 2026-12-17  
**Scope:** repository inventory and acquisition manifest; this report does not re-hash binary payloads through the text-only GitHub file interface.

## Manifest reconciliation
- Manifest rows / source attempts: 25.
- Successful downloads recorded in manifest: 22.
- Failed attempts: 3.
- Sum of manifest byte counts for successful downloads: 163,089,034 bytes.
- The directory tree contains 22 binary objects plus README.md, ACQUISITION-MANIFEST.csv and this QA report.
- The successful paths comprise 15 EPA binaries, six refinery publication PDFs and one TUM laboratory archive.
- Failed attempts remain failed and are not represented as acquired. Large Component 2 ACCDB files and author-only historian datasets remain outside this archive.

## Integrity and rights boundary
The manifest records source URL, status, byte count, SHA-256, HTTP status and reuse notes. Prior acquisition workflows report checksum verification for their exact run; this present audit reconciles manifest counts and byte totals only. It does not claim a fresh binary re-hash on the current commit.
Original binaries must remain unchanged. Review source-specific licence/terms before redistribution or transformation; CBI and private plant historian exports are excluded. The TUM archive is laboratory data, not refinery historian data.

## Disposition
**ACCEPTED** as an immutable source-binary archive according to the manifest and previously recorded integrity checks.  
**OPEN** for fresh binary-level hash verification when a byte-accessible checkout/runtime is available, and for unresolved source acquisitions.
