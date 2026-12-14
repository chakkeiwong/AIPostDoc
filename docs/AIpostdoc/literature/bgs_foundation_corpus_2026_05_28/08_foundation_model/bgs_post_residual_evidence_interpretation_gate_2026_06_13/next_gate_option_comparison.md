# Next Gate Option Comparison

Date: 2026-06-13

## Decision Question

```text
What should happen after residual-only success?
```

## Options

| option | description | value | risk | verdict |
| --- | --- | --- | --- | --- |
| A. Immediate Dynare `check` on active branch | authorize `check` for L64-A/L68-A/EQ8-A only | tests determinacy of the current active draft | over-promotes a still-uncertified branch; failure/success may be misread as science | defer |
| B. Generated-code and auxiliary audit only | continue inspecting generated files without new runtime | clarifies Dynare transformation and auxiliary handling | does not discriminate branches | already done enough for next decision |
| C. Branch-stress residual sensitivity portfolio | create isolated comparator copies and run parser/residual-only diagnostics at zero and nonzero diagnostic points | tests whether retained branches are mechanically distinct and reveals branch-sensitive residual signatures before `check` | requires branch-edit authorization and careful non-claims | recommended |
| D. Source-led derivation repair before any more runtime | return to paper/code derivations for L64/L68/EQ8/CBL/OBC/QE | strongest scientific discipline | delays runtime discrimination; may still need diagnostics later | keep as parallel/repair path, not sole next gate |
| E. Simulation/estimation/pydsge | jump to broader runtime or empirical work | none at this stage | violates evidence ladder | reject |

## Recommended Next Gate

```text
BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_GATE
```

This gate should be separately authorized because it creates branch-comparator model-file copies and
runs residual diagnostics. It should remain residual-only and should not run `steady`, `check`,
solver, simulation, estimation, likelihood, posterior, MCMC/HMC, or empirical code.

## Why Not Immediate `check`

`check` is scientifically tempting after zero residuals, but it would test only the current active
branch. Since L64/L68/EQ8 retained branches remain live, a `check` pass could falsely encourage
singleton-model thinking. A `check` failure could also be ambiguous: it might reflect the active
branch, a guard placeholder, the CBL convention, or a broader source reconstruction issue.

Before `check`, we should know whether retained branch alternatives are mechanically distinct and
which rows/signs/timing choices drive differences.

## Why Branch-Stress Residual Sensitivity Is Better

Zero residuals alone have weak power. A branch-stress residual sensitivity gate can add
discrimination without jumping to solver validity:

- create isolated branch variants;
- confirm each variant parses;
- run residual-only diagnostics under zero baseline to catch mechanical blockers;
- run documented nonzero diagnostic init/hist probes targeted at branch-sensitive rows;
- compare generated equations and residual signatures;
- preserve non-claims and retained-branch status.

## Option Verdict

```text
RECOMMEND_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_BEFORE_DYNARE_CHECK
```
