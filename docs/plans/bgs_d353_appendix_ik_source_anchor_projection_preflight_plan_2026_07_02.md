# BGS D353 Appendix I/K Source-Anchor Projection Preflight Plan

Date: 2026-07-02

## Objective

Run a bounded source-anchor projection preflight for Appendix I and Appendix K
after D352. D353 tests whether the D350 candidates can be moved toward the
published/source root anchors and required source guards while remaining finite
and locally diagnosable. This decides whether further I/K runtime debugging is
legitimate or whether I/K should be preserved as source/model blockers in the
committee report.

## Starting Evidence

- D352 Appendix I route:
  `source_anchor_projection_required_before_more_runtime`.
- D352 Appendix K route:
  `continue_only_with_tight_source_guards`.
- D350 I/K candidates are finite but fail the constrained cloud gate.
- D344 root anchors:
  - Appendix I bond `(0.883, 0.899)`, capital `(0.891, 0.872)`;
  - Appendix K bond `(0.896, 0.892)`, capital `(0.899, 0.886)`.

## Evidence Contract

Question: Are there package-local source-anchored I/K candidate variants that
remain finite and have enough local-cloud behavior to justify another bounded
debugging phase?

Baseline/comparator:

- D350 Appendix I and Appendix K candidates and D350 cloud metrics.
- D352 source-plausibility route decisions.
- D344 official root anchors.

Primary pass/route criterion:

- A projected variant must pass static source guards, have finite lprior, llike,
  and lprob under the same D309 pydsge object, and complete a deterministic
  one-dimensional cloud.
- A variant may nominate a successor continuation only if finite-cloud rate is
  at least `0.95`, best cloud gain is finite, and the remaining improving
  directions are not dominated by the same source-inconsistent issue that D352
  vetoed.

Veto diagnostics:

- source YAML/data/model edits;
- negative or below-floor `sig_l`;
- roots outside the stationarity guard;
- root pair gap below the declared guard;
- nonfinite base objective;
- incomplete deterministic cloud when enough evaluation budget was reserved.

Explanatory diagnostics only:

- lprob loss/gain versus D350 center;
- cloud best gain and improving-cloud rate;
- named versus swapped root-anchor labels;
- `sig_l` grid comparison.

Nonclaims:

- D353 is not a posterior mode, covariance matrix, MCMC, Appendix table/figure
  replication, paper-error proof, final BGS truth, or committee-submission
  certification.

Artifact preserving result:

- D353 package under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d353_appendix_ik_source_anchor_projection_preflight_2026_07_02/`.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D353 starts from D350 candidates and D352 route decisions. |
| proxy promotion | PASS: finite projected variants can only authorize another pre-sampler continuation; they cannot certify posterior readiness. |
| unfair comparison | PASS: root anchors are used as projection screens, not as proof that the local or published result is true. |
| missing stop conditions | PASS: routes are projected-continuation nominated, source/model blocker preserved, or runtime blocked with exact error. |
| hidden assumption | PASS: named and swapped root-label variants are both tested because root labels can be ambiguous. |
| stale context | PASS: D344/D350/D352 artifacts are required inputs. |
| artifact irrelevance | PASS: result directly determines whether D354 should run K continuation or report integration. |

Audit verdict:

```text
D353_PLAN_AUDIT_PASS_SOURCE_ANCHOR_PROJECTION_PREFLIGHT
```

## Work Order

1. Load D350 I/K candidates and D350 summary metrics.
2. Create package-local source-anchor variants:
   - current D350 candidate;
   - named published-root projection;
   - swapped-label published-root projection;
   - Appendix I root projections crossed with a small positive `sig_l` grid;
   - Appendix K root projections with tighter root-gap guard.
3. Evaluate each variant under the D309 pydsge setup path.
4. Run deterministic clouds only for the best finite source-guard variants per
   seed, preserving evaluation counts and nonclaims.
5. Write variant screen, cloud diagnostics, route matrix, node cards, phase
   result, and senior-PI readout.

## Allowed

- Package-local scripts, outputs, and candidate JSON/NPZ files.
- Bounded pydsge likelihood/prior/objective evaluations.
- Deterministic one-dimensional cloud diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, posterior, MCMC, covariance, counterfactual, or
  Appendix-output replication commands.
- Final paper-error, final BGS truth, or committee-submission claims.

## Stop Conditions

- Stop with `D353_SOURCE_ANCHOR_PREFLIGHT_ACCEPTED` if both seeds receive
  explicit route decisions.
- Stop with `D353_SOURCE_ANCHOR_PREFLIGHT_BLOCKED` if required inputs are
  missing or neither seed can be evaluated.
