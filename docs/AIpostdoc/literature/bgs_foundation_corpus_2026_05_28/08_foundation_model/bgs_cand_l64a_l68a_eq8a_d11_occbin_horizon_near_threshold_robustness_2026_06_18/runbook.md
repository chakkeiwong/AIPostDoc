# D11 Runbook

Date: 2026-06-18

Plan:
`docs/plans/bgs_cand_l64a_l68a_eq8a_d11_occbin_horizon_near_threshold_robustness_plan_2026_06_18.md`

## Objective

Test whether the D10 near-threshold ZLB binding bracket remains stable when the OccBin simulation
and check-ahead horizons increase from 8 to 16 and 32.

## Grid

Shock grid:

```text
-1.25, -1.30, -1.35, -1.40, -1.45, -1.50
```

Horizon grid:

```text
8, 16, 32
```

Each run uses the D9 two-period surprise-shock interface:

```mod
shocks(surprise);
  var e_r;
  periods 1, 2;
  values <shock>, 0;
end;
```

and:

```mod
occbin_solver(simul_periods=<horizon>, simul_check_ahead_periods=<horizon>);
```

## Output

Full table:

```text
run/near_threshold_horizon_results.tsv
```

## Non-Claims

D11 is an adapter-level robustness diagnostic only. It does not certify BGS correctness, branch
truth, policy IRFs, QE transmission, pydsge validation, estimation readiness, or final model status.

