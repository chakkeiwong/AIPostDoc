# BGS D276 Final Scientific Surface And Blocker Closure Plan

Date: 2026-07-01

## Objective

Decide whether the current evidence contains a promotable final scientific BGS
candidate surface, and if not, produce a precise final-scientific blocker table
that can govern the final report.  This follows D275, which reconciled the
D139A restricted same-surface pydsge-Dynare evidence.

The endpoint is one of:

```text
D276_FINAL_SCIENTIFIC_SURFACE_SELECTED
D276_FINAL_SCIENTIFIC_REPLICATION_BLOCKED_BY_SURFACE_AND_OBC_GATES
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can any current surface be promoted from restricted/robustness/runtime evidence to final scientific BGS replication? |
| baseline/comparator | D118/D120/D131 active-CBL/five-object evidence; D215/D219 surface decisions; D244-D246 paper-shadow code/runtime evidence; D260 restricted D246 scope; D263 OBC nonacceptance; D270-D274 sampler/main/appendix evidence; D275 D139A hygiene reconciliation. |
| primary criterion | A final surface must have source-backed model semantics, runnable package-local pydsge code, matched Dynare code on the same surface, posterior or sampler evidence appropriate to the selected surface, exact-OBC validation or accepted approximation for structural counterfactual claims, and clear claim boundaries. |
| promotion vetoes | active-CBL/five-object contract unresolved; surface is robustness-only; surface is restricted committee candidate only; no exact OBC/accepted approximation for official masks; no matched pydsge/Dynare code for selected final surface; no posterior/sampler evidence for selected final surface; Appendix robustness objects route-blocked when needed for final claim. |
| explanatory diagnostics | D246 pydsge-Dynare likelihood residual; D139A likelihood residual; D263 OBC reopening conditions; D274 Appendix I-L route matrix; exact author sampler table pass status. |
| not concluded | No paper-error verdict, no full-BGS truth, no structural QE/CBL effect-size validation, no Appendix I-L same-object replication, and no final replication claim if any hard gate remains open. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d276_final_scientific_surface_and_blocker_closure_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: the baseline is the official paper/code plus the latest hard-gate evidence, not the restricted D260 committee-scope report alone. |
| proxy metric drift | PASS: runtime pass, PDF page count, and table replication cannot promote a final surface unless model, matched-code, OBC, posterior, and claim gates also pass. |
| missing stop condition | PASS: close only with a selected final surface or a named surface/OBC blocker package. |
| unfair comparison | PASS: limited B16, D246 paper-shadow, ordinary active-CBL/full-54, no-CBL robustness, and total-coefficient model-change branches are kept separate. |
| hidden assumptions | PASS: fixed `lamb_cbl=0.149`, omitted `NU_CBL`, active-CBL prior absence, no-CBL target shift, and OBC approximation nonacceptance are explicit veto inputs. |
| stale context | PASS: D275 refreshed D139A; D274 and D263 are included as latest appendix/OBC statuses. |
| artifact irrelevance | PASS: D276 must write a machine-readable surface matrix and blocker table, not only prose. |

Audit verdict:

```text
D276_PLAN_AUDIT_PASS_FINAL_SURFACE_GATE_WITH_NO_OVERCLAIM
```

## Work Order

1. Build a machine-readable candidate-surface matrix from D118/D120/D131/D215/D219/D244-D246/D260/D263/D270-D275.
2. Apply the final-surface promotion criteria to each candidate.
3. Write a blocker table for all unmet final-scientific gates.
4. Write a plain-language phase result and senior-PI readout.
5. If all hard gates pass, name the final surface and exact code/doc artifacts.
6. If any hard gate remains open, close as blocked and state the smallest reopening conditions.

## Forbidden

- Source YAML/data/model edits.
- New runtime branches without source/code rationale.
- Unbounded posterior/MCMC.
- Paper-error claims.
- Calling a restricted or robustness surface the final BGS replication.

## Close Conditions

```text
D276_FINAL_SCIENTIFIC_SURFACE_SELECTED
D276_FINAL_SCIENTIFIC_REPLICATION_BLOCKED_BY_SURFACE_AND_OBC_GATES
```
