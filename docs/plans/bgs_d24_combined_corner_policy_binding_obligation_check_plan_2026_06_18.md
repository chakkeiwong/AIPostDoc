# BGS D24 Combined-Corner Policy-Binding Obligation Check Plan

Date: 2026-06-18

Master-program row: `0.859DL`

## Objective

Run the D23-recommended combined-corner obligation check on the four reserve
finite candidates. D23 showed branch-invariant binding transitions for the
planning lead and one-branch comparators. D24 tests whether the reserved
combined corners preserve that transition or reveal interaction effects.

## Scientific / Engineering Question

Do the four reserved combined-corner candidates preserve the D23
nonbinding/first-binding/multi-period binding pattern under a bounded policy
shock subset?

## Candidate Set

Reserve candidates from D22/D23:

```text
cand_l64b_l68b_eq8a
cand_l64a_l68b_eq8b
cand_l64b_l68a_eq8b
cand_l64b_l68b_eq8b
```

Reference, not rerun in D24:

```text
D23 selected-set binding transition:
m140 -> all nonbinding
m145 -> all one-period binding at period 2
m175 -> all three-period binding starting period 1
```

## Shock Ladder

| shock label | variable | value | role |
| --- | --- | ---: | --- |
| `m140` | `e_r` | -1.40 | near-threshold nonbinding reference |
| `m145` | `e_r` | -1.45 | first-binding one-period reference |
| `m175` | `e_r` | -1.75 | multi-period binding reference |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d24_combined_corner_policy_binding_obligation_check_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
candidate_hash_manifest.tsv
shock_manifest.tsv
adapter_transfer_contract.md
run/generate_d24_combined_corner_occbin.py
run/run_d24_combined_corner_occbin.sh
run/summarize_d24_combined_corner.py
run/command_results.tsv
run/path_signature_summary.tsv
run/d23_reference_comparison.tsv
run/binding_transition_summary.tsv
d24_result.md
d24_local_check_record.md
d24_close_record.md
d24_next_boundary.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Do reserved combined corners preserve the D23 binding transition on a nonbinding/first-binding/multi-period shock subset? |
| exact baseline/comparator | D23 selected-set transition for `m140`, `m145`, `m175`. |
| primary criterion | Parser/runtime success or classified blockers for 4 candidates x 3 shocks, plus binding-count/clamp/path-signature tables compared to D23 reference. |
| veto diagnostics | source/YAML edit, unplanned candidate equation edit, candidate pruning, branch-truth wording, policy-validation wording, missing clamp check, or extraction not using `oo_.occbin.simul.piecewise`. |
| explanatory diagnostics | parser exit, Dynare exit, binding count, first binding period, max clamp error, financial/macro/QE-CBL/capital maxima, and D23 reference agreement. |
| not concluded | no branch truth, no final BGS model, no policy IRF validation, no QE/CBL transmission validation, no pydsge validation, no empirical/measurement validation, no BGS correctness. |
| preserving artifact | this plan plus D24 package files above. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| four reserve candidates | D22/D23 | closes combined-corner obligation left by D23 | misses selected-set rerun drift | compare to D23 reference table, no rerun claim | reviewed default |
| three shocks | D23 transition table | covers nonbinding, first-binding, multi-period binding states | misses stronger `m200` stress | D24 can nominate full all-eight report or wider ladder if mismatch appears | diagnostic subset |
| horizon/check-ahead 32 | D17-D23 adapter | comparable path window | misses long-horizon transitions | no policy-validation claim | baseline adapter |
| D21 base files | D21/D23 generation lineage | contains all eight isolated base candidates | source drift | hash manifest and parser preflight | reviewed default |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: D24 compares only to the D23 transition pattern, not to branch truth. |
| proxy metric risk | CONTROLLED: binding agreement is a coverage diagnostic, not policy validation. |
| missing stop condition | CONTROLLED: stop on unclassified parser/runtime failure, missing extraction, or need for source/YAML edit. |
| unfair comparison risk | CONTROLLED: same shocks, horizon, adapter, and extraction logic as D23 subset. |
| hidden assumption risk | RECORDED: three-shock subset is an obligation check, not full stress coverage. |
| stale context risk | LOW: D23 artifact is same-day and active predecessor. |
| artifact-answer mismatch | PASS: D24 directly tests the D23 remaining combined-corner interaction gap. |

Execution may proceed after this audit.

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
