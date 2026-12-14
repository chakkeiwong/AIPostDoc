# BGS D23 Policy-Binding/OBC Ladder With One-Branch Comparators Plan

Date: 2026-06-18

Master-program row: `0.859DK`

## Objective

Execute the D22-selected bounded policy-binding/OBC ladder on the
planning-leading candidate plus three one-branch comparators. D23 is the first
post-D22 runtime block focused on constrained-rate binding paths rather than
only branch observability or mechanism shocks.

## Scientific / Engineering Question

Do source-favored and one-branch comparator candidates produce materially
different constrained-rate binding paths and financial/QE/CBL signatures under
a bounded monetary policy shock ladder?

## Candidate Set

Selected by D22:

```text
cand_l64a_l68a_eq8a
cand_l64b_l68a_eq8a
cand_l64a_l68b_eq8a
cand_l64a_l68a_eq8b
```

Reserve, not pruned:

```text
cand_l64b_l68b_eq8a
cand_l64a_l68b_eq8b
cand_l64b_l68a_eq8b
cand_l64b_l68b_eq8b
```

## Shock Ladder

| shock label | variable | value | role |
| --- | --- | ---: | --- |
| `m130` | `e_r` | -1.30 | nonbinding comparator below threshold |
| `m140` | `e_r` | -1.40 | near-threshold nonbinding comparator |
| `m145` | `e_r` | -1.45 | first-binding one-period comparator |
| `m150` | `e_r` | -1.50 | near-threshold binding robustness |
| `m175` | `e_r` | -1.75 | multi-period binding comparator |
| `m200` | `e_r` | -2.00 | stronger binding stress, still diagnostic |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d23_policy_binding_obc_ladder_one_branch_comparators_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
candidate_hash_manifest.tsv
shock_manifest.tsv
adapter_transfer_contract.md
run/generate_d23_policy_binding_occbin.py
run/run_d23_policy_binding_occbin.sh
run/summarize_d23_policy_binding.py
run/command_results.tsv
run/path_signature_summary.tsv
run/lead_relative_branch_deltas.tsv
run/binding_transition_summary.tsv
d23_result.md
d23_local_check_record.md
d23_close_record.md
d23_next_boundary.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do branch choices change constrained-rate binding paths and branch-sensitive signatures under a bounded policy shock ladder? |
| exact baseline/comparator | `cand_l64a_l68a_eq8a` versus `cand_l64b_l68a_eq8a`, `cand_l64a_l68b_eq8a`, and `cand_l64a_l68a_eq8b`. |
| primary criterion | Parser/runtime success or classified blockers for 4 candidates x 6 shocks, plus binding-count/clamp/path-signature tables. |
| veto diagnostics | source/YAML edit, unplanned candidate equation edit, candidate pruning, branch-truth wording, policy-validation wording, missing clamp check, or extraction not using `oo_.occbin.simul.piecewise`. |
| explanatory diagnostics | parser exit, Dynare exit, binding count, first binding period, max clamp error, policy/macro/financial/QE-CBL/capital maxima, and lead-relative deltas. |
| not concluded | no branch truth, no final BGS model, no policy IRF validation, no QE/CBL transmission validation, no pydsge validation, no empirical/measurement validation, no BGS correctness. |
| preserving artifact | this plan plus D23 package files above. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| four selected candidates | D22 branch decision board | isolates each live branch dimension while keeping runtime bounded | missing combined-corner interaction | reserve combined corners and name follow-up trigger | reviewed default |
| six `e_r` shocks | D14-D19 scaling evidence | spans nonbinding, first-binding, and multi-period binding regions | too narrow to validate policy behavior | record binding counts and non-claims | diagnostic ladder |
| horizon/check-ahead 32 | D17-D21 adapter | comparable path window and known extraction field | misses longer-horizon transitions | D23 cannot claim policy validation | baseline adapter |
| D21 base isolated files | D21 all effective runtime pass | carries current working candidate family and adapter lineage | propagates adapter artifact | parser preflight and clamp extraction | reviewed default |
| same-file retry for one-off wrapper failures | D21 failure-classification amendment | avoids overreacting to transient wrapper/workspace errors | hides real failure | preserve retry table and block on repeated failure | reviewed default |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: D22 selected source-favored planning lead as baseline and one-branch comparators as stress tests. |
| proxy metric risk | CONTROLLED: binding/path signatures classify branch sensitivity only; they cannot validate policy IRFs or branch truth. |
| missing stop condition | CONTROLLED: stop on source/YAML edit need, unclassified parser/runtime failure after retry, missing result extraction, or overclaiming. |
| unfair comparison risk | CONTROLLED: all selected candidates use identical shocks, horizon, adapter, and extraction logic. |
| hidden assumption risk | RECORDED: D23 uses diagnostic shocks and a diagnostic lower-bound adapter; it may reveal adapter/semantics issues rather than model truth. |
| stale context risk | LOW: D22 and D17-D21 artifacts are dated 2026-06-18. |
| artifact-answer mismatch | PASS: D23 directly tests the constrained-rate path selected by D22. |

Execution may proceed after this audit, beginning with isolated-copy generation
and parser preflight.

## Forbidden Actions

```text
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
