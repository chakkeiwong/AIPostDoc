# Initval And Shock Policy

Date: 2026-06-13

## Policy Verdict

```text
MECHANICAL_ZERO_INITVAL_POLICY_ALLOWED_FOR_FIRST_RUNTIME_GATE_WITH_LIMITS
MECHANICAL_ZERO_SHOCK_POLICY_ALLOWED_FOR_FIRST_RUNTIME_GATE_WITH_LIMITS
```

## Why Zero Initvals Are Allowed Here

The current draft uses:

```text
model(linear);
```

For a first mechanical runtime/residual entry gate, a zero vector for endogenous variables is a
reasonable diagnostic starting point because the variables are intended as deviations/log-linear
objects in the current draft. This is not a steady-state proof and not an economic claim.

## Required Initval Block For First Runtime Gate

The first runtime gate may create an isolated runtime copy with:

```text
initval;
  all endogenous variables = 0;
  all exogenous shocks = 0;
end;
```

The actual artifact should list all 75 endogenous variables explicitly rather than rely on a hidden
default, so the runtime log is auditable.

## Shock Policy

The first runtime diagnostic should set all 11 exogenous innovations to zero. This creates a
mechanical baseline for residual diagnostics only:

```text
e_z = e_u = e_g = e_i = e_r = e_p = e_w = e_lk = e_qe_b = e_qe_k = e_cbl = 0
```

No shock standard deviations, stochastic simulation, empirical data, likelihood, or posterior work
is authorized by this policy.

## First Runtime Command Boundary

The first runtime gate, if separately authorized, should start with a narrow residual-only command
class, not a solver/simulation ladder:

```text
resid(1);
```

It should not run:

```text
steady
check
stoch_simul
perfect_foresight
estimation
likelihood
posterior
MCMC/HMC
empirical data/code
```

## Failure Interpretation Rule

If a later residual-only gate fails, the failure must be classified before any scientific inference:

| failure class | meaning | allowed next action |
| --- | --- | --- |
| syntax/runtime command failure | mechanical runtime blocker | repair only command/initval/package syntax |
| nonfinite parameter/import failure | calibration/order blocker | repair only if source-neutral and documented |
| large residual under zero init | diagnostic evidence only | map residuals to equation families and branch/guard rows |
| CBL/OBC/QE residual concentration | guard evidence only | return to guard-specific source/measurement contract |
| branch-sensitive residual concentration | candidate-world evidence only | update branch diagnostic docket, not truth claim |

## Non-Claims

Zero initvals and zero shocks do not certify:

```text
steady state
residual validity
economic correctness
empirical fit
branch truth
OBC/ZLB implementation
QE measurement
runtime readiness
```
