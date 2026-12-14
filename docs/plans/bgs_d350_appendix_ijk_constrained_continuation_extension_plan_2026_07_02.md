# BGS D350 Appendix I/J/K Constrained Continuation Extension Plan

Date: 2026-07-02

## Objective

Continue from the D349 constrained source-consistent candidates, preserving the
same guards, to determine whether Appendix I/J/K can approach a local cloud
screen suitable for a separate covariance/mode-certificate preflight. D350 must
not treat more log-posterior improvement as success unless the constrained
cloud screen improves enough.

## Starting Evidence

- D349 produced source-consistent candidates for all I/J/K seeds.
- D349 did not clear any cloud screen. Every seed accepted nearly all allowed
  round moves and stopped by `max_rounds_exhausted`, so the previous budget,
  not local exhaustion, was the immediate stop reason.
- Remaining top directions are interpretable persistence, nominal-shape,
  scale/curvature, CBL, and for K root-pair directions.

## Evidence Contract

Question: Does a larger constrained continuation from D349 candidates reduce
the constrained local cloud enough to nominate covariance preflight, or does it
show that the Appendix I/J/K route remains blocked by persistent ordinary/boundary
directions?

Baseline/comparator:

- D349 candidate JSONs, final cloud rows, and route matrix.

Primary pass criterion for each seed:

- final constraint check passes;
- complete constrained final cloud;
- finite rate at least `0.95`;
- improving finite-cloud rate below `0.20`;
- best valid cloud gain below `1.0`.

Partial-success criterion:

- material log-posterior gain from D349 and reduction in remaining best cloud
  gain or improving-cloud rate, with a next blocker ledger.

Veto diagnostics:

- source YAML/data/model edits;
- negative `sig_l`, nonpositive shock scales, nonstationary roots, or root gap
  below `0.002`;
- nonfinite base;
- incomplete final cloud;
- posterior/covariance/sampler/replication claims.

Explanatory diagnostics:

- accepted-move counts;
- final top directions and families;
- guard proximity (`sig_l`, root gaps, near-unit roots);
- comparison against D349 best gains and improvement rates.

Nonclaims:

- D350 does not certify posterior mode, covariance, sampler readiness, Appendix
  table/figure replication, structural effects, final BGS truth, or paper
  error.

Artifact preserving result:

- D350 package under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d350_appendix_ijk_constrained_continuation_extension_2026_07_02/`.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D350 starts from D349 constrained candidates and compares to D349 cloud metrics. |
| proxy promotion | PASS: continuation can only nominate covariance preflight; it cannot certify final results. |
| hidden assumption | PASS: all D349 constraints remain active and are written into the candidate artifact. |
| stale context | PASS: D344-D349 findings are inherited; root formula is not revisited as an alleged source error. |
| unfair comparison | PASS: D350 reports constrained diagnostic gains, not published-result replication. |
| artifact irrelevance | PASS: outputs directly answer whether to launch covariance preflight or preserve blockers. |
| stop condition | PASS: stop with pass, partial, or exact blocker ledger. |

Audit verdict:

```text
D350_PLAN_AUDIT_PASS_CONSTRAINED_CONTINUATION_EXTENSION
```

## Work Order

1. Load D349 candidates and summary metrics.
2. Run larger bounded constrained continuation with the same source-consistency
   guards.
3. Compare D350 cloud metrics against D349 metrics.
4. Write phase result, route matrix, candidates, and senior-PI readout.

## Allowed

- Package-local candidate artifacts.
- Bounded pydsge likelihood/prior/kernel diagnostics.
- Source/code/YAML inspection only as needed for interpretation.

## Forbidden

- Source YAML/data/model edits.
- Covariance, MCMC, posterior sampling, counterfactual, or Appendix output
  replication commands.
- Paper-error or final BGS truth claims.

## Stop Conditions

- Stop with `D350_CONSTRAINED_EXTENSION_PASS` if all seeds pass the constrained
  cloud screen.
- Stop with `D350_CONSTRAINED_EXTENSION_PARTIAL` if any seed materially
  improves or receives a useful precise blocker.
- Stop with `D350_CONSTRAINED_EXTENSION_BLOCKED` if no seed can be evaluated.
