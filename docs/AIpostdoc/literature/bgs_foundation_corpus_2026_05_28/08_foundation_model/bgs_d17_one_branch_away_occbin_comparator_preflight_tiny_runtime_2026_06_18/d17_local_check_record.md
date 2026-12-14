# D17 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| D17 plan exists | PASS | `docs/plans/bgs_d17_one_branch_away_occbin_comparator_preflight_tiny_runtime_plan_2026_06_18.md` |
| master row active before close | PASS | row `0.859DE` was active before D17 close. |
| input manifest exists | PASS | `input_manifest.md` |
| candidate hash manifest exists | PASS | `candidate_hash_manifest.tsv` |
| shock manifest exists | PASS | `shock_manifest.tsv` |
| adapter transfer contract exists | PASS | `adapter_transfer_contract.md` |
| isolated copies only | PASS | D17 files live under the D17 package `run/` directory. |
| parser preflight | PASS | all 8 parser exits are 0 in `run/command_results.tsv`. |
| Dynare/OccBin runtime | PASS | all 8 Dynare exits are 0 in `run/command_results.tsv`. |
| result extraction | PASS | `run/path_signature_summary.tsv` and `run/lead_relative_branch_deltas.tsv`. |
| D15 scaling fields | PASS | table reports sigma multiples and per-shock `mu`, `n`, and `lev` ratios. |
| no source/YAML edit | PASS | D17 copied from D6 and wrote isolated files only. |
| nonclaims preserved | PASS | result and close record preserve required no-claim list. |

Verdict:

```text
LOCAL_CHECK_PASS_D17_ONE_BRANCH_AWAY_OCCBIN_COMPARATOR_WITH_LIMITS
```
