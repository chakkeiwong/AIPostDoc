# BGS D349 Appendix I/J/K Constrained Source-Consistent Continuation Plan

Date: 2026-07-02

## Objective

Continue Appendix I/J/K mode-construction diagnostics only on source-consistent
parameter regions after D348. D349 tests whether the remaining D347 slopes can
be reduced while enforcing positive labor-supply curvature, positive shock-scale
parameters, and stationary/nondegenerate QE root geometry. If constrained
continuation fails, the result becomes a precise Appendix-route blocker for the
committee report.

## Starting Evidence

- D347 improved all I/J/K candidates but remained pre-sampler.
- D348 accepted the prior-boundary/source audit:
  - Appendix I/K require a constrained source-hypothesis node because `sig_l`
    became negative.
  - Appendix K still has active root-pair movement.
  - Appendix J can continue as ordinary pre-sampler mode construction, with
    Appendix J 2008Q3 keeping a positivity/far-prior guard on `sig_l`.
- D344 established that the root-to-AR(2) formula is legitimate and should not
  be replaced or accused.

## Evidence Contract

Question: Can source-consistent constrained continuation from D347 candidates
produce Appendix I/J/K candidates whose local cloud screen is ready for a
separate covariance/mode-certificate preflight?

Baseline/comparator:

- D347 candidates and final cloud rows.
- D348 source/prior-boundary route decisions.
- Live D305/D306/D308 package-local YAMLs only for setup and support.

Primary pass criterion for each seed:

- valid source-consistent warm start;
- complete constrained local cloud;
- finite rate at least `0.95` over evaluated cloud points;
- improving finite-cloud rate below `0.20`;
- best valid cloud gain below `1.0`.

Partial-success criterion:

- valid source-consistent warm start and material constrained improvement, with
  remaining constrained blockers recorded.

Veto diagnostics:

- source YAML/data/model edit;
- accepting negative `sig_l`;
- accepting nonpositive `sig_*` shock scale;
- accepting roots outside `(0, 0.995)` or root pairs closer than `0.002`;
- nonfinite base after the best source-consistent warm-start screen;
- treating local-cloud improvement as posterior/covariance/sampler readiness.

Explanatory diagnostics:

- warm-start screen for repaired `sig_l`;
- rejected-move ledger;
- per-round gain and remaining top constrained directions;
- root-gap and near-unit-root state;
- route decision for the next phase.

Nonclaims:

- D349 does not certify posterior mode, covariance, MCMC, Appendix I/J/K
  replication, final BGS truth, structural effects, or paper error.

Artifact preserving result:

- D349 package under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d349_appendix_ijk_constrained_source_continuation_2026_07_02/`.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D349 starts from D347 current candidates, not stale D341-only state. |
| proxy promotion | PASS: the cloud screen can only nominate a later covariance preflight. |
| hidden assumption | PASS: positive `sig_l` is treated as an economic/source-consistency guard, not a new posterior claim. |
| stale context | PASS: D344-D348 findings are explicitly inherited. |
| unfair comparison | PASS: constrained candidates are compared to their D347 starting points and reported as constrained, not as direct published-result replication. |
| artifact irrelevance | PASS: the warm-start, rejected-move, route, and candidate artifacts answer the next debugging decision. |
| stop condition | PASS: stop with pass, partial, or exact constrained blocker, not with a broad governance note. |

Audit verdict:

```text
D349_PLAN_AUDIT_PASS_CONSTRAINED_SOURCE_CONTINUATION
```

## Work Order

1. Build source-consistent warm starts from D347 candidates.
2. For I/K, screen positive `sig_l` repairs without editing the source YAML.
3. Run bounded constrained continuation with positive scale and root-geometry
   guards.
4. Write candidate artifacts, constrained cloud ledgers, phase result, node
   cards, and senior-PI readout.

## Allowed

- Package-local warm-start and candidate artifacts.
- Bounded pydsge likelihood/prior/kernel diagnostics.
- Source/code/YAML inspection.
- Reuse of D309 setup and D347 cloud scale evidence.

## Forbidden

- Source YAML/data/model edits.
- Dynare/pydsge covariance, posterior sampling, MCMC, counterfactuals, or
  Appendix table/figure replication.
- Paper-error or final BGS truth claims.
- Accepting constrained local-search success as publication-grade posterior
  evidence.

## Stop Conditions

- Stop with `D349_CONSTRAINED_CONTINUATION_PASS` if all seeds pass the
  constrained cloud screen.
- Stop with `D349_CONSTRAINED_CONTINUATION_PARTIAL` if at least one seed
  improves or receives a useful constrained blocker.
- Stop with `D349_CONSTRAINED_CONTINUATION_BLOCKED` if no seed can be evaluated
  from a source-consistent warm start.
