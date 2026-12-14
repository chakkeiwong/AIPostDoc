# BGS D351 Appendix J Late-Stage Cloud Closure Plan

Date: 2026-07-02

## Objective

Attempt a focused late-stage closure for the two Appendix J strict-sample
candidates from D350. D351 is justified because D350 reduced both J best cloud
gains below `1.0`; the remaining blocker is the improving-cloud rate. The goal
is either to pass the constrained local cloud gate for J or to preserve a
precise late-stage J blocker before any covariance or sampler work.

## Starting Evidence

- D350 Appendix J 2008Q2: best cloud gain `0.2768`, improving-cloud rate
  `0.3111`, finite rate `1.0`.
- D350 Appendix J 2008Q3: best cloud gain `0.3147`, improving-cloud rate
  `0.3333`, finite rate `1.0`.
- Both J candidates are source-consistent under D349/D350 constraints and have
  no root/QE/CBL active-route complication.

## Evidence Contract

Question: Can J-only late-stage constrained continuation reduce improving-cloud
rates below `0.20` while keeping best cloud gain below `1.0`?

Baseline/comparator:

- D350 J candidates and D350 final cloud metrics.

Primary pass criterion for each J seed:

- complete constrained final cloud;
- finite rate at least `0.95`;
- improving finite-cloud rate below `0.20`;
- best cloud gain below `1.0`;
- final constraints pass.

Partial-success criterion:

- material improvement in improving-cloud rate or best cloud gain with exact
  remaining top directions recorded.

Veto diagnostics:

- source YAML/data/model edits;
- negative `sig_l` or nonpositive scale;
- nonfinite base;
- posterior/covariance/sampler/Appendix replication claims.

Nonclaims:

- D351 is not covariance, posterior mode certification, sampler readiness,
  Appendix replication, final BGS truth, or paper-error evidence.

Artifact preserving result:

- D351 package under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d351_appendix_j_late_stage_cloud_closure_2026_07_02/`.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D351 starts from D350 J candidates only. |
| proxy promotion | PASS: even a pass only authorizes a later covariance/mode-certificate preflight. |
| hidden assumption | PASS: J is separated from I/K because J lacks the active CBL/QE/root complication. |
| stale context | PASS: D350 metrics are explicitly the entry condition. |
| unfair comparison | PASS: no comparison to published Appendix output is claimed. |
| artifact irrelevance | PASS: output directly decides J covariance-preflight eligibility. |
| stop condition | PASS: pass, partial, or blocker; no sampler launch in this phase. |

Audit verdict:

```text
D351_PLAN_AUDIT_PASS_APPENDIX_J_LATE_STAGE_CLOSURE
```

## Work Order

1. Load D350 J candidates.
2. Run bounded J-only constrained continuation.
3. Compare D351 J cloud metrics against D350.
4. Write route decision: covariance-preflight nomination or late-stage blocker.

## Allowed

- Package-local candidate artifacts.
- Bounded pydsge likelihood/prior/kernel diagnostics for J seeds only.

## Forbidden

- Source YAML/data/model edits.
- Covariance, MCMC, posterior sampling, counterfactual, or Appendix output
  replication commands.
- Paper-error or final BGS truth claims.

## Stop Conditions

- Stop with `D351_APPENDIX_J_CLOUD_CLOSURE_PASS` if both J seeds pass.
- Stop with `D351_APPENDIX_J_CLOUD_CLOSURE_PARTIAL` if either J seed improves
  or reaches an exact late-stage blocker.
- Stop with `D351_APPENDIX_J_CLOUD_CLOSURE_BLOCKED` if neither J seed can be
  evaluated.
