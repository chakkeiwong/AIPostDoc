# Content preservation and consolidation dispositions

Comparator: frozen integrated_v16, 554 pages, SHA256
`b2608759edba4eb272a3161f5a063adff8a741e27bcd77380bd82b3051a6a7d0`.
Candidate: frozen monograph_v7, 529 pages, SHA256
`75986b7f9a149f68f8e670cabea61106e655e25502f77251055a4149d68a2578`.

`body_delta.patch` is the actual source comparison; `body_delta.json` binds
the 22 changed source files to the frozen versions. This includes moved
blocks and changes to files containing inactive inherited text. Line counts
are navigation aids, not a measure of new argument or proof of preservation.
The existing August and October deliveries are preserved.

## Equation and citation accounting

`preservation_checks.json` compares the compiled auxiliary records. All
cited-key and bibliography-key sets are unchanged. No non-equation,
non-visual label was removed. Of 61 removed equation labels, 52 have explicit
redirects in `consolidated_label_map.json`; nine represented multi-equation
groups now taught in their component derivations. Every destination exists.
Every redirect to an equation has a matching printed number and equation
anchor. The final reference correction adds one removed alias relative to
the v4 accounting; it removes no mathematical expression.

The nine group dispositions are substantive mappings, not aliases to a
convenient single equation:

| Removed group | Retained content in Chapter 14 |
|---|---|
| `bgs-ar1-macro-list` | Individual source-order risk-premium, technology, policy and investment-shock processes C.86, C.87, C.89 and C.90. |
| `bgs-linear-direct-holdings` | Separate capital and bond spread first-order conditions, with their local linearization. |
| `bgs-linear-purchase-identities` | Both asset-clearing residuals C.82–C.83 and both annualized-GDP measurement conversions C.84–C.85. |
| `bgs-linear-shadow-values`, `bgs-paper-c72-c74-restated` | Each of the three shadow-value expansions C.72–C.74, following its level relation and product rule. |
| `bgs-post-c96-observables-expanded` | Growth plus trend, actual policy rate plus its mean, spread plus its mean, and both CBL/CBLoans identities. |
| `bgs-shock-processes` | All eleven laws retained at their local receivers: macro AR(1), spending/technology loading, markup ARMA, divertibility AR(1), purchase AR(2), and additive liquidity. Companion states, covariance and generic fifteen-state qualification remain. |
| `bgs-yaml-helper-witness` | Three spreads, bank leverage including `N_Y`, growth differences and the historical aggregate-QE expression. The latter now explicitly requires common units and gives the quarterly/annualized conversion. |
| `bgs-yaml-observable-witness` | The same complete historical observation map, with the code/source rate-name dictionary and percentage-unit conventions. |

Exact destination labels and printed pages are in the JSON record. The
central reviewer compared the source families and then read the consolidated
chapter in order; see `central_consolidation.md` and
`central_revised_review.md`. The review found no loss of the unique content
identified in that map. This is not an independent rederivation of every
unlabelled display in the manuscript.

## Removed visual placements

The fifteen removed visual labels belong to orientation diagrams, not data
plots or numerical findings. Their definitions were inspected in the frozen
visual catalogue. The catalogue remains in the source bundle.

| Placements | Substantive point and disposition |
|---|---|
| P034 | Coordinate rank versus economic validity: retained and expanded through the state/control matrices and rank example in Chapter 11. |
| P037 | Household/firm → bank → policy → observation ordering: embodied in the Chapter 12 progression and closing economic argument. |
| P089 | Replay, matched-system comparison and exact regime validation can have different verdicts: retained beside the evidence and in Chapter 21's synthesis. |
| P178, P180 | Financial-row scales and fiscal/measurement progression: retained with the C.69–C.85 derivations. |
| P181–P183 | Disturbance receivers and different AR/ARMA memory: integrated into one C.86–C.96 sequence with actual companion equations. |
| P184 | Flexible allocation, helpers, observations and coefficients complete the system: retained in the post-C.96 closure derivation. |
| P186–P188 | Candidate-branch orientation: replaced by Chapter 16's dated joint calculations; Chapter 15 retains the source/code alternatives. |
| P191 | Bank-held versus total entrant assets: retained in the explicit wealth and capacity comparison, with historical hybrid distinguished. |
| P192 | Installation and capital-payoff dates: retained in the capital clock and its propagation calculation. |
| P247 | Input/calculation/diagnostic/conclusion taxonomy: removed as a generic opening; the actual inference distinctions are taught through the scalar-to-vector-to-density argument. |

## Mathematical and historical distinctions preserved

Chapter 14 now has one continuous source-order lesson instead of repeated
full tours. Chapter 16 uses those results to calculate joint effects before
its lookup material. Chapter 21 places its capital-clock, compatibility,
excluded-root and regime-margin examples beside the findings they explain.
Their detailed maps are `ch16_consolidation.md`,
`ch16_post_consolidation_review.md`, and `ch21_consolidation.md`.

The checked consolidations retain the C.75 steady multiplier, negative
conditional lagged real-rate term and mean-zero valuation news; the historical
YAML's existing negative sign; source bank-held entrant assets versus the
historical hybrid and full-total comparator; C.79's positive current price
term versus the expected future spread; C.57's printed `h gamma` versus the
primitive-consistent `h/gamma`; and the distinct source/YAML liquidity fixed
points. Literal erroneous source rows remain distinct from their corrections.

The D38 compatibility repair is not a density-equivalence proof. D140's
2,000-draw replay keeps the zero-flag baseline/final paths and the two
intermediate paths with eight flags each. The 145/74/16 regime populations
remain distinct. Appendix J Q2/Q3, Appendix K identification and Appendix L
closure retain their unresolved status. Historical computations are still
computations of their named historical systems, not runs of the complete
corrected model.

The substantive `sigma_c` correction is documented against the primary BGS
extract at lines 264–265, 1782–1790 and 1878–1882. This repairs a false
parameter description while retaining the actual figure and numerical
results. The revised statistical chronology also withdraws invalid recovery
interpretations without deleting the reported historical numbers.

The reviews and comparison support preservation of the inspected scientific
content and a material explanatory change. They do not complete the original
universal per-equation/source rubric. Its baseline 812-unit / 1,462-equation
ledger remains pending at that finer level; those rows have not been marked
passed on the strength of page reading or label accounting.

The final v6-to-v7 edit replaces one false backward reference with a local
valuation reminder. All compiled label, citation and bibliography records
are identical across those versions; the only changed PDF pages are 201–202.
Their final rendered inspection is recorded in `root_final_regression.md`.
