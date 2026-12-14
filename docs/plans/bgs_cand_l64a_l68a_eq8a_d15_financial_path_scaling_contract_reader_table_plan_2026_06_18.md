# BGS Candidate D15 Financial Path Scaling Contract And Reader Table Plan

Date: 2026-06-18

Master-program row: `0.859DC`

## Objective

Convert the D13/D14 financial-normalization evidence into a reusable
path-reporting contract and PI-readable table format before any further dynamic
path interpretation for `cand_l64a_l68a_eq8a`.

## Scientific / Engineering Question

Can we reread the D12 financial-path blocker through a clear scaling contract
so future debug steps distinguish diagnostic shock size, raw normalized
financial variables, ZLB binding state, and economic non-claims?

## Baseline And Comparator

| role | artifact |
| --- | --- |
| D13 source/scale audit | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d13_financial_block_scale_sign_source_audit_2026_06_18/` |
| D14 normalization ladder | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d14_financial_normalization_shock_size_ladder_2026_06_18/` |
| D12 dynamic path audit | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_2026_06_18/` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d15_financial_path_scaling_contract_reader_table_2026_06_18/
```

Required artifacts:

```text
financial_path_scaling_contract.md
run/d12_reader_scaled_path_table.tsv
d12_scaled_reader_reinterpretation.md
d15_result.md
d15_local_check_record.md
d15_close_record.md
d15_next_boundary.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does a scaling contract make the D12 path blocker interpretable enough to choose a next debug step? |
| baseline/comparator | D12 path summary plus D13/D14 scaling evidence. |
| primary criterion | Produce a contract and reader table that explicitly reports shock sigma multiple, binding status, raw financial responses, per-shock ratios, and non-claims. |
| veto diagnostics | model/source/YAML edits; new runtime; branch pruning; policy/QE/BGS correctness claims. |
| explanatory diagnostics | D12 representative shocks re-read with D14 ratios and D13 normalization interpretation. |
| not concluded | no policy IRF, no QE transmission, no pydsge validation, no branch truth, no final BGS model, no BGS correctness. |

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

## Execution Steps

1. Create the D15 scaling contract.
2. Build a D12 reader table from existing D12/D14 TSVs.
3. Reread D12's blocker under the contract.
4. Write result, local check, close record, senior PI readout, and next boundary.
5. Update master row `0.859DC`.
