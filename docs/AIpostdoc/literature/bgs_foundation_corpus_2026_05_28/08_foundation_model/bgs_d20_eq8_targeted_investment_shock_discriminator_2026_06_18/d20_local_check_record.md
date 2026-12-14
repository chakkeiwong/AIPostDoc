# D20 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| D20 plan exists | PASS | `docs/plans/bgs_d20_eq8_targeted_investment_shock_discriminator_plan_2026_06_18.md` |
| master row active before close | PASS | row `0.859DH` was active before D20 close. |
| input manifest exists | PASS | `input_manifest.md` |
| candidate hash manifest exists | PASS | `candidate_hash_manifest.tsv` |
| shock manifest exists | PASS | `shock_manifest.tsv` |
| adapter transfer contract exists | PASS | `adapter_transfer_contract.md` |
| isolated copies only | PASS | D20 files live under the D20 package `run/` directory. |
| parser preflight | PASS | all 16 parser exits are 0 in `run/command_results.tsv`. |
| Dynare/OccBin runtime | PASS | all 16 Dynare exits are 0 in `run/command_results.tsv`. |
| result extraction | PASS_AFTER_REPAIR | first attempt used empty `oo_.endo_simul`; repaired extractor reads `oo_.occbin.simul.piecewise`. |
| path extraction | PASS | `run/path_signature_summary.tsv` has header plus 16 rows with `EXTRACT_OK`. |
| pair/group summaries | PASS | `run/eq8_pair_delta_summary.tsv` and `run/eq8_group_signature_summary.tsv`. |
| no source/YAML edit | PASS | D20 copied isolated D19 base files and wrote D20 package files only. |
| nonclaims preserved | PASS | result and close record preserve required no-claim list. |

Verdict:

```text
LOCAL_CHECK_PASS_D20_EQ8_TARGETED_INVESTMENT_SHOCK_DISCRIMINATOR_WITH_LIMITS
```
