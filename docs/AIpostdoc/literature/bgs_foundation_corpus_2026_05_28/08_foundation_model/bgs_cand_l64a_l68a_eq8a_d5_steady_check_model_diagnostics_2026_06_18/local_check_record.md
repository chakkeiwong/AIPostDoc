# Local Check Record: BGS cand_l64a_l68a_eq8a D5

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| D5 plan exists | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_plan_2026_06_18.md` |
| master row exists | PASS | `0.859CL` in `docs/plans/ai_postdoc_master_program_2026-05-25.md` |
| isolated copy hash | PASS | D0-D2 source and D5 copy both `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |
| active allowed commands | PASS | `resid(1); steady; check; model_diagnostics;` active at file end |
| forbidden active command scan | PASS | no active `stoch_simul`, `simul`, `perfect_foresight`, `estimation`, `occbin`, `forecast`, `ramsey_model`, or `osr` commands |
| parser precheck | PASS | exit `0`; stdout says JSON written after parsing |
| Dynare D5 command | PASS WITH ENV WARNINGS | exit `0`; log contains residuals, steady, eigenvalues/rank condition, model diagnostics |
| residual table | PASS | 75 printed original tagged rows, 0 nonzero, max abs 0 |
| check/rank condition | PASS | 12 unstable eigenvalues for 12 forward-looking variables; rank condition verified |
| model diagnostics | PASS | no obvious problems reported |
| non-claims preserved | PASS | result and close records deny branch truth, BGS correctness, simulation/estimation/OBC claims |

## Warning Classification

The stderr warnings are recorded but do not veto D5 because command exits were 0 and the required
D5 outputs are present:

```text
dynare.m shadows a core library function
X13 binary is not available
ignoring const execution_exception& while preparing to exit
```

