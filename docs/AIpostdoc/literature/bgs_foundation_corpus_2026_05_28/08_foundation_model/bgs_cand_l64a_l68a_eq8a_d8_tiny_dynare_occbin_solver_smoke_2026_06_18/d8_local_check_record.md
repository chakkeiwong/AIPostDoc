# D8 Local Check Record

| check | result | evidence |
| --- | --- | --- |
| D8 plan exists | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_plan_2026_06_18.md` |
| D8 isolated copy exists | PASS | `run/cand_l64a_l68a_eq8_occbin_d8.mod` |
| source hash recorded | PASS | `run/original_d7_adapter.sha256` |
| D8 hash recorded | PASS | `run/d8_adapter.sha256` |
| initial parser preflight | PASS | exit 0 |
| initial full preprocessor | FAIL THEN REPAIRED | distinct regime-row names caused static/dynamic mismatch |
| same-name regime-row repair | PASS | bind/relax alternatives now share one equation name |
| parser after repair | PASS | exit 0 |
| full preprocessor after repair | PASS | exit 0 |
| Dynare OccBin smoke after repair | PASS WITH LIMITS | exit 0; generated results `.mat` |
| OccBin difference generated | PASS | `+cand_l64a_l68a_eq8_occbin_d8/occbin_difference.m` |
| solver called | PASS | generated driver calls `occbin.solver`; log exits 0 |
| binding regime demonstrated | FAIL CLOSED | `regime_history.regime=0`; `piecewise` and `linear` paths all zero |
| no source/YAML edit | PASS | only isolated D8 copy edited |
| no candidate-family pruning | PASS | all eight finite candidates retained |

Verdict:

```text
D8_LOCAL_CHECKS_PASS_FOR_SOLVER_PLUMBING_ONLY_BINDING_REGIME_NOT_DEMONSTRATED
```

