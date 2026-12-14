# BGS D228 Limited-B16 Long Generated-Data Posterior Diagnostic Plan

Date: 2026-06-30

## Objective

Extend D227 from a medium bounded generated-data posterior diagnostic to a
longer bounded continuation for the limited-B16 surface. D228 continues from
the D227 final walker positions for all three accepted-amplitude synthetic
samples and re-runs the same known-truth coverage diagnostics.

This is not a final posterior, not a final BGS candidate decision, and not a
committee-validation closure.

## Evidence Contract

Question:

Does the D227 generated-data posterior route remain finite and interpretable
under a longer bounded continuation, and does the D227 watched-parameter miss
for `pac` persist, worsen, or wash out?

Baseline/comparator:

- D198 scale-consistent truth.
- D213 clean selected-point Dynare replay.
- D225/D226/D227 generated-data mechanics, short pilot, and medium diagnostic.

Primary pass/fail criterion:

- Continue each D227 backend for `256` additional steps with `64` walkers.
- All continuation log probabilities are finite.
- Corrected acceptance fractions are finite and inside `[0,1]`.
- Watched-parameter truth-coverage diagnostics record 5--95 percent coverage,
  median-minus-truth distances, and the `pac` row status.

Veto diagnostics:

- missing D227 backend or upstream accepted state;
- nonfinite continuation log probabilities;
- failed acceptance accounting;
- failure to write watched truth diagnostics;
- any claim of posterior convergence, publication-grade validation, final BGS
  truth, final-candidate selection, or committee readiness.

Explanatory diagnostics:

- acceptance fraction by sample;
- best target improvement relative to truth and relative to D227;
- watched-parameter median-minus-truth in pilot standard-deviation units;
- fraction of watched parameters whose known truth lies inside the 5--95
  percent pilot interval;
- worst uncovered watched parameters, especially `pac`;
- whether target improvement away from truth grows or stabilizes.

Nonclaims:

- no posterior convergence;
- no publication-grade known-truth validation;
- no final BGS truth;
- no committee submission readiness;
- no source YAML/data/model edits.

## Skeptical Plan Audit

Wrong-baseline risk: D228 must continue from the D227 final walkers, not restart
from D225/D226 or empirical posterior chains. The script must read D227's saved
backend paths from the D227 sample summary.

Proxy-metric risk: finite chains, acceptance fractions, and pilot
truth-coverage are diagnostics only. They do not establish convergence or
known-truth recovery.

Missing stop-condition risk: the run stops after the bounded 256-step
continuation and writes a phase result, gap ledger update, node card, and
senior-PI readout. It must not promote limited B16 to final BGS truth.

Artifact-answer risk: this rung answers only longer generated-data posterior
route behavior and the `pac` watched-row warning. It does not answer exact OBC
counterfactual validation, official effect sizes, independent regeneration, or
final candidate selection.

Audit verdict:

`PASS_FOR_LONG_BOUNDED_DIAGNOSTIC_NOT_VALIDATION_CLOSURE`.

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d228_limited_b16_long_generated_data_posterior_diagnostic_2026_06_30/run/d228_limited_b16_long_generated_data_posterior_diagnostic.py
```

## Closure Rule

Close as one of:

- `D228_LONG_GENERATED_DATA_POSTERIOR_DIAGNOSTIC_PASS_VALIDATION_OPEN`;
- `D228_LONG_GENERATED_DATA_POSTERIOR_DIAGNOSTIC_BLOCKED`;
- `D228_INPUT_EVIDENCE_INCONSISTENT_OR_MISSING`.
