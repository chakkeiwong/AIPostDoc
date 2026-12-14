# D24 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| D24 plan exists | PASS | `docs/plans/bgs_d24_combined_corner_policy_binding_obligation_check_plan_2026_06_18.md` |
| input manifest exists | PASS | `input_manifest.md` |
| shock manifest exists | PASS | `shock_manifest.tsv` |
| adapter transfer contract exists | PASS | `adapter_transfer_contract.md` |
| generation script syntax | PASS | `python3 -m py_compile generate_d24_combined_corner_occbin.py summarize_d24_combined_corner.py` exited 0 |
| generated isolated shock files | PASS | 12 `*_d24_*.mod` files |
| generated base files | PASS | 4 `*_base.mod` files |
| candidate hash manifest | PASS | `candidate_hash_manifest.tsv` has 4 reserve candidate rows |
| parser preflight | PASS | all 12 parser exits are 0 in `run/command_results.tsv` |
| Dynare/OccBin runtime | PASS | all 12 Dynare exits are 0 in `run/command_results.tsv` |
| result files | PASS | 12 saved results `.mat` files |
| result extraction | PASS | `run/path_signature_summary.tsv` has header plus 12 rows with `EXTRACT_OK` |
| D23 reference comparison | PASS | `run/d23_reference_comparison.tsv` has header plus 12 rows and all binding/first-period matches are true |
| binding transition table | PASS | `run/binding_transition_summary.tsv` has header plus 3 shock rows |
| clamp check | PASS | max clamp error is about `6.44e-15` |
| no source/YAML edit | PASS | D24 wrote package files only |
| nonclaims preserved | PASS | result and close record preserve required no-claim list |

Verdict:

```text
LOCAL_CHECK_PASS_D24_COMBINED_CORNER_POLICY_BINDING_OBLIGATION_CHECK_WITH_LIMITS
```
