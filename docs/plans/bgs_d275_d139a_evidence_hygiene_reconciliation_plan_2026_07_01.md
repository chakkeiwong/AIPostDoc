# BGS D275 D139A Evidence Hygiene Reconciliation Plan

Date: 2026-07-01

## Objective

Reconcile the D139A pydsge-Dynare same-surface evidence before using it in the
final scientific BGS replication.  The immediate problem is that the D139A
human phase result and surviving TSV tables report a same-surface pass, while
the current `d139a_same_surface_replication_gate_result.json` was overwritten by
a later run under the wrong `tfgpu` environment and reports
`ModuleNotFoundError: No module named 'pydsge'`.

The endpoint is one of:

```text
D275_D139A_MACHINE_EVIDENCE_RECONCILED_PASS
D275_D139A_RECONCILED_BLOCKED_WITH_EXACT_REASON
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the current machine evidence for D139A support the same-surface pydsge-Dynare bridge claim, or must the report downgrade it because the executable evidence is stale or corrupted? |
| baseline/comparator | D139A plan, D139A phase result, D139A TSV accounting tables, git diff of the overwritten JSON, and a fresh rerun under `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python`. |
| primary criterion | A fresh D139A run in the pydsge environment regenerates a result JSON whose pass row agrees with the historical TSV/prose values to numerical tolerance, or the mismatch is named as a current blocker. |
| pass tolerance | `d139a_m` likelihood residual remains near `0.05348621221992289`; pydsge raw `lprob`, pydsge likelihood, Dynare objective, Dynare prior, and classification match the historical accounting within ordinary rerun precision. |
| veto diagnostics | pydsge import failure in correct environment; changed parameter dimension; changed observables; changed data window; missing Dynare parser; missing prior definition; nonfinite `d139a_m` objective; unexplained objective/accounting drift; source YAML/data/model edit. |
| explanatory diagnostics | wrong-environment JSON diff; D216 rerun command; runtime return codes; `d139a_b` backend-best transformed-point failure remains a stronger-surface nonpass. |
| not concluded | No published-paper truth claim, no full-54 BGS truth, no active-CBL repair, no exact author sampler parity, no OBC counterfactual validation, no Appendix I-L same-object replication. |
| artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d275_d139a_evidence_hygiene_reconciliation_2026_07_01/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: this does not re-decide the BGS model; it only checks whether the D139A evidence artifact is currently trustworthy. |
| proxy metric drift | PASS: a D139A pass remains only an implementation consistency bridge, not paper replication or BGS truth. |
| missing stop condition | PASS: close only with regenerated pass evidence or exact current blocker. |
| unfair comparison | PASS: the `d139a_m` raw/mode bridge and the `d139a_b` backend-best transformed point remain separate rows. |
| hidden assumptions | PASS: environment, cache dirs, data window, parameter dimension, and prior source are part of the evidence contract. |
| stale context | PASS: the overwritten JSON diff is explicitly preserved; D216's wrong-env rerun is treated as a hygiene event, not ignored. |
| artifact irrelevance | PASS: the run must regenerate machine-readable JSON/TSV evidence, not only prose. |

Audit verdict:

```text
D275_PLAN_AUDIT_PASS_RERUN_D139A_UNDER_CORRECT_ENV_AND_RECONCILE
```

## Work Order

1. Preserve the current wrong-environment D139A JSON and the git diff showing the overwritten pass payload.
2. Rerun the D139A script with the historical pydsge Python environment and writable cache directories.
3. Inspect regenerated JSON, objective accounting TSV, pydsge component TSV, and Dynare replay TSV.
4. Compare regenerated values to the D139A prose/result values.
5. Write a D275 reconciliation note, phase result, and gap-ledger update.
6. If reconciled, update the final-scientific blocker ledger so D139A is no longer counted as an evidence-hygiene blocker.

## Forbidden

- Source YAML/data/model edits.
- Dynare or pydsge source edits.
- Unbounded posterior/MCMC.
- Treating D139A as published-result replication.
- Silently discarding the wrong-environment artifact.

## Close Conditions

```text
D275_D139A_MACHINE_EVIDENCE_RECONCILED_PASS
D275_D139A_RECONCILED_BLOCKED_WITH_EXACT_REASON
```
