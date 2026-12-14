# WP3 Target-Reconciliation Result

Date: 2026-07-29

Status: `BLOCKED_FOR_MATERIAL_TRAINING_TARGET_AND_GRAPH_REPAIR`

## Evidence Contract

| Item | Status |
| --- | --- |
| Question | Whether the active fixed neural path computes the canonical SmallNK target |
| Primary criterion | Symbolic/source alignment of the residual, followed by an independent code audit |
| Hard veto | Extra or missing mathematical term; unresolved target authority; graph-policy violation |
| Explanatory evidence | Local affine Jensen derivation and frozen affine AiO audit |
| Artifact | Target-reconciliation packet and graph-policy decision record |
| Non-conclusion | No training, solver-accuracy, HMC, superiority, or default claim |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Use canonical/Dynare residual as the recommended baseline target | Source and pinned code agree; neural path has an extra innovation term | Target mismatch vetoes unqualified training | Whether the extra term was intended as a different primitive | Repair in a dedicated worktree and preserve both branches | No claim that canonical training will pass |
| Preserve current neural expression as a named alternative | Affine derivation gives a coherent nonlinear/Jensen target | No mathematical contradiction within that alternative | Full nonlinear policy behavior remains untested | Evaluate only under `neural_aio_target` label | No canonical accuracy claim |
| Do not run material training in the current tree | Graph signature and derivative policy are unresolved; tree is dirty | Engineering veto active | Exact repair cost and XLA behavior | Create dedicated worktree and run graph smoke | No claim that training cannot work |

## Inference Status

| Evidence class | Status |
| --- | --- |
| Hard target/engineering veto screen | Failed for unqualified material training |
| Statistically supported ranking | None |
| Descriptive differences | Neural and canonical equations differ; affine correction supports alternative-target coherence |
| Default readiness | Not evaluated |
| Next evidence needed | Dedicated-worktree target branch, explicit graph signature, non-pfor derivative diagnostic, then 200-epoch smoke |

## Interpretation

The program has progressed from an unspecified implementation concern to a
falsifiable branch decision. The current neural path is not a faithful
canonical baseline under the checked equations. It remains a useful separate
nonlinear-AiO hypothesis. The appropriate continuation is repair and branch
separation, not optimization of an ambiguous target.
