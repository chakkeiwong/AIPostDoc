# BGS D231 Limited-B16 Extended Generated-Data Validation Continuation Plan

Date: 2026-06-30

## Objective

Continue the limited-B16 generated-data posterior diagnostics from the saved
D228 endpoints and immediately audit whether the extended chains move the
independent synthetic-data/known-truth blocker toward a committee-grade
validation claim.

D231 is a bounded validation-continuation rung. It is not final BGS truth, not
a final candidate decision, and not committee readiness unless the declared
limited-surface gates pass. It may only nominate limited-B16 validation; it
cannot validate the full BGS model because limited B16 remains a surface of
record, not the final selected candidate.

## Evidence Contract

Question:

If the saved D228 generated-data chains are extended by a meaningful bounded
amount, do the watched truth-coverage misses, split-chain warnings, drift
warnings, and best-minus-truth target gaps improve enough to nominate a
limited-B16 validation candidate, or do they remain substantive blockers?

Baseline/comparator:

- D198 scale-consistent truth repair;
- D213 clean Dynare selected-point replay;
- D227 medium generated-data posterior diagnostic;
- D228 longer generated-data posterior diagnostic;
- D230 saved-chain audit.

Primary pass/fail criterion:

- Continue each D228 backend for `512` additional steps with `64` walkers from
  the D228 final positions.
- All continuation log probabilities must be finite.
- Corrected acceptance fractions must be finite and inside `[0,1]`.
- Recompute watched truth coverage, split-chain R-hat, early/late drift, and
  best-minus-truth target gaps.

Limited-validation-candidate gates:

- all watched truths inside 5--95 percent intervals;
- no watched split-chain R-hat above `1.1`;
- no watched early/late median drift above `0.5` within-chain standard
  deviations;
- worst best-minus-truth target gap no larger than `1.0` target unit, or a
  written likelihood-geometry explanation that is explicitly limited to
  exploratory diagnostics;
- no source YAML/data/model edits;
- no final BGS truth or committee-readiness claim.

Veto diagnostics:

- missing D228 backend or upstream accepted state;
- nonfinite continuation log probabilities;
- failed acceptance accounting;
- failure to write watched truth or chain-quality diagnostics;
- any claim that limited-B16 validation automatically validates the full BGS
  paper model;
- any unbounded MCMC or posterior run.

Explanatory diagnostics:

- acceptance fraction by sample;
- best target improvement relative to truth and relative to D228;
- watched-parameter 5--95 percent truth coverage;
- split-chain R-hat by watched parameter and seed;
- early-half versus late-half median drift;
- optional integrated-autocorrelation-time adequacy if computable;
- exact remaining missing rows if validation remains open.

Nonclaims:

- no final BGS truth;
- no committee submission readiness;
- no final-candidate selection;
- no full-amplitude synthetic validation;
- no exact OBC validation;
- no official effect-size validation;
- no source YAML/data/model edits.

## Skeptical Plan Audit

Wrong-baseline risk: D231 must continue from the D228 endpoints, not from the
empirical B16 posterior chains or earlier D227 endpoints. The script must read
the D228 sample summary and backend paths.

Proxy-metric risk: finite chains, acceptance fractions, and longer wall time
do not close validation. Closure requires the declared truth-coverage,
split-chain, drift, and target-gap gates.

Missing-stop-condition risk: D231 stops after `512` continuation steps per
sample and writes a result packet. It must not silently escalate to unbounded
MCMC.

Artifact-answer risk: D231 must state whether the synthetic blocker is closed,
nominated only for limited-B16, or still open, and why. A pile of backend files
is not a scientific answer.

Audit verdict:

`PASS_FOR_BOUNDED_EXTENDED_VALIDATION_CONTINUATION`.

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d231_limited_b16_extended_generated_data_validation_continuation_2026_06_30/run/d231_limited_b16_extended_generated_data_validation_continuation.py
```

## Closure Rule

Close as one of:

- `D231_EXTENDED_GENERATED_DATA_CONTINUATION_PASS_VALIDATION_BLOCKER_OPEN`;
- `D231_EXTENDED_GENERATED_DATA_CONTINUATION_LIMITED_VALIDATION_CANDIDATE`;
- `D231_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT`;
- `D231_RUNTIME_BLOCKED`.
