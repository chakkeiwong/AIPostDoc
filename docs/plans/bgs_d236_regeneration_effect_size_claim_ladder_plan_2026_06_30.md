# BGS D236 Regeneration And Effect-Size Claim Ladder Plan

Date: 2026-06-30

## Objective

Build a committee-readable claim ladder for the counterfactual/regeneration
blocker: author-output replay, independent mechanical quantity regeneration,
exact OBC validation, accepted approximation standard, and structural QE/CBL
effect-size validation.

D236 must use saved D199-D201/D217/D229/D233 evidence. It must not rerun
counterfactuals or claim structural validation.

## Evidence Contract

Question:

What exactly has been regenerated independently, what still relies on stored
author output, and why do OBC flags prevent the regenerated quantities from
becoming structural QE/CBL effect-size validation?

Baseline/comparator:

- D199 independent counterfactual quantity regeneration;
- D200 effect-extrema/OBC overlap;
- D201 headline extrema neighborhood localizer;
- D217 accepted approximation standard gate;
- D229 approximation-error-bound infeasibility packet;
- D233 no existing Dynare/OccBin official-mask comparator boundary.

Primary pass/fail criterion:

- Build a claim ladder with rungs for author-output replay, independent
  mechanical regeneration, exact OBC comparator, accepted approximation
  standard, structural effect-size validation, and end-to-end committee
  regeneration.
- Attach each rung to the saved numerical evidence and a pass/fail/open status.
- Patch the report so a reader understands the difference between
  mechanically computed finite quantities and validated structural effects.

Veto diagnostics:

- treating finite D199 quantities as structural validation;
- treating author-output replay as independent regeneration;
- treating D233 Dynare/OccBin diagnostics as official-mask comparator;
- treating no approximation-error bound as harmless;
- source YAML/data/model edits.

Explanatory diagnostics:

- D199 aggregate values and D140 differences;
- D200/D201 overlap with flagged/no-exact-candidate neighborhoods;
- D229 missing approximation-error-bound rows;
- D233 comparator absence.

Nonclaims:

- no final structural counterfactual validation;
- no paper-error verdict;
- no final BGS truth;
- no committee readiness;
- no new runtime evidence;
- no source YAML/data/model edit.

## Skeptical Plan Audit

Wrong-baseline risk: D236 must compare D199 to the correct target class. D199
is a mechanical fresh quantity pipeline, not an accepted exact-regime
counterfactual comparator.

Proxy-metric risk: finite arrays, headline-style extrema, and table
differences are explanatory only while OBC flags remain unresolved.

Missing-stop-condition risk: D236 stops at the claim ladder and report patch.
It must not expand into new exact-comparator construction.

Artifact-answer risk: a committee reader needs prose that says "what can be
claimed now" rather than another list of D-numbers.

Audit verdict:

`PASS_FOR_REGENERATION_EFFECT_SIZE_CLAIM_LADDER`.

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d236_regeneration_effect_size_claim_ladder_2026_06_30/run/d236_regeneration_effect_size_claim_ladder.py
```

## Closure Rule

Close as one of:

- `D236_REGENERATION_EFFECT_SIZE_CLAIM_LADDER_RECORDED`;
- `D236_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT`;
- `D236_RUNTIME_BLOCKED`.
