# BGS D19 All-Eight OccBin Interaction Ladder With L64 Hotspot Plan

Date: 2026-06-18

Master-program row: `0.859DG`

## Objective

Run a bounded all-eight finite-candidate OccBin interaction ladder using the
D17 adapter and D15 scaling contract, with L64 hotspot metrics highlighted.

## Scientific / Engineering Question

Does the D17 L64 financial signature split persist across L68/EQ8 interaction
corners, or was it specific to the one-branch-away comparator context?

## Candidate Set

```text
cand_l64a_l68a_eq8a
cand_l64a_l68a_eq8b
cand_l64a_l68b_eq8a
cand_l64a_l68b_eq8b
cand_l64b_l68a_eq8a
cand_l64b_l68a_eq8b
cand_l64b_l68b_eq8a
cand_l64b_l68b_eq8b
```

## Baseline And Comparator

| role | artifact |
| --- | --- |
| D6 all-eight candidates | `bgs_eight_candidate_d6_comparator_rerun_2026_06_18/run/` |
| D15 scaling contract | `bgs_cand_l64a_l68a_eq8a_d15_financial_path_scaling_contract_reader_table_2026_06_18/financial_path_scaling_contract.md` |
| D17 adapter and extraction pattern | `bgs_d17_one_branch_away_occbin_comparator_preflight_tiny_runtime_2026_06_18/` |
| D18 L64 hotspot explanation | `bgs_d18_l64_source_timing_financial_signature_explanation_2026_06_18/` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d19_all_eight_occbin_interaction_ladder_l64_hotspot_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
candidate_hash_manifest.tsv
adapter_transfer_contract.md
shock_manifest.tsv
run/command_results.tsv
run/path_signature_summary.tsv
run/l64_group_signature_summary.tsv
run/interaction_delta_summary.tsv
d19_result.md
d19_local_check_record.md
d19_close_record.md
d19_next_boundary.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the L64 dynamic hotspot persist across all finite L68/EQ8 corners? |
| baseline/comparator | L64-A versus L64-B groups, stratified by L68 and EQ8. |
| primary criterion | All isolated candidate-shock files pass parser/runtime or produce classified blockers; group summaries show whether L64 dominates financial signatures after conditioning on L68/EQ8. |
| veto diagnostics | source/YAML edit, unplanned candidate edit, candidate pruning, branch truth, policy/QE/BGS correctness claims. |
| explanatory diagnostics | parser exit, Dynare exit, binding count, clamp error, macro/financial/QE/growth maxima, per-shock `mu`, `n`, and `lev` ratios, L64 group deltas. |
| not concluded | no branch truth, no final BGS model, no policy IRF validation, no QE transmission validation, no pydsge validation, no BGS correctness. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| all eight finite candidates | D6 and D18 | tests L64 interaction with L68/EQ8 corners | more runtime artifacts than needed if D17 already sufficient | bounded two-shock ladder only | reviewed default |
| D17 adapter | D17 all preflight/runtime pass | identical lower-bound semantics across candidates | transfer bug into untested corners | parser preflight for all 16 files | baseline adapter |
| shocks `m145`, `m175` | D17 | first-binding and stronger-binding diagnostics already discriminated L64 | EQ8 remains silent under monetary shocks | record EQ8 silence as non-claim and future shock need | diagnostic choice |
| horizon/check-ahead 32 | D17/D12 | comparable to prior path signatures | slower than needed | bounded timeout and command table | reviewed default |
| group by L64 with L68/EQ8 strata | D18 | directly tests L64 hotspot persistence | may hide nonlinear path details | keep full path table plus interaction deltas | reviewed default |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: D19 uses D6 candidate files and D17 adapter, not regenerated candidates. |
| proxy metric risk | CONTROLLED: signatures classify debug pressure only; no branch pruning or correctness promotion. |
| missing stop condition | CONTROLLED: stop on source/YAML edit need, unclassified runtime failure, or branch-truth claim. |
| unfair comparison risk | CONTROLLED: identical adapter, shock set, horizon, extraction fields, and scaling contract. |
| hidden assumption risk | RECORDED: monetary-shock ladder may not discriminate EQ8; that is an expected non-claim. |
| stale context risk | LOW: all controlling D15-D18 artifacts are dated 2026-06-18. |
| artifact-answer mismatch | PASS: all-eight group summaries directly answer the persistence/interaction question. |

Execution may proceed after this audit, beginning with isolated-copy preflight.

## Forbidden Actions

```text
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
