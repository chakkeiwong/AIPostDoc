# BGS D355 Appendix K Gap Default-Argument Repair Plan

Date: 2026-07-02

## Objective

Repair the D354 implementation bug: although D354 intended to lower the
Appendix K root-gap guard to `0.003`, D353's `constraint_status` default
argument captured the old `0.01` value at import time. D355 explicitly patches
the constraint wrapper and reruns the Appendix K source-compatible projection.

## Starting Evidence

- D354 variant screen still reports `rootb1_rootb2_gap_below_0.01`.
- D354 therefore did not actually test the intended source-compatible guard.
- D344 official Appendix K bond-root gap is `0.004`, so a fixed `0.01` guard
  rejects the official published anchor itself.

## Evidence Contract

Question: Under an actually applied source-compatible root-gap guard, does the
Appendix K source-root projection produce finite variants and usable cloud
diagnostics?

Baseline/comparator:

- D350 Appendix K candidate.
- D352 Appendix K route.
- D353/D354 failed K projection screens.
- D344 official Appendix K root anchors.

Primary route criterion:

- D355 must show in its variant screen that the guard is no longer
  `rootb1_rootb2_gap_below_0.01`.
- If source-root projected variants are finite, run deterministic clouds for
  the best finite variants and write a K route decision.
- If variants remain nonfinite, preserve K as a true source/model or pydsge
  likelihood blocker with the actual error.

Veto diagnostics:

- The variant screen still contains `rootb1_rootb2_gap_below_0.01`;
- all variants are rejected by the old guard;
- source YAML/data/model edits;
- unbounded optimizer, covariance, MCMC, or Appendix replication attempt.

Nonclaims:

- D355 is not posterior mode, covariance, sampler readiness, Appendix K
  replication, final BGS truth, paper-error proof, or committee submission.

Artifact preserving result:

- D355 package under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d355_appendix_k_gap_default_argument_repair_2026_07_02/`.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D355 is a direct repair of D354's stated-but-not-applied guard. |
| proxy promotion | PASS: even a finite K projection only authorizes pre-sampler continuation. |
| hidden assumption | PASS: the Python default-argument bug is explicitly named and tested. |
| stale context | PASS: D354 screen is the entry evidence. |
| unfair comparison | PASS: official roots remain anchors, not truth certification. |
| missing stop condition | PASS: old-guard-veto, finite-projection route, true nonfinite blocker, or execution blocker. |
| artifact irrelevance | PASS: variant screen must prove the guard repair happened. |

Audit verdict:

```text
D355_PLAN_AUDIT_PASS_GAP_DEFAULT_ARGUMENT_REPAIR
```

## Work Order

1. Import D353 projection machinery.
2. Replace `constraint_status` with an explicit source-compatible wrapper.
3. Rerun Appendix K projection under `MIN_ROOT_GAP=0.003`.
4. Verify the old `0.01` guard string is absent from D355 variant-screen
   failures.
5. Write route decision, phase result, node card, and senior-PI readout.

## Allowed

- Package-local scripts, outputs, and candidate artifacts.
- Bounded pydsge objective and deterministic cloud diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, covariance, posterior, MCMC, counterfactual, or Appendix
  output replication commands.
- Final BGS truth, paper-error, or committee-submission claims.

## Stop Conditions

- Stop with `D355_APPENDIX_K_GAP_DEFAULT_REPAIR_ACCEPTED` if Appendix K receives
  an explicit route decision and the old guard is absent.
- Stop with `D355_APPENDIX_K_GAP_DEFAULT_REPAIR_BLOCKED` if the guard repair
  does not apply or required inputs are missing.
