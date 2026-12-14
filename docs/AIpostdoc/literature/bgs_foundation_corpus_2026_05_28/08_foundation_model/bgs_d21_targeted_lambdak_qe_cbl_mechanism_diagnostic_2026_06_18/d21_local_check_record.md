# D21 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| D21 plan exists | PASS | `docs/plans/bgs_d21_targeted_lambdak_qe_cbl_mechanism_diagnostic_plan_2026_06_18.md` |
| runtime failure classification amendment exists | PASS | plan section `Runtime Failure Classification Amendment` |
| master row active before close | PASS | row `0.859DI` was active before D21 close |
| input manifest exists | PASS | `input_manifest.md` |
| candidate hash manifest exists | PASS | `candidate_hash_manifest.tsv` |
| shock manifest exists | PASS | `shock_manifest.tsv` |
| adapter transfer contract exists | PASS | `adapter_transfer_contract.md` |
| isolated copies only | PASS | D21 files live under the D21 package `run/` directory |
| parser preflight | PASS | all 64 parser exits are 0 in `run/command_results.tsv` |
| first-pass Dynare/OccBin runtime | PASS_WITH_ONE_RETRY_REQUIRED | 63 of 64 first-pass Dynare exits are 0 in `run/command_results.tsv` |
| retry classification | PASS | `run/retry_results.tsv` records same-file retry exit 0 for `cand_l64b_l68b_eq8b_d21_cbl_m025.mod` |
| effective Dynare/OccBin runtime | PASS | `run/path_signature_summary.tsv` records 64 effective Dynare exits 0 |
| result extraction | PASS | `run/path_signature_summary.tsv` has header plus 64 rows with `EXTRACT_OK` |
| branch/mechanism summaries | PASS | `run/branch_delta_summary.tsv` and `run/mechanism_group_summary.tsv` |
| summarizer syntax | PASS | `python3 -m py_compile summarize_d21_mechanism.py generate_d21_mechanism_occbin.py` exited 0 |
| no source/YAML edit | PASS | D21 wrote package files only; no source `.mod` or YAML edits |
| nonclaims preserved | PASS | result and close record preserve required no-claim list |

Verdict:

```text
LOCAL_CHECK_PASS_D21_TARGETED_LAMBDAK_QE_CBL_MECHANISM_DIAGNOSTIC_WITH_LIMITS
```
