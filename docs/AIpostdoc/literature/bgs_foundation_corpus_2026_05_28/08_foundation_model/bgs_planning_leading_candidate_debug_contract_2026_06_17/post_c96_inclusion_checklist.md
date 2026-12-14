# Post-C.96 Inclusion Checklist

Date: 2026-06-17

## Purpose

A future debug package must not test an Appendix-C-only approximation while believing it is testing
the BGS full system. This checklist must be completed before runtime interpretation.

## Checklist

| check id | witness family | required future status | pass condition | fail condition |
| --- | --- | --- | --- | --- |
| `P96-001` | declarations and constrained variable | declared/carry-forward | `r` constrained object and full variable universe visible | notional `rn` and actual `r` conflated |
| `P96-002` | sticky macro rows | copied or source-transformed | C.52-C.68/SW-BGS macro rows present with EQ8 metadata | sticky macro backbone missing or branch metadata absent |
| `P96-003` | banking rows | copied or source-transformed | C.69-C.77 rows present with L64/L68 metadata | L64/L68 branch hidden in syntax |
| `P96-004` | fiscal/market clearing | copied or source-transformed | asset clearing shows household, bank, and QE/central-bank holdings | L68 tested without portfolio accounting |
| `P96-005` | flex-price/flex-wage block | required for policy/output-gap debug | flex block present or explicit scoped block says policy/output-gap debug forbidden | output gap used without `yf`/flex-system definition |
| `P96-006` | helper premia/leverage/growth/QE rows | required for diagnostic/observable debug | helper definitions present or measurements scoped out | GZ spread/leverage/growth interpreted from undefined helpers |
| `P96-007` | shock/QE/policy rows | required for policy/QE debug | notional rate, constrained rate, QE rules, and shocks visible | QE/ZLB dynamics detached from target witness |
| `P96-008` | constraint surface | required for OBC/ZLB debug | constraint surface present with method-semantics label | `r = rn` treated as full max/ZLB solution |
| `P96-009` | observables | required for empirical/measurement debug | observable rows classified as measurement equations | empirical rows treated as primitive structural equations |
| `P96-010` | parafunc/steady-state formulas | required for steady/init interpretation | formulas copied/transformed/blocked with target-code-witness label | arbitrary steady ratios or bank coefficients introduced |
| `P96-011` | parameters/covariances/priors | sidecar for estimation only | numerical/estimation status labelled | priors used as structural proof |

## Future Preflight Rule

If any required row fails, future runtime may still parse or run but cannot be interpreted for the
blocked domain.

Example:

```text
If P96-005 fails, parser or residual checks may be mechanical smoke tests, but policy-rule/output-gap
debug claims are forbidden.
```

## Checklist Verdict

```text
POST_C96_PREFLIGHT_CHECKLIST_CREATED
APPENDIX_C_ONLY_DEBUG_REJECTED_FOR_FULL_BGS_INTERPRETATION
```

