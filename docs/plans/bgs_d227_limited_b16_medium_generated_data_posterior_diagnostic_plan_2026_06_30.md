# BGS D227 Limited-B16 Medium Generated-Data Posterior Diagnostic Plan

Date: 2026-06-30

## Objective

Extend D226 from short continuation pilot readiness to a medium bounded
generated-data posterior diagnostic for the limited-B16 surface. D227 continues
from D226 final walker positions for all three accepted-amplitude synthetic
samples and adds truth-coverage and drift diagnostics.

This is not a final posterior or committee validation claim.

## Evidence Contract

Question:

Can the limited-B16 generated-data posterior route run a longer bounded
continuation from D226 on all three synthetic samples, while keeping watched
parameter diagnostics interpretable relative to the known truth?

Baseline/comparator:

- D198 scale-consistent truth.
- D213 clean selected-point Dynare replay.
- D225/D226 generated-data mechanics and short-continuation pilot.

Primary pass/fail criterion:

- Continue each D226 backend for `96` additional steps with `64` walkers.
- All continuation log probabilities are finite.
- Corrected acceptance fractions are finite and inside `[0,1]`.
- Watched-parameter diagnostics record truth coverage by pilot quantiles and
  median-minus-truth distances.

Veto diagnostics:

- missing D226 backend or upstream accepted state;
- nonfinite continuation log probabilities;
- failed acceptance accounting;
- failure to write watched truth diagnostics;
- any claim of posterior convergence, publication-grade validation, final BGS
  truth, final-candidate selection, or committee readiness.

Explanatory diagnostics:

- acceptance fraction by sample;
- best target improvement relative to truth and relative to D226;
- watched-parameter median-minus-truth in pilot standard-deviation units;
- fraction of watched parameters whose known truth lies inside the 5--95
  percent pilot interval;
- worst uncovered watched parameters.

Nonclaims:

- no posterior convergence;
- no publication-grade known-truth validation;
- no final BGS truth;
- no committee submission readiness;
- no source YAML/data/model edits.

## Skeptical Plan Audit

A 96-step continuation is still too short for convergence. The diagnostic can
only answer whether the generated-data posterior validation route is becoming
stable enough to justify a reviewed validation protocol. It cannot close the
committee blocker by itself. The run is nevertheless useful because D226
already showed short-pilot feasibility and identified the need to monitor
truth-target drift.

Audit verdict:

`PASS_FOR_MEDIUM_BOUNDED_DIAGNOSTIC_NOT_VALIDATION_CLOSURE`.

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d227_limited_b16_medium_generated_data_posterior_diagnostic_2026_06_30/run/d227_limited_b16_medium_generated_data_posterior_diagnostic.py
```

## Closure Rule

Close as one of:

- `D227_MEDIUM_GENERATED_DATA_POSTERIOR_DIAGNOSTIC_PASS_VALIDATION_OPEN`;
- `D227_MEDIUM_GENERATED_DATA_POSTERIOR_DIAGNOSTIC_BLOCKED`;
- `D227_INPUT_EVIDENCE_INCONSISTENT_OR_MISSING`.
