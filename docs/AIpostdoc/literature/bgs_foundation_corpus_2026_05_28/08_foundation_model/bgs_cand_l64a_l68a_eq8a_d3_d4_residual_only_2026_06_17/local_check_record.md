# Local Check Record

Date: 2026-06-17/18

## Checks

| check | result | evidence |
| --- | --- | --- |
| plan exists before runtime | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_plan_2026_06_17.md` |
| master-program row exists | PASS | row `0.859CJ` added before execution |
| source hash recorded | PASS | D0-D2 source hash `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |
| residual-only transform | PASS | generated files disable embedded `steady`, `check`, `model_diagnostics` commands |
| active command scope | PASS | exactly one active `resid(1);` per generated file |
| forbidden active command scan | PASS | no active `steady`, `check`, `model_diagnostics`, `stoch_simul`, `estimation`, `perfect_foresight`, or `simul` commands |
| parser exits | PASS | all five parser exits are 0 |
| residual exits | PASS | all five residual exits are 0 |
| residual tables captured | PASS | each Dynare log contains 75 original tagged residual rows |
| D3 zero residual | PASS | 75/75 printed tagged rows zero |
| D4 probe classification | PASS | residual signatures summarized in `run/residual_signature_matrix.tsv` |
| environment warnings recorded | PASS WITH LIMITS | warnings are present but command exits are 0 and tables are complete |
| non-claims preserved | PASS | result files state no steady/check/determinacy/BGS/branch truth claims |

## Local Verdict

```text
LOCAL_CHECK_PASS_WITH_LIMITS
D3_ZERO_INIT_RESIDUAL_ENTRY_PASS_WITH_ENVIRONMENT_WARNINGS
D4_SAME_CANDIDATE_ARTIFICIAL_RESIDUAL_PROBES_CLASSIFIED_WITH_ENVIRONMENT_WARNINGS
NO_STEADY_CHECK_MODEL_DIAGNOSTICS_RUN
NO_BRANCH_TRUTH_CLAIM
NO_BGS_CORRECTNESS_CLAIM
```

