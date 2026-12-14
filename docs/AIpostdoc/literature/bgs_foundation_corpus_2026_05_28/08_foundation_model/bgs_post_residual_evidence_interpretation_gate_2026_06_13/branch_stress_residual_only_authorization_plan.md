# Branch-Stress Residual-Only Authorization Plan

Date: 2026-06-13

## Recommended Human Decision

```text
AUTHORIZE_BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_GATE
```

## Proposed Objective

```text
BGS_BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_GATE
```

Build an isolated branch-comparator portfolio and run residual-only diagnostics to see whether
retained L64/L68/EQ8 alternatives are mechanically distinct and where branch-sensitive residual
signatures concentrate.

## Proposed Comparator Portfolio

| comparator | branch vector | purpose |
| --- | --- | --- |
| `BASE-A` | L64-A, L68-A, EQ8-A | current active planning branch |
| `L64-B` | printed-source positive `rd(-1)` stress branch; L68-A; EQ8-A | test L64 sign alternative |
| `L64-C` | timing/identity hazard fallback branch; L68-A; EQ8-A | preserve unresolved L64 ambiguity if enough equation detail exists |
| `L68-B` | L64-A; YAML total `k(-1), b(-1)` entrant net-worth comparator; EQ8-A | test entrant asset-base alternative |
| `EQ8-B` | L64-A; L68-A; SW/Pfeifer no-extra-factor capital accumulation comparator | test capital-accumulation shock scaling alternative |

If any comparator lacks enough precise source-equation detail to author safely, the gate must close
that comparator as:

```text
BRANCH_COMPARATOR_BLOCKED_PENDING_SOURCE_PRECISE_EQUATION
```

not invent it.

## Allowed Commands If Authorized

```text
create isolated comparator copies
edit only documented branch rows in isolated copies
run parser/preprocessor checks
run residual-only diagnostics with `resid(1);`
run documented nonzero diagnostic init/hist probes if they are residual-only
capture generated-code diffs and residual signatures
write branch-stress classification and next-gate decision
```

## Forbidden Commands

```text
steady
check
stoch_simul
perfect_foresight
solver
simulation
estimation
likelihood
posterior
MCMC/HMC
empirical data/code
YAML edit
branch truth promotion
singleton/corrected model claim
BGS correctness claim
runtime readiness claim
```

## Probe Design Principle

Zero-init residuals are necessary but not sufficient because many linear branch variants will also
vanish at zero. The branch-stress gate should add nonzero diagnostic probes that are:

- row-targeted;
- source-neutral;
- small and explicit;
- not data or calibration claims;
- not steady-state claims;
- not used as promotion criteria by themselves.

Examples of target families:

| target | probe purpose |
| --- | --- |
| L64 rows 25-29 | expose sign/timing consequences of `rd`, `omeg`, `nu_n`, and `mu` terms |
| L68 row 30 | expose entrant net-worth asset-base differences |
| EQ8 rows 19 and 49 | expose capital-accumulation shock scaling differences |
| CBL rows 24, 29, 70, 71 | check whether CBL unit conventions affect residual signatures |
| QE rows 68-75 | check measurement-facing residual sensitivity without empirical claims |

## Primary Criterion

The branch-stress gate should close when:

```text
each safely authorable comparator has parser/residual evidence and branch-sensitive residual signatures classified,
or each unauthorable comparator is blocked with a precise source-equation blocker.
```

## Non-Claims

This future gate would not certify:

```text
branch truth
BGS correctness
steady-state validity
determinacy
simulation validity
empirical replication
executable readiness
runtime readiness
```

## Authorization Plan Verdict

```text
BRANCH_STRESS_RESIDUAL_SENSITIVITY_PORTFOLIO_READY_FOR_SEPARATE_AUTHORIZATION_WITH_LIMITS
```
