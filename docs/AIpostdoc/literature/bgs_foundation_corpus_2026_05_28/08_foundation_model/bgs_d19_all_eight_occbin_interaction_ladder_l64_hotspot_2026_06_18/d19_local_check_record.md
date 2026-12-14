# D19 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| D19 plan exists | PASS | `docs/plans/bgs_d19_all_eight_occbin_interaction_ladder_l64_hotspot_plan_2026_06_18.md` |
| master row active before close | PASS | row `0.859DG` was active before D19 close. |
| input manifest exists | PASS | `input_manifest.md` |
| candidate hash manifest exists | PASS | `candidate_hash_manifest.tsv` |
| shock manifest exists | PASS | `shock_manifest.tsv` |
| adapter contract exists | PASS | `adapter_transfer_contract.md` |
| isolated copies only | PASS | D19 files live under the D19 package `run/` directory. |
| parser preflight | PASS | all 16 parser exits are 0 in `run/command_results.tsv`. |
| Dynare/OccBin runtime | PASS | all 16 Dynare exits are 0 in `run/command_results.tsv`. |
| path extraction | PASS | `run/path_signature_summary.tsv` has header plus 16 rows. |
| group summaries | PASS | `run/l64_group_signature_summary.tsv` and `run/interaction_delta_summary.tsv`. |
| no source/YAML edit | PASS | no source candidate or YAML edited. |
| nonclaims preserved | PASS | result and close record preserve required no-claim list. |

Verdict:

```text
LOCAL_CHECK_PASS_D19_ALL_EIGHT_OCCBIN_INTERACTION_LADDER_L64_HOTSPOT_WITH_LIMITS
```
