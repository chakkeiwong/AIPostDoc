# Local Check Record

Date: 2026-06-17

## Checks Run

| check | result | evidence |
| --- | --- | --- |
| required artifact presence | PASS | 8 required package files exist before this check record; this file adds the ninth. |
| plan presence | PASS | `docs/plans/bgs_planning_leading_candidate_debug_contract_plan_2026_06_17.md` exists. |
| master-program row | PASS | `0.859CG` exists in `docs/plans/ai_postdoc_master_program_2026-05-25.md`. |
| first target named | PASS | `cand_l64a_l68a_eq8a` appears in the main contract. |
| all eight candidates retained | PASS | main contract lists all eight `cand_l64[ab]_l68[ab]_eq8[ab]` candidates. |
| `L64-C` boundary retained | PASS | `L64-C` is non-executable unless new source/parameterized authorization exists. |
| evidence ladder coverage | PASS | D0-D8 future ladder stages are present. |
| fallback/veto coverage | PASS | branch-specific fallback table and hard veto list are present. |
| post-C.96 checklist coverage | PASS | flex, helpers, constraint surface, observables, parafunc, and priors are present. |
| guard checklist coverage | PASS | YAML authority, CBL/liquidity, OBC, observables, parafunc, C62, effective capital, bond coefficient, risk-premium scaling, branch-stress scope, and runtime scope are present. |
| runtime boundary | PASS | package states no runtime, no Dynare/pydsge run, no `.mod` edit, no YAML edit, and separate explicit authorization required. |
| no final-model/readiness claim | PASS | package states no branch truth, no singleton corrected model, no BGS correctness, no executable/runtime readiness. |

## Commands Used

```text
test -f .../planning_leading_candidate_debug_contract.md ...
rg -o "cand_l64[ab]_l68[ab]_eq8[ab]" planning_leading_candidate_debug_contract.md
rg -n "D0|D1|D2|D3|D4|D5|D6|D7|D8|veto|cannot conclude|NO_RUNTIME|NO_DYNARE_OR_PYDSGE_RUN|NO_MOD_EDIT|NO_YAML_EDIT|RUNTIME_EXECUTION_REQUIRES_SEPARATE_EXPLICIT_AUTHORIZATION" ...
rg -n "flex|helper|constraint surface|observables|parafunc|YAML authority|L64-C|CBL|OBC|C62|effective-capital|bond coefficient|risk-premium" ...
rg -n "0.859CG|bgs_planning_leading_candidate_debug_contract_plan_2026_06_17" docs/plans/...
```

## Check Verdict

```text
LOCAL_CHECK_PASS_WITH_LIMITS
DEBUG_CONTRACT_PACKAGE_COMPLETE_FOR_DOCUMENT_MODE
RUNTIME_NOT_STARTED
RUNTIME_EXECUTION_REQUIRES_SEPARATE_AUTHORIZATION
```

