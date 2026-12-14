# BGS D225 Limited-B16 Multi-Sample Generated-Data Posterior Ladder Plan

Date: 2026-06-29

## Objective

Extend D224 from one generated-data posterior-mechanics preflight to the full
current accepted-amplitude D196 sample ladder: seeds `19601`, `19602`, and
`19603`. The goal is to determine whether the generated-data posterior route is
mechanically stable across the declared sample set, not to claim posterior
convergence or publication-grade validation.

## Evidence Contract

Question:

Does the limited-B16 generated-data posterior-mechanics route run on all three
accepted-amplitude synthetic samples under the D198 scale-consistent truth and
D213 clean Dynare bridge?

Baseline:

- D198 scale-consistent truth for each generated dataset.
- D213 clean Dynare selected-point replay.

Primary pass/fail criterion:

- For every D196 sample, the scale-consistent truth must replay finitely in
  pydsge, map to the D110 transformed coordinate system, construct `64/64`
  finite starts, and complete a bounded `64` walker by `16` step DIME mechanics
  rung with finite log probabilities.

Veto diagnostics:

- any sample fails truth replay;
- any sample fails transformed coordinate mapping;
- any sample fails finite-start construction;
- any sample has nonfinite chain log probabilities;
- D213 clean selected-point replay is missing or fails;
- the result is described as posterior convergence, publication-grade synthetic
  validation, final BGS truth, or committee readiness.

Explanatory diagnostics:

- acceptance fraction by sample;
- best target in the tiny chain relative to generated-data truth target;
- sample length and scale;
- backend path and runtime.

Nonclaims:

- no posterior convergence;
- no publication-grade known-truth validation;
- no final BGS model;
- no committee submission readiness;
- no paper-error claim.

## Skeptical Plan Audit

The plan uses a short chain and therefore cannot close a posterior-validation
blocker. It can only upgrade the state from one-sample feasibility to
multi-sample mechanics readiness. It also does not solve final-candidate scope,
OBC exactness, or effect-size validation. The artifact answers a real next
question because D224 proved only one-sample feasibility.

Audit verdict:

`PASS_FOR_MULTI_SAMPLE_MECHANICS_LADDER_NOT_VALIDATION_CLOSURE`.

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d225_limited_b16_multi_sample_generated_data_posterior_ladder_2026_06_29/run/d225_limited_b16_multi_sample_generated_data_posterior_ladder.py
```

## Closure Rule

Close as one of:

- `D225_MULTI_SAMPLE_GENERATED_DATA_POSTERIOR_MECHANICS_PASS_VALIDATION_OPEN`;
- `D225_MULTI_SAMPLE_GENERATED_DATA_POSTERIOR_MECHANICS_BLOCKED`;
- `D225_INPUT_EVIDENCE_INCONSISTENT_OR_MISSING`.
