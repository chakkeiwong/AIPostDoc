# Runbook

Date: 2026-06-18

Plan:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d7_obc_zlb_adapter_preflight_plan_2026_06_18.md
```

Objective:

```text
BGS_CAND_L64A_L68A_EQ8A_D7_OBC_ZLB_ADAPTER_PREFLIGHT
```

## Scope

This package performs an isolated parser-only preflight of an OccBin-style OBC/ZLB adapter surface
for the planning-leading BGS candidate `cand_l64a_l68a_eq8a`.

It does not solve the occasionally binding constraint, simulate the model, estimate the model, run
pydsge, or claim BGS correctness.

## Command Class

Allowed command:

```text
dynare-preprocessor cand_l64a_l68a_eq8a_d7_obc_adapter.mod onlyjson json=parse notime
```

Forbidden command classes:

```text
occbin_solver
pydsge
resid
steady
check
model_diagnostics
stoch_simul
perfect_foresight_solver
estimation
likelihood/posterior
MCMC/HMC
```

