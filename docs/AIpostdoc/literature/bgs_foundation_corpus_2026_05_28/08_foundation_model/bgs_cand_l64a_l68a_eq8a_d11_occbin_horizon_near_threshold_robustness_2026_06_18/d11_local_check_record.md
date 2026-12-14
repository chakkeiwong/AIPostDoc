# D11 Local Check Record

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| plan exists before execution | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d11_occbin_horizon_near_threshold_robustness_plan_2026_06_18.md` |
| master row patched | PASS | row `0.859CY` added before execution |
| Claude D9/D10 review considered | PASS | `docs/plans/reviews/bgs_d9_d10_occbin_debug_2026_06_18/claude_review.md` |
| isolated variants only | PASS | D11 variants under `run/`; no source candidate or YAML edit |
| manifest exists | PASS | `near_threshold_horizon_manifest.tsv` |
| parser exits | PASS | all 18 parser exits 0 |
| Dynare/OccBin exits | PASS_WITH_ENVIRONMENT_WARNINGS | all 18 Dynare exits 0 |
| intended shock column | PASS | all 18 rows have `exo_pos=5`, `exo_name=e_r` |
| horizon robustness | PASS | binding classification identical for horizons 8, 16, and 32 |
| refined threshold bracket | PASS | no binding at `-1.40`; binding at `-1.45` |
| clamp behavior | PASS | max clamp error at binding rows is near floating-point zero |
| forbidden claims avoided | PASS | result and close record carry non-claims |

Environment warnings:

```text
dynare.m shadows a core library function
X13 binary is not available
Octave "ignoring const execution_exception" on exit
```

These match prior D5-D11 warnings and are not treated as model blockers because parser, solver,
save, and extraction checks passed.

