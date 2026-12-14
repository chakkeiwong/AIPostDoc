# BGS D283 Active-Lambda Surface-Of-Record Update Plan

Date: 2026-07-01

## Objective

Update the final-scientific surface ledger after D279--D282 changed the active
`lambda_CBL` evidence state.

D276 correctly blocked final scientific replication before the D279--D282
active-lambda lane existed. D283 asks whether the D279/D280/D281/D282
paper-shadow active-lambda surface can now become the current live
surface-of-record for subsequent bounded replication work, while still keeping
exact OBC, Appendix I--L, and publication-grade convergence gates open.

Endpoint:

```text
D283_ACTIVE_LAMBDA_SURFACE_OF_RECORD_ACCEPTED_WITH_FINAL_BLOCKERS
D283_ACTIVE_LAMBDA_SURFACE_OF_RECORD_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does D279--D282 justify updating the surface ledger so the active-lambda paper-shadow surface is the current live surface-of-record for further replication gates? |
| baseline/comparator | D276 stale matrix, D279 active-lambda package-local surface, D280 clean pydsge/Dynare likelihood bridge, D281 finite moving smoke, D282 two-replicate posterior diagnostic. |
| primary criterion | Active-lambda surface has source-backed semantics, runnable pydsge code, clean one-point Dynare likelihood bridge, finite moving posterior diagnostics, non-boundary `lambda_CBL` in two independent replicates, and explicit nonclaims. |
| veto diagnostics | Any missing D279--D282 pass artifact, wrong dimension, no Dynare bridge, boundary collapse, or claim that this closes exact OBC/final BGS truth by itself. |
| explanatory diagnostics | D280 residual, D281 acceptance/lambda quantiles, D282 replicate acceptance/best-log-prob spread/watched spread/lambda quantiles. |
| not concluded | No publication-grade convergence, no exact OBC validation, no Appendix I--L same-object replication, no structural effect-size validation, no paper-error claim, no final BGS truth. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d283_active_lambda_surface_of_record_update_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| stale baseline | PASS: D276 is now stale because it predates D279--D282; D283 explicitly updates rather than silently overwriting it. |
| proxy promotion | PASS: two short replicates support surface-of-record status only, not publication-grade convergence or final replication. |
| wrong model surface | PASS: D283 names the exact active-lambda paper-shadow surface: `NU_CBL=0`, direct `lambda_CBL*cbl`, source gamma prior restored. |
| OBC overclaim | PASS: D263 remains a hard blocker for structural effect-size claims. |
| appendix overclaim | PASS: D274 remains a same-object route blocker for Appendix I--L. |
| artifact-only progress | PASS: D283 writes a surface matrix and blocker table whose rows change because of D282 evidence. |

Audit verdict:

```text
D283_PLAN_AUDIT_PASS_SURFACE_LEDGER_UPDATE_AFTER_D282
```

## Work Order

1. Read D279--D282 result JSONs and D276 matrix/blocker table.
2. Write an updated candidate surface matrix.
3. Write an updated final scientific blocker table.
4. Write a phase result, senior-PI readout, and node card.
5. Continue to the remaining hard blocker lane: exact OBC or accepted approximation.

## Forbidden

- Source YAML/data/model edits.
- Calling the active-lambda surface final BGS truth.
- Treating D282 as publication-grade convergence.
- Treating surface-of-record acceptance as closing OBC or Appendix I--L.
