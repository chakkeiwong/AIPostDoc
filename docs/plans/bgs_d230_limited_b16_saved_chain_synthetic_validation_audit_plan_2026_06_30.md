# BGS D230 Limited-B16 Saved-Chain Synthetic Validation Audit Plan

Date: 2026-06-30

## Objective

Use the saved D228 generated-data posterior chains to audit whether the
limited-B16 independent synthetic-data/known-truth blocker is close to a
committee-grade validation claim, or whether it remains open for substantive
statistical reasons.

D230 runs no new MCMC and does not change model, data, YAML, or Dynare files.
It reads saved D228 HDF5 backends, D228 truth-coverage rows, and D228 target
summaries. It asks what the saved chains imply about convergence, recovery,
truth coverage, and the next justified validation frontier.

## Evidence Contract

Question:

Do the saved D228 chains provide enough convergence and recovery evidence to
close the independent synthetic-data/known-truth committee blocker for the
limited-B16 surface, or do they only justify a next validation protocol?

Baseline/comparator:

- D198 scale-consistent synthetic truth repair;
- D213 clean Dynare selected-point replay;
- D227 medium generated-data posterior diagnostic;
- D228 longer generated-data posterior diagnostic.

Primary pass/fail criterion:

- Pass as a saved-chain audit if all D228 backends are present, readable, and
  internally consistent with the D228 sample summary.
- Close the committee validation blocker only if the saved chains satisfy
  declared recovery and convergence gates: all watched truths inside 5--95
  percent intervals, no target improvement away from truth above a small
  declared tolerance, split-chain R-hat below 1.1 for watched parameters, and
  no material early/late drift.

Veto diagnostics:

- missing or unreadable D228 backend;
- shape mismatch with D228 sample summary;
- nonfinite log probabilities;
- any watched truth outside the 5--95 percent interval;
- split-chain R-hat above 1.1 for watched parameters;
- posterior target best point materially above the known-truth target;
- any claim of publication-grade validation, final BGS truth, or committee
  readiness.

Explanatory diagnostics:

- watched-parameter split R-hat by seed;
- early-half versus late-half median drift by seed and parameter;
- truth-coverage rows inherited from D228;
- target best-minus-truth by seed;
- missing rows for a future accepted validation protocol.

Nonclaims:

- no new posterior sample;
- no posterior convergence claim unless gates pass;
- no final BGS truth;
- no final candidate decision;
- no committee-submission readiness;
- no source YAML/data/model edits.

## Skeptical Plan Audit

Wrong-baseline risk: D230 must not compare generated-data chains to the
empirical posterior or to a different model surface. It reads only the D228
limited-B16 generated-data chains and their D228 truth vector diagnostics.

Proxy-metric risk: finite chains and acceptance rates are not validation.
D230 requires recovery, convergence, and target-gap evidence before any
closure. If these fail, the audit must say the blocker remains open.

Artifact-answer risk: D230 must produce a human-readable validation audit and
missing-row list. It must not merely count files or quote run IDs.

Runtime risk: because D230 reads saved chains only, it should finish quickly.
If it cannot read the chains, the correct close is an input/blocker result, not
another long MCMC launch.

Audit verdict:

`PASS_FOR_SAVED_CHAIN_AUDIT_NOT_VALIDATION_CLOSURE`.

## Command

```bash
python3 docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d230_limited_b16_saved_chain_synthetic_validation_audit_2026_06_30/run/d230_limited_b16_saved_chain_synthetic_validation_audit.py
```

## Closure Rule

Close as one of:

- `D230_SAVED_CHAIN_AUDIT_PASS_VALIDATION_BLOCKER_OPEN`;
- `D230_SAVED_CHAIN_AUDIT_PASS_LIMITED_VALIDATION_CANDIDATE`;
- `D230_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT`.
