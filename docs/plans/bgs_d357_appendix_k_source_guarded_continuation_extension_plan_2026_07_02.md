# BGS D357 Appendix K Source-Guarded Continuation Extension Plan

Date: 2026-07-02

## Objective

Continue Appendix K from the D356 source-guarded package-local candidates and
classify whether the remaining `sig_cbl`/persistence slopes are decaying toward
a pre-covariance candidate or persist as a source/model blocker. D357 remains
pre-sampler and keeps the D356 source-root guards.

## Starting Evidence

- D356 improved source-root projected Appendix K by about `159` log posterior
  units while keeping source-root guards valid.
- D356 final cloud still failed: finite rate `1.0`, improving rate about
  `0.4608`, best gain about `2.159`, top direction `sig_cbl:plus`.
- D356 stopped by `max_rounds_exhausted`, not because no source-guarded moves
  remained.

## Evidence Contract

Question: Does additional source-guarded K continuation materially reduce the
remaining CBL/persistence cloud slopes, or is Appendix K persistently blocked
by source-sensitive CBL/persistence geometry?

Baseline/comparator:

- D356 final candidates, round slopes, and final clouds.
- D355 source-root projected starting candidates.

Primary pass criterion:

- complete final cloud;
- finite-cloud rate at least `0.95`;
- improving-cloud rate below `0.20`;
- best cloud gain below `1.0`;
- source-root and positivity guards pass.

Partial-success criterion:

- final best cloud gain or improving-cloud rate improves materially relative to
  D356, with source guards still passing and slope-decay evidence recorded.

Persistent-blocker criterion:

- after the bounded extension, `sig_cbl` remains the top direction with best
  cloud gain above `1.0` and improving-cloud rate remains far above `0.20`.

Veto diagnostics:

- source YAML/data/model edits;
- root or positivity guard violation;
- nonfinite start candidate;
- covariance, posterior, MCMC, counterfactual, or Appendix replication attempt;
- incomplete final cloud without exact budget reason.

Nonclaims:

- D357 is not posterior mode, covariance, sampler readiness, Appendix K
  replication, final BGS truth, paper-error proof, or committee submission.

Artifact preserving result:

- D357 package under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d357_appendix_k_source_guarded_continuation_extension_2026_07_02/`.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D357 starts from D356 final candidates only. |
| proxy promotion | PASS: pass only nominates covariance/mode-certificate preflight; no sampler claim. |
| hidden assumption | PASS: slope decay is explanatory unless cloud gate passes. |
| stale context | PASS: D356 summary and candidate files are required. |
| unfair comparison | PASS: comparison is D357 versus D356 under the same source guards. |
| missing stop condition | PASS: pass, partial, persistent blocker, or execution blocker. |
| artifact irrelevance | PASS: output decides whether K remains active or becomes report blocker. |

Audit verdict:

```text
D357_PLAN_AUDIT_PASS_APPENDIX_K_SOURCE_GUARDED_EXTENSION
```

## Work Order

1. Load D356 candidate JSONs.
2. Reuse D356 source-root and positivity guards.
3. Run bounded source-guarded continuation from both D356 starts.
4. Compare final cloud metrics and top `sig_cbl`/persistence slopes against
   D356.
5. Write slope-decay table, route matrix, candidate artifacts, phase result,
   and senior-PI readout.

## Allowed

- Package-local candidate variants and scripts.
- Bounded pydsge objective evaluations and deterministic clouds.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, covariance, posterior, MCMC, counterfactual, or Appendix
  output replication commands.
- Final BGS truth, paper-error, or committee-submission claims.

## Stop Conditions

- Stop with `D357_APPENDIX_K_SOURCE_GUARDED_EXTENSION_PASS` if a candidate
  passes the cloud gate and guards.
- Stop with `D357_APPENDIX_K_SOURCE_GUARDED_EXTENSION_PARTIAL` if metrics
  improve but gate still fails.
- Stop with `D357_APPENDIX_K_SOURCE_GUARDED_EXTENSION_PERSISTENT_BLOCKER` if
  source-sensitive slopes remain dominant after the bounded block.
- Stop with `D357_APPENDIX_K_SOURCE_GUARDED_EXTENSION_BLOCKED` if execution
  cannot evaluate the D356 starts.
