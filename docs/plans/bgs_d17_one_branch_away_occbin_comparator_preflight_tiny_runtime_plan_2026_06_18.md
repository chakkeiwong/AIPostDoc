# BGS D17 One-Branch-Away OccBin Comparator Preflight And Tiny Runtime Plan

Date: 2026-06-18

Master-program row: `0.859DE`

## Objective

Run a branch-preserving one-branch-away OccBin comparator for the BGS
planning-leading candidate after D16 concluded that same-candidate path reread
is no longer the main bottleneck.

## Scientific / Engineering Question

Do the three closest retained branch alternatives produce materially different
diagnostic OccBin path signatures from the planning-leading candidate under the
same D9-D12 lower-bound adapter and D15 scaling contract?

## Comparator Set

| role | candidate | branch isolated |
| --- | --- | --- |
| lead | `cand_l64a_l68a_eq8a` | planning-leading reference |
| EQ8 comparator | `cand_l64a_l68a_eq8b` | BGS capital-law factor versus SW/Pfeifer no-factor |
| L68 comparator | `cand_l64a_l68b_eq8a` | bank-held entrant assets versus YAML total `k,b` |
| L64 comparator | `cand_l64b_l68a_eq8a` | code/Euler negative lagged `rd(-1)` versus printed C.75 positive sign |

## Baseline And Prior Evidence

| role | artifact |
| --- | --- |
| D6 candidate files | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_eight_candidate_d6_comparator_rerun_2026_06_18/run/` |
| D9 adapter pattern | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_2026_06_18/` |
| D12 path audit | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_2026_06_18/` |
| D15 scaling contract | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d15_financial_path_scaling_contract_reader_table_2026_06_18/financial_path_scaling_contract.md` |
| D16 decision | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d16_scaled_path_plausibility_branch_comparator_decision_2026_06_18/d16_decision.md` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d17_one_branch_away_occbin_comparator_preflight_tiny_runtime_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
candidate_hash_manifest.tsv
adapter_transfer_contract.md
shock_manifest.tsv
run/command_results.tsv
run/path_signature_summary.tsv
d17_result.md
d17_local_check_record.md
d17_close_record.md
d17_next_boundary.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do one-branch-away retained candidates differ materially in tiny OccBin diagnostic signatures? |
| baseline/comparator | lead `cand_l64a_l68a_eq8a` versus three one-branch-away comparators. |
| primary criterion | All planned isolated candidates pass parser/full-preprocessor/runtime or yield classified fixable blockers, and path signatures are summarized with D15 scaling. |
| veto diagnostics | source/YAML edit, unplanned candidate edit, candidate pruning, treating tiny runtime as branch truth, policy/QE/BGS correctness claims. |
| explanatory diagnostics | parser exit, Dynare exit, binding count, clamp error, max macro/financial/QE-growth groups, per-shock financial ratios. |
| not concluded | no branch truth, no final BGS model, no policy IRF validation, no QE transmission validation, no pydsge validation, no BGS correctness. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| one-branch-away comparator set | D16 and post-D6 ranking | isolates EQ8/L68/L64 before all-eight interaction ladder | interaction-corner issue missed | if one-branch signatures are inconclusive, later all-eight D18 | reviewed default for D17 |
| D9-D12 OccBin adapter | prior successful lead-candidate D9-D12 runs | same lower-bound semantics and shock-injection repair already passed | mechanical transfer mismatch to comparator files | parser/full-preprocessor before runtime | baseline adapter |
| shocks `-1.45`, `-1.75` | D12 representative first-binding and stronger-binding shocks | small enough for tiny ladder, large enough to test binding | shock-size artifacts dominate economic interpretation | D15 ratios and sigma multiples reported | diagnostic choice |
| horizon/check-ahead 32 | D12 representative path audit | matches saved lead reference | slower than needed but comparable | bounded runtime and command exits | reviewed default |
| no all-eight runtime in D17 | D16 decision | keeps first branch-comparison discriminating and cheap | misses multi-branch interactions | record D18 all-eight condition if needed | reviewed default |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: D17 uses D6 accepted candidates and D9-D12 adapter, not regenerated candidates. |
| proxy metric risk | CONTROLLED: tiny path signatures are diagnostic only; no branch pruning or correctness promotion. |
| missing stop condition | CONTROLLED: stop on source/YAML edit need, unclassified parser/runtime failure, or branch-truth temptation. |
| unfair comparison risk | CONTROLLED: same adapter, shocks, horizon, and extraction fields for all four candidates. |
| hidden assumption risk | RECORDED: D17 assumes the D9 adapter transfer is valid only after parser/full-preprocessor success. |
| stale context risk | LOW: all referenced artifacts are dated 2026-06-18. |
| artifact-answer mismatch | PASS: runtime summaries directly answer the D17 one-branch-away signature question. |

Execution may proceed after this audit, beginning with isolated-copy preflight.

## Execution Steps

1. Create the D17 package and manifests.
2. Copy the four D6 `.mod` candidates into isolated D17 run files.
3. Mechanically transfer the D9-D12 OccBin adapter into isolated copies only.
4. Run parser/full-preprocessor preflight for each isolated candidate-shock file.
5. Run bounded Dynare/OccBin only for files that pass preflight.
6. Extract path signatures and D15-scaled financial ratios.
7. Write result, local check, close record, senior PI readout, and next boundary.
8. Patch master row `0.859DE`.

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
