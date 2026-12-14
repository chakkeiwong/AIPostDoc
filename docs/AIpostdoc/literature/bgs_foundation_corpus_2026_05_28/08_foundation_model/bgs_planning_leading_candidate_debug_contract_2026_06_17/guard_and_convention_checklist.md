# Guard And Convention Checklist

Date: 2026-06-17

## Purpose

Name the non-branch guards that must be visible before future debug output is interpreted.

## Checklist

| guard id | guard/convention | future pass condition | future veto if absent | affects |
| --- | --- | --- | --- | --- |
| `GC-001` | YAML authority boundary | YAML labelled `TARGET_CODE_WITNESS_NOT_ORACLE` | YAML used to overrule paper/predecessor without branch logic | all rows |
| `GC-002` | `L64-C` source boundary | `L64-C` listed as non-executable source/timing boundary | fake-authored as ninth candidate | C.75 and shadow values |
| `GC-003` | CBL/liquidity level-vs-GDP/log convention | bank-equation liquidity and observable/process liquidity distinguished | liquidity log of zero-steady-state object or silent unit change | C.41, C.71, C.81, observables |
| `GC-004` | OBC/ZLB method semantics | constrained object, bind/relax semantics, and method route stated | interpreting constraint row as full ZLB solution | policy/ZLB/QE results |
| `GC-005` | observable/data boundary | observables classified as measurement equations with no empirical claim | using observable fit/failure as structural truth | measurement and empirical layer |
| `GC-006` | parafunc/steady-state witness status | parafunc formulas labelled copied/transformed/blocked | treating parafunc formulas as proof or arbitrary init | steady values, bank coefficients |
| `GC-007` | C62 capital-return timing | C62 linked to effective capital, lagged q, MC/MPK payoff terms | capital-return residual interpreted without timing contract | capital return, bank returns |
| `GC-008` | effective-capital notation | installed capital, effective capital services, utilization-adjusted capital distinguished | timing shift hidden in common `k` notation | C.61, C.63, C.65, EQ8, C62 |
| `GC-009` | bond coefficient C.47/C.79 | coefficient names and timing mapped before final bond-return claim | fiscal coefficient confused with bond-price coefficient | C.47, C.79, market clearing |
| `GC-010` | deposit/risk-premium scaling | C.52-C.54 scaling convention stated | Euler/Fisher/deposit wedge scale silently changed | consumption Euler, deposit bridge, q/capital returns |
| `GC-011` | branch-stress evidence scope | residual signatures labelled artificial/explanatory | residual probe used as final branch truth | L64/L68/EQ8 ranking |
| `GC-012` | runtime scope | exact authorized command set stated before execution | extra solver/simulation/estimation commands appear | all runtime claims |

## Guard Interpretation

These guards are not excuses to avoid work. They are the difference between a useful debug run and
a run whose success cannot be interpreted.

If a guard fails:

```text
do not patch the model ad hoc
do not promote another branch automatically
write the guard failure and route to fallback/veto policy
```

## Checklist Verdict

```text
GUARD_AND_CONVENTION_CHECKLIST_CREATED
NON_BRANCH_GUARDS_VISIBLE_BEFORE_FUTURE_DEBUG
```

