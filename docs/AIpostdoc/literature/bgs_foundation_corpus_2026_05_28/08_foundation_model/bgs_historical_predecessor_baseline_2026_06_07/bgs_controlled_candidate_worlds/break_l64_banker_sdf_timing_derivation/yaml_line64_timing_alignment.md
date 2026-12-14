# YAML Line 64 Timing Alignment

Date: 2026-06-07

Target line:

```text
~ omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)
```

## Alignment Table

| YAML piece | source timing audit | status |
| --- | --- | --- |
| `omeg*OM` | level-times-linearized representation of `Omega * hat(Omega_t)` from C.34/C.75 | `plausible_from_C34_with_C75_hazard` |
| `-rd(-1)*OM` | household SDF piece reconstructed from `(Lambda_t/Lambda_{t-1}) Rd_{t-1}=1`, log-linearized as `hat(Lambda_t/Lambda_{t-1})=-rd_{t-1}` | `plausible_not_certified_by_C75` |
| `theta*NU_N` | first-order coefficient from the continuation bracket `(1-theta)+theta(1+mu_t)nu_{n,t}` | `plausible_with_scaling_convention` |
| `(1+MU)*nu_n` | derivative of `(1+mu_t)nu_{n,t}` with respect to `nu_{n,t}` | `plausible_from_C34` |
| `MU*mu` | derivative of `(1+mu_t)nu_{n,t}` with respect to `mu_t`, written in the YAML's scaled-deviation convention | `plausible_with_scaling_convention` |

## Adjacent Row Consistency

| row | YAML content | timing interpretation | status |
| --- | --- | --- | --- |
| line 58 | capital shadow value uses `omeg(+1)`, `rk(+1)`, and current `rd` | C.35 forward FOC from `t` to `t+1` | `consistent` |
| line 60 | bond shadow value uses `omeg(+1)`, `rb(+1)`, and current `rd` | C.36 forward FOC from `t` to `t+1` | `consistent` |
| line 62 | `nu_n = omeg(+1)+rd` | C.37 forward FOC for value of net worth at `t+1` | `consistent` |
| line 64 | `omeg` uses `rd(-1)` | reconstructed C.34/C.75 current SDF from `t-1` to `t` | `plausible_not_certified` |
| line 66 | old-bank net worth uses `rd(-1)` | C.24/C.76 repayment of deposits raised at `t-1` | `consistent` |

## Candidate-World Implication

Before this package, `BGS-CW-A` carried a placeholder:

```text
source-timing branch to be derived from BGS C.75 and GK banker-SDF recursion
```

The leading no-runtime timing hypothesis is:

```text
omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)
```

That is identical to the YAML line-64 timing choice in `BGS-CW-B`, but it remains a hypothesis
because the C.75 witness is hazardous. Therefore line 64 should not be closed as an active timing
hazard. The current source-favored active branch differences remain:

```text
BREAK-EQ8-001
BREAK-L68-001
```

Line 64 remains an audit hazard because C.75's printed/extracted layout is fragile. A later
stronger source/PDF/layout inspection, author-code semantics, or runtime-semantics plan is needed
before the branch can be closed.

## Alignment Verdict

```text
YAML_LINE64_RD_LAG_IS_LEADING_NO_RUNTIME_HYPOTHESIS
BGS_CW_A_LINE64_TIMING_NOT_CERTIFIED_BY_C75
BREAK_L64_TIMING_REMAINS_UNRESOLVED_WITH_NO_RUNTIME_CERTIFICATE
PRINTED_C75_HAZARD_RETAINED_AS_AUDIT_NOTE
NO_CODE_EDIT_OR_RUNTIME_AUTHORIZED
```
