# BGS D226 Limited-B16 Longer Generated-Data Posterior Pilot Plan

Date: 2026-06-29

## Objective

Continue the D225 generated-data posterior-mechanics ladder on all three
accepted-amplitude synthetic samples. The goal is to test whether the route can
extend beyond a tiny `16`-step smoke rung and produce interpretable pilot
diagnostics for key known-truth parameters.

D226 is still a pilot. It is not posterior convergence, publication-grade
synthetic validation, committee readiness, or final BGS truth.

## Evidence Contract

Question:

Starting from D225's accepted final walker positions, can the limited-B16
generated-data posterior route run a bounded longer continuation on all three
accepted-amplitude samples, and do watched parameter diagnostics remain
interpretable relative to the scale-consistent truth?

Baseline:

- D225 multi-sample finite mechanics pass.
- D198 scale-consistent truth for each sample.
- D213 clean pydsge-Dynare selected-point replay.

Primary pass/fail criterion:

- For each sample, continue from the D225 final coordinates with `64` walkers
  for `32` additional steps.
- The continuation backend must have finite log probabilities for all retained
  rows.
- Corrected acceptance fraction must be finite and between 0 and 1.
- Watched-parameter diagnostics must be written for the known-truth comparison.

Veto diagnostics:

- missing D225 backend or sample row;
- failed pydsge synthetic-sample setup;
- nonfinite truth target;
- failed D225 final-coordinate reuse;
- nonfinite continuation log probabilities;
- acceptance accounting outside `[0,1]`;
- any posterior-convergence, publication-grade validation, or committee-ready
  claim.

Explanatory diagnostics:

- accepted moves and corrected acceptance fraction;
- best continuation target relative to truth target;
- median-minus-truth and posterior-pilot standard-deviation units for watched
  parameters;
- sample runtime.

Nonclaims:

- no final BGS truth;
- no posterior convergence;
- no publication-grade known-truth validation;
- no final-candidate selection;
- no committee submission readiness;
- no source YAML/data/model edits.

## Skeptical Plan Audit

D226 can easily be overclaimed: a 32-step continuation is not a posterior and
cannot decide known-truth recovery. The artifact is valid only as a pilot
readiness and failure-discovery rung. It is still worth running because D225
showed finite mechanics on all three samples, and the next committee blocker is
validation-scale generated-data posterior/equivalent evidence.

Audit verdict:

`PASS_FOR_LONGER_PILOT_NOT_VALIDATION_CLOSURE`.

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d226_limited_b16_longer_generated_data_posterior_pilot_2026_06_29/run/d226_limited_b16_longer_generated_data_posterior_pilot.py
```

## Closure Rule

Close as one of:

- `D226_LONGER_GENERATED_DATA_POSTERIOR_PILOT_PASS_VALIDATION_OPEN`;
- `D226_LONGER_GENERATED_DATA_POSTERIOR_PILOT_BLOCKED`;
- `D226_INPUT_EVIDENCE_INCONSISTENT_OR_MISSING`.
