# BGS D295 Selected-Surface Validation Transfer Audit Plan

Date: 2026-07-02

## Objective

Audit whether existing D246 synthetic/known-truth validation evidence transfers
to the live active-lambda paper-shadow surface, or whether the selected-surface
validation gate remains partial and restricted.

Endpoint:

```text
D295_SELECTED_SURFACE_VALIDATION_TRANSFER_ACCEPTED
D295_SELECTED_SURFACE_VALIDATION_REMAINS_PARTIAL_RESTRICTED
D295_SELECTED_SURFACE_VALIDATION_AUDIT_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does current evidence validate the live active-lambda surface beyond the D285 four-point pydsge--Dynare bridge? |
| baseline/comparator | D255 restricted D246 accepted-equivalent synthetic standard, D283 active-lambda surface-of-record, D285 active-lambda multipoint bridge, D293 final gate matrix. |
| primary criterion | Transfer accepted only if the validation evidence uses the same active-lambda pydsge/Dynare surface, same data/observable/parameter mapping, and a declared synthetic or known-truth standard. |
| veto diagnostics | Evidence is D246-only, limited-B16-only, synthetic standard is restricted to D246, no active-lambda synthetic/known-truth protocol, or active-lambda evidence is only a likelihood bridge. |
| explanatory diagnostics | D285 point count/residuals, D255 accepted-equivalent scope, D238 substitute-evidence boundary, D293 selected-surface gate. |
| not concluded | No publication-grade known-truth validation, no final full-BGS validation, no posterior convergence, no exact OBC validation. |
| artifact | D295 transfer audit matrix, phase result, and optional report patch. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from active-lambda as live surface, not old D246-only state. |
| proxy promotion | PASS: D285 likelihood bridge cannot become synthetic/known-truth validation. |
| hidden assumption | PASS: transfer requires same-surface evidence; proximity of surfaces is not enough. |
| artifact irrelevance | PASS: result must state claim boundary and next validation object. |
| stop condition | PASS: close only with transfer accepted or a precise partial-restricted verdict. |

Audit verdict:

```text
D295_PLAN_AUDIT_PASS_SELECTED_SURFACE_VALIDATION_TRANSFER
```

## Work Order

1. Read D255, D238, D283, D285, and D293 evidence.
2. Build a surface-by-evidence transfer matrix.
3. If transfer is blocked, write the exact active-lambda validation protocol
   needed next.
4. Patch the report only if current wording allows D246 validation to imply
   active-lambda validation.
