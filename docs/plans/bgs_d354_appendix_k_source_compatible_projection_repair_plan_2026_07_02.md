# BGS D354 Appendix K Source-Compatible Projection Repair Plan

Date: 2026-07-02

## Objective

Repair the D353 Appendix K false blocker caused by using a root-gap guard
(`0.01`) that rejects the official Appendix K published bond-root gap
(`0.004`). D354 reruns Appendix K source-anchor projection with a
source-compatible adaptive gap rule and decides whether K can proceed to a
guarded continuation or should be preserved as a genuine source/model blocker.

## Starting Evidence

- D352 classified Appendix K as `continue_only_with_tight_source_guards`.
- D353 classified Appendix K as `source_anchor_projection_blocked_no_finite_variant`,
  but every K projected variant was rejected by `rootb1_rootb2_gap_below_0.01`.
- D344 official Appendix K anchors are bond `(0.896, 0.892)` with gap `0.004`
  and capital `(0.899, 0.886)` with gap `0.013`.

## Evidence Contract

Question: Does Appendix K remain finite and diagnosable when projected to
official source root anchors under a guard that does not reject the official
anchor itself?

Baseline/comparator:

- D350 Appendix K candidate and cloud metrics.
- D352 Appendix K route.
- D353 rejected K variants.
- D344 official Appendix K root anchors.

Primary route criterion:

- A K projected variant must satisfy positive scale, positive `sig_l`, root
  stationarity, and source-compatible pair gaps.
- A complete deterministic cloud must be produced for the best finite variants.
- If the best finite projected candidate still has high improving-cloud rate or
  material CBL/persistence directions, D354 may nominate a K-only guarded
  continuation but cannot certify covariance or sampler readiness.

Veto diagnostics:

- nonfinite base projection under the same D309 pydsge setup;
- source YAML/data/model edits;
- root guard again rejects the official published anchor;
- incomplete cloud for all finite variants;
- unbounded optimizer, covariance, MCMC, or Appendix replication attempt.

Nonclaims:

- D354 is not posterior mode, covariance, sampler readiness, Appendix K
  replication, final BGS truth, paper-error proof, or committee submission.

Artifact preserving result:

- D354 package under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d354_appendix_k_source_compatible_projection_repair_2026_07_02/`.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D354 repairs only D353's Appendix K guard artifact. |
| proxy promotion | PASS: finite projection can only authorize K-only pre-sampler continuation. |
| hidden assumption | PASS: the guard is explicitly tied to the official root gap rather than an arbitrary threshold. |
| stale context | PASS: D344, D352, and D353 are required inputs. |
| unfair comparison | PASS: official roots are anchors for feasibility, not proof of correctness. |
| missing stop condition | PASS: K route is continuation nominated, true blocker preserved, or repair blocked. |
| artifact irrelevance | PASS: output directly decides whether D355 K-only continuation is legitimate. |

Audit verdict:

```text
D354_PLAN_AUDIT_PASS_APPENDIX_K_SOURCE_COMPATIBLE_GAP_REPAIR
```

## Work Order

1. Reuse the D353 projection machinery for Appendix K only.
2. Replace the fixed `0.01` gap veto with a source-compatible gap floor below
   the official minimum Appendix K root gap.
3. Evaluate source-root projected variants under D309.
4. Run deterministic clouds for the best finite K variants.
5. Write K route decision and exact D355 handoff if continuation is justified.

## Allowed

- Package-local scripts, outputs, and candidate artifacts.
- Bounded pydsge objective evaluations and deterministic cloud diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, covariance, posterior, MCMC, counterfactual, or Appendix
  output replication commands.
- Final BGS truth, paper-error, or committee-submission claims.

## Stop Conditions

- Stop with `D354_APPENDIX_K_SOURCE_COMPATIBLE_REPAIR_ACCEPTED` if Appendix K
  receives an explicit route decision.
- Stop with `D354_APPENDIX_K_SOURCE_COMPATIBLE_REPAIR_BLOCKED` if required
  inputs are missing or all finite/source-compatible evaluation fails.
