# BGS D199 Independent Counterfactual Quantity Regeneration Plan

Date: 2026-06-29

## Objective

D199 targets three live committee blockers at once: independent regeneration
pipeline, official effect-size validation, and full-path OBC comparator
status. It asks whether the D151 source-faithful extracted B16 paths and D152
official cumulative masks can produce author-headline-style counterfactual
quantity summaries from fresh package-local simulations rather than from the
stored public author result dictionary.

This is not a final counterfactual claim. The primary scientific veto remains
the OBC transition flags. A mechanically computable quantity table with flags
is evidence for pipeline existence, not evidence for exact structural
counterfactual validity.

## Skeptical Plan Audit

Wrong-baseline risk: The D140 target uses public stored author outputs with
2000 draws, while D199 uses D151 source-faithful extracted B16 paths with four
ranked draws. D199 must compare definitions and signs/scales, but must not
claim equality to the paper's posterior target.

Proxy-metric risk: finite arrays and headline-style numeric summaries are not
promotion criteria. OBC flags veto structural effect-size validation.

Hidden-assumption risk: The author headline formula uses sequential masks:
baseline, no monetary shock from 2007Q4, no CBL, no CBL plus QE-bond, and no
CBL plus QE-bond plus QE-capital. D199 must use that sequence and the same
2004Q4-to-end summary window.

Environment mismatch risk: The package-local pydsge environment can differ
from the author's runtime. This is local regeneration evidence only.

Artifact-answer mismatch risk: Replaying D140 stored author output would not
answer D199. The script must load D151 extracted paths, run fresh simulations,
compute fresh observables, and record flags.

Audit verdict:

```text
D199_PLAN_AUDIT_PASS_FOR_BOUNDED_INDEPENDENT_QUANTITY_REGENERATION
```

## Evidence Contract

Question: Can the current package-local pipeline regenerate headline-style
LSAP counterfactual quantities from extracted B16 paths, official masks, model
code, and observed data mappings without using the stored author result
dictionary?

Baseline or comparator:

- D140 stored-author-output headline values:
  - annualized inflation effect about `-0.896529`;
  - investment effect about `7.94470`;
  - consumption effect about `-1.15520`;
- D152 official cumulative mask simulation semantics and flag ledger.

Primary diagnostic:

- a fresh quantity table from D151 extracted paths and official cumulative
  masks, using the D140 headline formula over the 2004Q4-to-end window.

Diagnostics that can veto structural claims:

- any package simulation OBC flag in the baseline or masked paths;
- nonfinite simulated states or observables;
- missing target variables or observables;
- source YAML/data/model edits;
- changing mask semantics away from the official cumulative sequence.

Diagnostics that are explanatory only:

- sign and scale comparison with D140 stored-output headline values;
- draw-level dispersion;
- flag timing and mask family;
- difference between state inflation and observed inflation mappings.

Nonclaims:

- no committee readiness;
- no final counterfactual replication;
- no paper-error claim;
- no posterior convergence or economic-moment claim;
- no full active-CBL/full-54 BGS truth;
- no source YAML/data/model edits.

## Work Order

1. Load D151 extracted B16 paths and reconstruct the source-faithful B16 model.
2. Recreate the official cumulative mask sequence used in D152.
3. Run package `mod.simulate` for baseline and each cumulative mask for four
   ranked paths.
4. Compute observables with `mod.obs` and summarize `sim0 - sim4` and
   `oim0 - oim4` using the D140 window and target formula.
5. Write quantity, draw-level, and flag-veto tables plus result/readout files.
6. If flags remain, classify D199 as mechanical pipeline progress with
   structural effect-size validation still blocked.

## Allowed

- package-local scripts and outputs;
- bounded pydsge package simulation diagnostics;
- source/code inspection;
- report/master-plan integration.

## Forbidden

- source YAML/data/model/package edits;
- unbounded posterior/MCMC;
- final BGS truth, paper-error, committee-readiness, or structural effect-size
  claims if veto diagnostics fail.

## Close Criteria

Mechanical pipeline with flag veto:

```text
D199_INDEPENDENT_QUANTITY_PIPELINE_MECHANICALLY_RUNS_BUT_OBC_FLAGS_VETO_STRUCTURAL_EFFECT_CLAIM
```

Pipeline and flags pass:

```text
D199_INDEPENDENT_QUANTITY_PIPELINE_AND_OBC_FLAG_PREFLIGHT_PASS_WITH_NONCLAIMS
```

Blocked:

```text
D199_INDEPENDENT_QUANTITY_REGENERATION_BLOCKED_WITH_EXACT_NEXT_NODES
```
