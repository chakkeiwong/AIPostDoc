# Local Check Record

Date: 2026-06-17

## Checks

| check | result | evidence |
| --- | --- | --- |
| plan exists | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_plan_2026_06_17.md` exists. |
| master-program row exists | PASS | row `0.859CI` added. |
| package directory exists | PASS | D0-D2 package directory exists under `08_foundation_model/`. |
| D0 contract preflight | PASS | target, retained candidates, `L64-C`, D0-D2 ladder, post-C.96 checklist, guard checklist, fallback/veto policy, and non-claims present. |
| D1 isolated hash | PASS | source and isolated `.mod` hashes match: `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c`. |
| D2 parser exit | PASS | `dynare-preprocessor ... onlyjson json=parse notime` exited 0. |
| parser logs | PASS | stdout captured; stderr empty. |
| parse JSON | PASS | `run/cand_l64a_l68a_eq8a/model/json/modfile.json` created. |
| equation entry count | PASS | text inspection found 75 `lhs` model-equation entries. |
| forbidden command artifact search | PASS | no residual/steady/check/diagnostic/Octave/Dynare solver log artifact was created. |
| parsed-but-not-executed statements flagged | PASS | JSON contains `resid(1)`, `steady`, `check`, and `model_diagnostics` as parsed statements only; result file flags this explicitly. |
| non-claims preserved | PASS | close/result records forbid branch truth, singleton corrected model, BGS correctness, executable readiness, and runtime readiness beyond parser acceptance. |

## Commands Used For Checks

```text
rg -n ... planning_leading_candidate_debug_contract.md
rg -n ... runtime_evidence_ladder_contract.md
rg -n ... authorization_boundary.md
rg -n ... post_c96_inclusion_checklist.md
rg -n ... guard_and_convention_checklist.md
rg -n ... fallback_and_veto_policy.md
sha256sum source isolated_copy
wc -l source isolated_copy
command -v dynare-preprocessor
dpkg-query -W -f='${Version}\n' dynare
timeout 60 dynare-preprocessor cand_l64a_l68a_eq8a.mod onlyjson json=parse notime
find . -maxdepth 4 -type f
wc -c logs/cand_l64a_l68a_eq8a_parser_stdout.log logs/cand_l64a_l68a_eq8a_parser_stderr.log
rg -c '"lhs"' cand_l64a_l68a_eq8a/model/json/modfile.json
find . -maxdepth 4 -type f | rg 'resid|steady|check|diagnostic|octave|dynare.log|simulation|estimation|posterior|mcmc|hmc'
```

## Local Verdict

```text
LOCAL_CHECK_PASS_WITH_LIMITS
D0_CONTRACT_PREFLIGHT_PASS
D1_ISOLATED_FILE_HASH_MATCH
D2_PARSER_EXIT_0
PARSE_JSON_ARTIFACT_CREATED
NO_RESIDUAL_STEADY_CHECK_RUN
NO_BGS_CORRECTNESS_CLAIM
```

