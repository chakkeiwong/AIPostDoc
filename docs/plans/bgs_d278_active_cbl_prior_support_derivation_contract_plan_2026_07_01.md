# BGS D278 Active-CBL Prior/Support Derivation Contract Plan

Date: 2026-07-01

## Objective

Derive the missing prior/support contract for the two live active-CBL repair
sublanes identified by D277:

1. boundary-aware direct \(\lambda_{CBL}\);
2. total CBL incentive coefficient \(\tau_{CBL}=\lambda_{CBL}+\mathrm{NU}_{CBL}\).

D278 is still pre-runtime.  It must either produce a runtime-ready contract for
one sublane or explain why both sublanes remain model-design blocked.

The endpoint is one of:

```text
D278_ACTIVE_CBL_PRIOR_SUPPORT_CONTRACT_READY
D278_ACTIVE_CBL_PRIOR_SUPPORT_CONTRACT_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the active-CBL block be given a mathematically defensible prior/support mapping that makes a later bounded runtime branch legitimate? |
| baseline/comparator | D131 affine `NU_CBL` algebra, D118 source/runtime evidence, D120 five-object map, D244 paper-shadow/total-coefficient derivation, D246 fixed paper-shadow runtime bridge, D277 contract matrix. |
| primary criterion | A ready contract must specify the estimated parameter, support, prior family or transformation, Jacobian/accounting if transformed, relation to paper `lambda_CBL`, five-object CBL semantics, and nonclaims. |
| veto diagnostics | no prior/support mapping; negative implied paper lambda under nonnegative gamma support; boundary mass omitted when likelihood optimum is at support; model-change not declared; no later pydsge/Dynare mapping path. |
| explanatory diagnostics | affine mapping constants, implied total coefficient support, lambda needed for zero total coefficient, behavior of source gamma prior under the total coefficient transformation. |
| not concluded | No runtime pass, no posterior validity, no final BGS surface, no OBC validation, no paper-error claim. |
| artifact | D278 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d278_active_cbl_prior_support_derivation_contract_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D131 algebra and D277 contract blocker, not a sampler symptom. |
| proxy metric drift | PASS: likelihood profiles motivate the boundary branch but do not promote it. |
| missing stop condition | PASS: close only with a complete prior/support contract or a named blocker. |
| unfair comparison | PASS: direct-lambda paper-shadow and total-coefficient YAML-recursive lanes are separate. |
| hidden assumptions | PASS: model-change status and prior/Jacobian accounting must be explicit. |
| stale context | PASS: D276/D277/Claude review are included. |
| artifact irrelevance | PASS: output must include algebra table, contract candidates, and a ready/not-ready decision. |

Audit verdict:

```text
D278_PLAN_AUDIT_PASS_DERIVE_PRIOR_SUPPORT_BEFORE_ACTIVE_CBL_RUNTIME
```

## Work Order

1. Extract D131 affine mapping constants:
   \[
   \tau_{CBL}=a+b\lambda_{CBL}.
   \]
2. Derive the support implications under the source nonnegative gamma prior on
   \(\lambda_{CBL}\).
3. Assess a boundary-aware direct-lambda contract.
4. Assess a total-coefficient contract, including whether it is equivalent to
   paper lambda or a declared model change.
5. Write a derivation note, contract table, phase result, and next-runtime
   conditions if any contract is ready.

## Forbidden

- Runtime branches.
- Source YAML/data/model edits.
- Treating a transformed prior as equivalent without Jacobian/support.
- Paper-error claims.

## Close Conditions

```text
D278_ACTIVE_CBL_PRIOR_SUPPORT_CONTRACT_READY
D278_ACTIVE_CBL_PRIOR_SUPPORT_CONTRACT_BLOCKED
```
