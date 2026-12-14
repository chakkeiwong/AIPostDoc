# BGS D356 Appendix K Source-Guarded Continuation Plan

Date: 2026-07-02

## Objective

Run a bounded Appendix K-only continuation from D355's finite source-root
projected candidates, while enforcing source-root anchor bands and positive
source guards at every trial. D356 decides whether Appendix K can move from
source-compatible projection to a credible pre-covariance mode candidate, or
whether the remaining CBL/persistence directions are a persistent blocker for
the committee report.

## Starting Evidence

- D355 repaired the D354 guard bug: old `gap_below_0.01` guard is absent.
- D355 finite source-root projected K candidates exist.
- Best projected likelihood candidate:
  `published_named_roots_sigl_0.1`, lprob `-1419.6221`, best cloud gain
  `2.4736`, improving-cloud rate `0.5`.
- Best projected cloud candidate:
  `published_named_roots_sigl_0.25`, lprob `-1420.4661`, best cloud gain
  `2.4735`, improving-cloud rate `0.4906`.
- Remaining top directions are `sig_cbl`, `rho_i`, `rho_u`, and other
  persistence/scale directions.

## Evidence Contract

Question: Can Appendix K source-root projected candidates be improved into a
locally stable pre-covariance candidate without leaving source-root anchor
bands or violating source guards?

Baseline/comparator:

- D355 source-root projected K candidates and clouds.
- D350 unconstrained K constrained-continuation candidate.

Primary pass criterion:

- complete final deterministic cloud;
- finite-cloud rate at least `0.95`;
- improving-cloud rate below `0.20`;
- best cloud gain below `1.0`;
- roots remain within source-anchor bands;
- `sig_l` and all `sig_*` scales remain positive.

Partial-success criterion:

- material improvement in best cloud gain or improving-cloud rate with exact
  remaining top directions and source-guard status recorded.

Veto diagnostics:

- source YAML/data/model edits;
- trial leaves source-root anchor bands;
- nonpositive scale or below-floor `sig_l`;
- nonfinite base candidate;
- incomplete final cloud due to budget;
- covariance, MCMC, posterior, or Appendix replication attempt.

Nonclaims:

- D356 is not posterior mode, covariance matrix, sampler readiness, Appendix K
  table/figure replication, final BGS truth, paper-error proof, or committee
  submission certification.

Artifact preserving result:

- D356 package under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d356_appendix_k_source_guarded_continuation_2026_07_02/`.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D356 starts from D355 repaired source-compatible candidates, not D354's false blocker. |
| proxy promotion | PASS: even a cloud pass only nominates covariance/mode-certificate preflight. |
| hidden assumption | PASS: source-root anchor bands are explicit and checked post-run. |
| stale context | PASS: D355 artifacts are required inputs. |
| unfair comparison | PASS: D350 is used as a comparator, not as a promoted target. |
| missing stop condition | PASS: pass, partial, source-guard blocker, or execution blocker. |
| artifact irrelevance | PASS: output directly decides whether K remains an active debug lane. |

Audit verdict:

```text
D356_PLAN_AUDIT_PASS_APPENDIX_K_SOURCE_GUARDED_CONTINUATION
```

## Source Guards

- Root anchor bands:
  - `rootb1`, `rootb2`: between `0.890` and `0.898`;
  - `rootk1`, `rootk2`: between `0.884` and `0.901`;
  - minimum root-pair gap `0.003`.
- `sig_l >= 0.05`.
- all `sig_* > 1e-8`.
- no source YAML/data/model edits.

## Work Order

1. Load the D355 K candidates `published_named_roots_sigl_0.1` and
   `published_named_roots_sigl_0.25`.
2. Evaluate each candidate under the D309 pydsge setup.
3. Run bounded source-guarded coordinate continuation using D350 proposal
   scales.
4. Reject every move that violates source-root, positivity, or `sig_l` guards.
5. Produce final deterministic clouds, route matrix, candidate artifacts, node
   cards, phase result, and senior-PI readout.

## Allowed

- Package-local candidate variants and scripts.
- Bounded pydsge likelihood/prior/objective evaluations.
- Deterministic final cloud diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, covariance, posterior, MCMC, counterfactual, or Appendix
  output replication commands.
- Final BGS truth, paper-error, or committee-submission claims.

## Stop Conditions

- Stop with `D356_APPENDIX_K_SOURCE_GUARDED_CONTINUATION_PASS` if a candidate
  passes the cloud gate and all guards.
- Stop with `D356_APPENDIX_K_SOURCE_GUARDED_CONTINUATION_PARTIAL` if bounded
  continuation improves but still fails cloud gate or remains blocked by
  source-guarded CBL/persistence directions.
- Stop with `D356_APPENDIX_K_SOURCE_GUARDED_CONTINUATION_BLOCKED` if no start
  candidate can be evaluated or source guards make the continuation infeasible.
