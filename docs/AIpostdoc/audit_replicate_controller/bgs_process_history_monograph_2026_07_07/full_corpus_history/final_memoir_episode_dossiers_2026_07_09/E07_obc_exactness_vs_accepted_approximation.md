# E07: OBC Exactness Versus Accepted Approximation

## Background

The lower-bound part of BGS raised a subtle methodological issue. Methods like
OccBin and efficient occasionally binding constraint approaches approximate
models with regime switches, finite horizons, and expected constraint spells.
They can be state-of-the-art practical tools while still failing exact
structural validation in particular finite-mask or effect-size tests.

## Chronology

The project initially treated OBC validation as a blocker to be solved
numerically. The senior PI reframed it: if the author's method and OccBin show
similar inexact behavior, that is evidence of a known limitation of the class,
not necessarily a bug in the author's implementation. The proper response is
to explain the mathematics, compare the author's method to OccBin, and state
why finite-horizon/perfect-foresight approximations cannot be exact in the
strong structural sense.

## Artifacts Inspected

- `M08_obc_lower_bound_exactness_and_approximation.md`
- `d318_headline_delta_summary.tsv`
- OBC/OccBin comparison notes in the D-series report lineage
- D447 OBC boundary discussion
- v29 OBC chapter and toy lower-bound explanation

## User Critique

The senior PI asked for more than a quick classification. The problem deserved
four to five pages of self-contained mathematical explanation, plus comparison
of the author's solution to OccBin, plus an explanation of why such methods
produce inexact behavior.

## Failure Mechanism

The agent initially treated exact OBC validation as either pass/fail. That is
too crude. For an approximation method, exactness failure can be expected,
accepted, or scientifically informative, depending on whether the failure
matches the method class and whether the effect-size interpretation remains
honest.

## Repair

The report should separate:

1. the exact constrained rational-expectations object;
2. the finite-horizon/perfect-foresight approximation;
3. OccBin-style piecewise-linear regime logic;
4. the author's efficient OBC implementation;
5. exactness tests that fail for the class;
6. practical acceptance criteria for published-style analysis.

## Lesson

Accepted approximation is not hand-waving, but it must be labeled as
approximation. Exact structural validation and practical method validation are
different claims.

## Design Implication

The controller needs a `method_class_boundary` field. A failed exactness test
should ask whether the closest accepted method class fails similarly before
declaring a code bug or paper error.

## Falsifier

If an exact solver or exact analytical result later shows the author's method
deviates in a way OccBin does not, the accepted-approximation classification
would need revision.

## Deep Substrate Merge For V32/V33

The deep substrate turns the OBC discussion from a quick excuse into a method
boundary.

- `deep_episode_dossiers/M08_obc_lower_bound_exactness_and_approximation.md`
  records repeated exactness and timing-shift attempts, plus the senior-PI
  reframing that comparable OccBin-family inexactness should be documented as
  a method-class boundary.
- `deep_episode_dossiers/M11_published_figures_tables_and_counterfactual_replay.md`
  records that figure/counterfactual replay must not be promoted to exact
  structural validation.
- `deep_episode_dossiers/M03_d447_final_committee_report_and_final_audit.md`
  records D447's restricted OBC boundary and nonclaim preservation.

For V32, E07 supports the lower-bound chapter and the
`REQ_APPROXIMATION_VERSUS_EXACTNESS_LEDGER` controller requirement. A final
memoir expansion should keep the self-contained toy OBC explanation but add
more concrete comparison wording from the D447 OBC boundary.
