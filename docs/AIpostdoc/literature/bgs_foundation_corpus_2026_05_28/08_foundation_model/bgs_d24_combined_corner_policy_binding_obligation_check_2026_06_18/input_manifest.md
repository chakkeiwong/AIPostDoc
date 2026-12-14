# D24 Input Manifest

Date: 2026-06-18

Plan:

```text
docs/plans/bgs_d24_combined_corner_policy_binding_obligation_check_plan_2026_06_18.md
```

Inputs:

| input_id | path | role |
| --- | --- | --- |
| `D22_SELECTION` | `../bgs_d22_branch_evidence_synthesis_candidate_decision_gate_2026_06_18/run/candidate_decision_board.tsv` | identifies reserve combined corners |
| `D23_RESULT` | `../bgs_d23_policy_binding_obc_ladder_one_branch_comparators_2026_06_18/d23_result.md` | selected-set transition summary |
| `D23_PATHS` | `../bgs_d23_policy_binding_obc_ladder_one_branch_comparators_2026_06_18/run/path_signature_summary.tsv` | D23 reference rows for m140/m145/m175 |
| `D21_BASES` | `../bgs_d21_targeted_lambdak_qe_cbl_mechanism_diagnostic_2026_06_18/run/*_base.mod` | isolated base candidates |

Non-claims:

```text
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
