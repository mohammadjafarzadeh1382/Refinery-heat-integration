# Enhanced literature variant – Case 6 in PINCHCO comparison study

Source: *Benchmark Solutions for Literature Problems*, section 6, Table 6.1 (PDF p.38).
PDF: https://pinchco.com/images/site/benchmarksolutionsforliteratureproblems.pdf

This is the richer version of the same 3H3C stream set already archived in this folder as Case 22 Example 1. Temperatures and heat duties are unchanged, but Table 6.1 provides two stream-specific shift columns (ATM and Crisscross), source-reported mCp and different U*f values. The two versions are complementary parameterizations of the same underlying process-stream system, not independent datasets.

## Stream data
- H1: mCp 20 kW/K; H2: 80; H3: 1075.
- C1: 25 kW/K; C2: 30; C3: 80.
- Both shift methodologies are preserved separately: `shift_ATM_K` and `shift_Crisscross_K`.
- Utility annual prices: heating 130 and cooling 30 USD/(kW·year).
- Exchanger cost formula: 8600 + 670·A^0.83 USD/year; plant lifetime 10 years, discount rate 15%.

## Source-reported interpretation
The source identifies a threshold situation with no heating or cooling required. It discusses composite curves, pinches caused by H2 and alternative designs with/without shell-and-tube Ft correction. For network synthesis it compares five- and six-unit designs and reports costs and areas in Table 6.2.

## Use
Use this enriched version when the algorithm requires stream mCp or compares shift methods. Do not mix its U*f, utility prices or shift values with the older Case 22 Example 1 utility set. This is a literature benchmark, not a refinery plant measurement dataset.
