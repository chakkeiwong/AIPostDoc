# TOOL-DEEP-02 Packet: Equation-Assumption Rewrite Requirement

Date: 2026-05-19
Operation id: `OP-050`
Primary node: `HH-DEEP-01`
Selected node: `TOOL-EQUATION-ASSUMPTION-REWRITE-03`
Target chapter: Tool design
Target class: `postdoc_substance`

## Operation Summary

This operation converts repeated MathDevMCP proof friction into an executable tool-design
requirement. The issue is not that the mathematics is false; it is that proof obligations often
need equation assumptions to be applied as rewrites before simplification.

## Motivating Failures

### Household Portfolio Scaling

Target:

```text
kh = (RK/(R*pac*KH))*(rk-rd)
```

Assumption:

```text
pac*KH*kh = (RK/R)*(rk-rd)
```

MathDevMCP returned an unverified residual instead of solving/rearranging the assumption.

### Household Habit/MRS Normalization

The attempted C.57 normalization check could not certify the expression because log-deviation
definitions were not encoded as rewrite rules:

```text
C_t/C -> c_t,
C_{t-1}/C -> c_{t-1}/gamma,
h/gamma -> normalized habit coefficient.
```

This requires a typed normalization context, not only raw symbolic equality.

## Required Capability

Owner MCP: `MathDevMCP`, with optional orchestration from `DynareMCP`.

Capability name:

```text
equation_assumption_rewrite_solver
```

Minimum API:

```text
lhs:
rhs:
equation_assumptions:
  - equation:
    solve_for:
    nonzero_conditions:
normalization_context:
  variable:
  steady_value:
  growth_adjustment:
  log_deviation_symbol:
rewrite_trace: true
```

Expected output:

```text
status: proved | refuted | blocked_missing_rewrite_context
rewrite_steps:
side_conditions:
residual_after_rewrite:
claim_limit:
```

## Acceptance Test

Given:

```text
pac*KH*kh = (RK/R)*(rk-rd)
R != 0, pac != 0, KH != 0
```

the tool should prove:

```text
kh = RK*(rk-rd)/(R*pac*KH).
```

Given missing log-deviation definitions for habit normalization, the tool should return:

```text
blocked_missing_rewrite_context
```

with exact missing definitions rather than a generic unverified symbolic residual.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| repeated unverified proof checks are mathematical refutations | `rejected` |
| equation-assumption rewrite need | `specified_with_acceptance_test` |
| typed normalization context need | `specified` |

## Chapter/Tool Readiness Delta

Tool-design readiness improves to:

```text
equation_assumption_rewrite_requirement_with_household_acceptance_tests
```

This is a valid research operation because it converts actual proof attempts into a tool capability
with concrete acceptance criteria.

