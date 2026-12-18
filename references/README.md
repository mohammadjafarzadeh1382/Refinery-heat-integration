# Central reference library

This directory is the canonical bibliographic home for sources used in the manuscript and research-management documents.

## Files
- `references.bib`: BibTeX records with stable DOI identifiers.
- `references.csv`: machine-readable source register, including verification and evidence-use status.
- `CITATION-MAP.md`: maps manuscript claims and dataset lineages to stable BibTeX keys.
- `SCREENING-LOG-2026-12-18.md`: concise literature-screening notes and claim boundaries.

## Mandatory citation workflow
1. Assign each source a stable key (author-year or a short unique key).
2. Verify title, author list, year, journal/book, volume/issue/pages/article number and DOI against the publisher or authoritative index.
3. Record what was actually inspected: metadata only, abstract, full text, supplementary files, or raw data.
4. Distinguish a paper that describes an industrial case from a publicly downloadable dataset. A real refinery case does not imply public access to its historian data.
5. Link every manuscript claim to one or more keys in `references.bib`; do not cite a source for claims it does not support.
6. Keep unverified or incomplete records explicitly marked; do not silently promote them to verified.
7. Do not copy publisher PDFs into this repository unless redistribution rights permit it. Store DOI/landing-page links and permitted metadata instead.

## Citation style
The manuscript may later adopt the target journal's required style. Until then, use author–year citations in prose and retain DOI links in the bibliography. Final formatting must not change source identity or evidence classification.

## Evidence-status vocabulary
- `metadata_verified`: bibliographic fields checked against publisher/authoritative record.
- `abstract_reviewed`: abstract inspected; full methods/data not yet audited.
- `full_text_reviewed`: full article inspected.
- `supplement_reviewed`: supplementary files inspected.
- `data_downloaded_and_audited`: actual source data obtained and independently checked.
- `metadata_incomplete`: at least one key bibliographic field remains unresolved.

A reference can be bibliographically verified while its underlying dataset remains unavailable.
