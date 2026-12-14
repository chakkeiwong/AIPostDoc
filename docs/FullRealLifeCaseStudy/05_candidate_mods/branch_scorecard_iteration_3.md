# Branch Scorecard: Iteration 3

Date: 2026-05-15T20:29:29+08:00

Status: C.75 primitive sign derivation completed; full model still blocked.

## Summary

Iteration 3 tested C.75 sign worlds layered on the C.76/C.77 banking sub-block. The primitive derivation from the paper identity `Lambda_t/Lambda_{t-1} * R^d_t = 1` supports the YAML-minus sign world. The paper-extracted plus-sign world is retained as review debt.

| Branch | C.75 choice | C.77 choice | Status | Main limitation |
| --- | --- | --- | --- | --- |
| `bgs-branch-iter03-a` | YAML-minus / primitive-derived | Paper bank-held `kb/bb` | dominant diagnostic branch | Full closure/OBC/data gates still blocked. |
| `bgs-branch-iter03-b` | YAML-minus / primitive-derived | YAML aggregate `k/b` | surviving shortcut branch | Aggregate C.77 is special-case only under current evidence. |
| `bgs-branch-iter03-c` | Paper-extracted plus sign | Paper bank-held `kb/bb` | review-debt branch | Primitive derivation rejects it under standard convention by `2*OM*rd`. |

## Diagnostic Evidence

- Algebra: primitive C.75 sign derivation gives the negative lagged deposit-rate term.
- Algebra: paper-plus minus primitive-derived expression equals `2*OM*rd`.
- Audit correction: C.72/C.73 diagnostic branch equations now include the paper/YAML `betabar*OM` factor; the corrected branches still pass source, timing, and zero-placeholder residual smoke.
- DynareMCP: all three diagnostic `.mod` files parse under source heuristics, expose timing/symbol footprints, and return zero residuals at explicit zero placeholders.
- Scope: no Dynare solve, pydsge execution, data pipeline, TFP scaffold, or production likelihood was run.

## Decision

`loop_back_to_phase4_full_banking_block_reconstruction_with_c75_dominant_yaml_minus`.

Continue with branch iter03-a as the dominant diagnostic banking branch. Keep iter03-b as an implementation-shortcut candidate and iter03-c as review debt.

Do not promote any branch to full Dynare readiness.
