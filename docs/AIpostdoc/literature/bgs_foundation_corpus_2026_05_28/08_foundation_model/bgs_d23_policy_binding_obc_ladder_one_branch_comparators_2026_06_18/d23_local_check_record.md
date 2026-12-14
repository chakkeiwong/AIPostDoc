# D23 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| D23 plan exists | PASS | `docs/plans/bgs_d23_policy_binding_obc_ladder_one_branch_comparators_plan_2026_06_18.md` |
| input manifest exists | PASS | `input_manifest.md` |
| shock manifest exists | PASS | `shock_manifest.tsv` |
| adapter transfer contract exists | PASS | `adapter_transfer_contract.md` |
| generation script syntax | PASS | `python3 -m py_compile generate_d23_policy_binding_occbin.py summarize_d23_policy_binding.py` exited 0 |
| generated isolated shock files | PASS | 24 `*_d23_*.mod` files |
| generated base files | PASS | 4 `*_base.mod` files |
| candidate hash manifest | PASS | `candidate_hash_manifest.tsv` has 4 selected candidate rows |
| parser preflight | PASS | all 24 parser exits are 0 in `run/command_results.tsv` |
| Dynare/OccBin runtime | PASS | all 24 Dynare exits are 0 in `run/command_results.tsv` |
| result files | PASS | 24 saved results `.mat` files |
| result extraction | PASS | `run/path_signature_summary.tsv` has header plus 24 rows with `EXTRACT_OK` |
| branch delta table | PASS | `run/lead_relative_branch_deltas.tsv` has header plus 18 comparator rows |
| binding transition table | PASS | `run/binding_transition_summary.tsv` has header plus 6 shock rows |
| clamp check | PASS | max clamp error is about `4.22e-15` |
| no source/YAML edit | PASS | D23 wrote package files only |
| nonclaims preserved | PASS | result and close record preserve required no-claim list |

Verdict:

```text
LOCAL_CHECK_PASS_D23_POLICY_BINDING_OBC_LADDER_ONE_BRANCH_COMPARATORS_WITH_LIMITS
```
