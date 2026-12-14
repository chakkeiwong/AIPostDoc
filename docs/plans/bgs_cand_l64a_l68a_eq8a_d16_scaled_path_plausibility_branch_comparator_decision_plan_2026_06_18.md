# BGS Candidate D16 Scaled Path Plausibility Reread Or Branch Comparator Decision Plan

Date: 2026-06-18

Master-program row: `0.859DD`

## Objective

Apply the D15 financial-path scaling contract to the full D12 path audit and
decide the next debug boundary for `cand_l64a_l68a_eq8a`: branch-preserving
comparator runtime, another no-new-runtime path reread, or a precise blocker.

## Scientific / Engineering Question

After D15 narrows the D12 financial magnitude blocker to a diagnostic scaling
issue, are the saved D12 paths readable enough to justify a branch-preserving
comparator step, or does a remaining path group still require local repair or
additional no-runtime interpretation first?

## Baseline And Comparator

| role | artifact |
| --- | --- |
| D12 dynamic path audit | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_2026_06_18/` |
| D15 scaling contract | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d15_financial_path_scaling_contract_reader_table_2026_06_18/financial_path_scaling_contract.md` |
| D15 reader table | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d15_financial_path_scaling_contract_reader_table_2026_06_18/run/d12_reader_scaled_path_table.tsv` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d16_scaled_path_plausibility_branch_comparator_decision_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
run/scaled_path_group_summary.tsv
d16_scaled_path_reread.md
d16_decision.md
d16_local_check_record.md
d16_close_record.md
d16_next_boundary.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Are the saved D12 paths interpretable enough under the D15 scaling contract to choose the next debug boundary? |
| baseline/comparator | D12 path summary, D12 path values, D15 scaled financial reader table. |
| primary criterion | Produce a grouped path reread that identifies whether remaining blockers are scaling, path-shape, source/model repair, or branch-comparison needs. |
| veto diagnostics | new runtime, YAML/source `.mod` edits, branch pruning, policy/QE/BGS correctness claims. |
| explanatory diagnostics | policy/ZLB clamp, macro path smoothness, financial scaled ratios, QE/CBL guard values, growth-helper magnitudes. |
| not concluded | no policy IRF validation, no QE transmission validation, no pydsge validation, no branch truth, no final BGS model, no BGS correctness. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | LOW: D16 is explicitly a reread of saved D12 paths under D15, not a new baseline choice. |
| proxy metric risk | CONTROLLED: grouped maxima can nominate a next debug action only; they cannot certify correctness. |
| missing stop condition | CONTROLLED: stop if D16 would require source/model edits or a runtime claim without a new plan. |
| unfair comparison risk | LOW: D16 does not compare branches; it decides whether branch comparison is now justified. |
| hidden assumption risk | RECORDED: shock multiples use `sig_r=0.3` from the existing YAML as scale only. |
| stale context risk | LOW: all source artifacts are dated 2026-06-18. |
| artifact-answer mismatch | PASS: the grouped reread and decision artifacts directly answer the D16 question. |

Execution is allowed after this audit because the plan is bounded,
no-new-runtime, and preserves the D15 non-claim boundary.

## Execution Steps

1. Create the D16 package and input manifest.
2. Merge D12 group summary with D15 shock scaling into a grouped reader table.
3. Reread policy/ZLB, macro/rule, financial, QE/CBL, and growth-helper groups.
4. Decide the next boundary.
5. Write local check, close record, senior PI readout, and next-boundary note.
6. Patch master row `0.859DD`.

## Forbidden Actions

```text
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_NEW_RUNTIME
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
