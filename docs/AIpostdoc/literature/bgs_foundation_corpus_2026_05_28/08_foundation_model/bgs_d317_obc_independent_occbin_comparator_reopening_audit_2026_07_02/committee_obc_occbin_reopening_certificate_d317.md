# D317 OBC OccBin Reopening Certificate

Date: 2026-07-02

Verdict:

```text
D317_OCCBIN_COMPARATOR_NOT_CONSTRUCTIBLE_FROM_CURRENT_ARTIFACTS_CURRENT_ADAPTER_SMOKE_PASS
```

D317 does not reopen the D293 exact-OBC or accepted-approximation gate. It
does sharpen the blocker. Dynare/OccBin tooling is available, and the
historical D8-D10 chain shows that a BGS-like OccBin adapter can bind and clamp
the policy-rate object under a diagnostic monetary shock. D317 also attempts a
package-local adapter smoke on the current active-lambda runtime object.

The committee gate still fails because none of the available objects is yet a
same-object independent comparator for the official BGS counterfactual masks
and headline quantities.

## Route Matrix

| route | status | gate effect | next action |
| --- | --- | --- | --- |
| R1 pydsge-internal exact replay | unchanged_blocked | does_not_reopen | requires zero official no-exact events or source-backed corrected mask object |
| R2 generic Dynare/OccBin availability | available | tooling_only | tooling availability is necessary but not a BGS comparator |
| R3 old D8-D10 Dynare OccBin candidate promotion | not_promotable_same_object_veto | does_not_reopen | use as syntax/semantics witness only |
| R4 current active-lambda Dynare OccBin smoke adapter | adapter_smoke_pass | constructibility_only_not_official_mask_validation | would need official-mask injection, same-object shock extraction, headline quantities, and exactness/error-bound tests |
| R5 author official-mask witness | available_pydsge_witness_not_independent_comparator | mask_semantics_witness_only | translate masks into a same-object Dynare/OccBin comparator before structural promotion |
| R6 same-object quantitative approximation bound | absent | does_not_reopen | build exact comparator first or state unresolved approximation boundary |

## Current-Surface Adapter Probe

| field | value |
| --- | --- |
| adapter written | True |
| parser exit | 0 |
| preprocessor exit | 0 |
| Dynare/OccBin exit | 0 |
| extraction exit | 0 |
| adapter path | docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d317_obc_independent_occbin_comparator_reopening_audit_2026_07_02/run/d317_active_lambda_occbin_smoke.mod |

This probe is not official-mask validation. It uses a diagnostic `e_r` shock,
not the author stored-shock object or the official counterfactual masks.

## Nonclaims

- no final BGS truth;
- no paper-error claim;
- no accepted OBC approximation;
- no independently validated structural QE/CBL effect sizes;
- no publication-grade posterior or MCMC claim;
- no claim that private or corrected official materials do not exist.
