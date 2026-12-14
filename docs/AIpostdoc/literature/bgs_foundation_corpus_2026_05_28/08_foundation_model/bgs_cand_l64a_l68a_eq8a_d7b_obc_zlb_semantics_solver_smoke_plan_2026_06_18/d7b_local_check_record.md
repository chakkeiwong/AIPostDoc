# D7b Local Check Record

| check | result | evidence |
| --- | --- | --- |
| D7b plan exists | PASS | `docs/plans/bgs_cand_l64a_l68a_eq8a_d7b_obc_zlb_semantics_solver_smoke_plan_2026_06_18.md` |
| master row patched | PASS | row `0.859CU` present |
| input hashes recorded | PASS | `input_manifest.md` |
| `x_bar` arithmetic computed | PASS | `x_bar=-1.372901472785`; `FFR_at_xbar=0.050000000000` |
| adapter has relax row `r=rn` | PASS | D7 adapter lines 440-441 |
| adapter has bind row `r=x_bar` | PASS | D7 adapter lines 443-444 |
| adapter has bind inequality `rn < x_bar` | PASS | D7 adapter line 449 |
| adapter has relax inequality `rn >= x_bar` | PASS | D7 adapter line 449 |
| no active solver/simulation/estimation commands in D7b scope | PASS | focused regex scan returned no active matches |
| all eight finite candidates retained | PASS WITH LIMITS | D7b does not prune or modify any candidate |
| `L64-C` source boundary retained | PASS WITH LIMITS | D7b does not author or collapse `L64-C` |

Verdict:

```text
D7B_LOCAL_CHECKS_PASS_WITH_LIMITS
```

