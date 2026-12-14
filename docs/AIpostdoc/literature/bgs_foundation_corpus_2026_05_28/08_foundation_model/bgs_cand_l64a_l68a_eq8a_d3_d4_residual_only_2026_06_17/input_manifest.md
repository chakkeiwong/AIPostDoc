# Input Manifest

Date: 2026-06-17

## Source

| role | path | hash/status |
| --- | --- | --- |
| D0-D2 isolated source candidate | `../bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/run/cand_l64a_l68a_eq8a.mod` | `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |
| D0-D2 close record | `../bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/close_record.md` | D0-D2 accepted with limits |
| D3-D4 plan | `docs/plans/bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_plan_2026_06_17.md` | active before execution |

## Source Hazard Carried In

The D0-D2 candidate source ends with:

```text
resid(1);
steady;
check;
model_diagnostics;
```

This package therefore does not run the source file directly. It creates isolated residual-only
copies where `steady`, `check`, and `model_diagnostics` are disabled and the only active final
diagnostic is `resid(1);`.

## Candidate Status

```text
candidate_id = cand_l64a_l68a_eq8a
branch_vector = L64-A,L68-A,EQ8-A
status = planning-leading only
YAML_AS_TARGET_WITNESS_NOT_ORACLE
BRANCH_TRUTH_NOT_CERTIFIED
```

## Non-Claims At Input

```text
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_STEADY_STATE_VALIDITY
NO_BGS_CORRECTNESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```

