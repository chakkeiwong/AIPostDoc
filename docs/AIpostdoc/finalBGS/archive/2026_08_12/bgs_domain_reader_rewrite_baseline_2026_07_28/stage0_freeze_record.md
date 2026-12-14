# Stage 0 Freeze Record

Date: 2026-07-28
Plan: `docs/plans/bgs_gaps_2_10_section_repair_and_no_regression_program_2026_07_28.md`
Plan review: `docs/plans/reviews/bgs_gaps_2_10_section_repair_program_fresh_codex_review_round_02_2026_07_28.md`

## Bound Artifact

The protected reader baseline is the 452-page PDF and the 17-file active TeX
graph under `bgs_domain_reader_rewrite_2026_07_28/`. The exact hashes and
dependency list are in `dependency_manifest.json`. A clean `/tmp` rebuild
produced the same 452 pages and 7,623,882-byte output as the stored baseline
PDF. The stored PDF hash is `c1b914cc972547332e77cb55de5be83e08992a4109321b2380fa9bc03786de2b`.

The TeX graph uses conditional marker-bounded self-inclusion for the Part II,
Part III, Part V, and archive slices. The manifest records those marker pairs;
the source file must not be treated as a simple one-pass static document when
reconciling protected equations.

## Baseline Diagnostics

- Static whole-document inventory: 262 structural units and 457 displayed equation nodes.
- Existing reader audit: 507 reader-facing units, including explicit no-finding rows.
- Active figures: 27 external PNGs, all present and hash-bound in the manifest.
- Existing surface inventory: 233 unlabeled and 224 labeled equation nodes in the static route.
- The clean rebuild records first-pass cross-reference warnings because this
  document relies on the normal multi-pass LaTeX cycle. Underfull boxes in
  dense tables are baseline rendering diagnostics, not evidence that prose is
  readable or unreadable.

## Scientific Boundary

The authoring pass may clarify, stage, and derive source-compressed algebra. It
may not select a live BGS specification, silently repair a source/code conflict,
promote an approximation to an exact solution, or change the scientific
verdict. Where a source equation and a code witness disagree, both remain
visible as named specifications and the report states what evidence would
decide between them.

## Release Rule

No late summary or technical block may be suppressed until its unique premises
have a verified reader-facing destination before the single verdict. The
reader-facing derivations of filtering, observables, parameter transforms,
priors/Jacobians, derived parameters, covariance transformations, and matched
likelihoods are required in Chapters 17--19; appendices may retain exhaustive
implementation records only after those derivations exist.
