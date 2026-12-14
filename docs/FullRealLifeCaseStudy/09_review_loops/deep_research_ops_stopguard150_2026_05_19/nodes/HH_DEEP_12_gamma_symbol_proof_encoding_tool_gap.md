# HH-DEEP-12 Packet: Gamma Symbol Proof-Encoding Tool Gap

Date: 2026-05-19
Operation id: `OP-062`
Primary node: `HH-DEEP-01`
Selected node: `TOOL-GAMMA-SYMBOL-PROOF-ENCODING-01`
Target chapter: Tool-design lessons and household block
Target class: `postdoc_substance`

## Operation Summary

This operation records a proof-tool failure discovered while testing the C.57 habit-normalization
fork. The same algebraic identity could not be encoded when the symbol was named `gamma`, but it
was certified when the symbol was renamed `g`.

This is not a mathematical blocker. It is an executable tool-design requirement for MathDevMCP
symbol handling and assumption encoding.

## Evidence

Failed MathDevMCP call:

```text
lhs = h*gamma - h/gamma
rhs = h*(gamma^2 - 1)/gamma
backend = sympy
status = inconclusive
reason = SymPy could not encode this obligation: Not.eval() takes 2 positional arguments but 3 were given
```

Certified renamed call:

```text
lhs = h*g - h/g
rhs = h*(g*g - 1)/g
backend = sympy
status = equivalent
reason = SymPy simplified lhs - rhs to zero.
```

The equation-level C.57 fraction check was also certified with `g`:

```text
(c - h*g*c_lag)/(1-h*g) - (c - h/g*c_lag)/(1-h/g)
= h*(g*g - 1)*(c - c_lag)/((1-h*g)*(g-h)).
```

## Tool-Design Requirement

Requirement id: `TOOL-MATHDEV-SYMBOL-SANITIZER-01`.

Owner MCP: `MathDevMCP`.

Needed capability:

- preserve the original display symbol `gamma`;
- internally alpha-rename reserved or backend-sensitive symbols before proof encoding;
- report the rename map in the proof obligation result;
- apply nonzero denominator assumptions after renaming rather than raising backend encoding errors.

## Acceptance Test

Given:

```text
lhs = h*gamma - h/gamma
rhs = h*(gamma^2 - 1)/gamma
assumptions = [gamma != 0]
```

the tool should either certify the identity after alpha-renaming `gamma -> g_internal`, or return a
clear semantic assumption error. It must not fail with a backend API arity exception.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| C.57 non-equivalence is unproved because `gamma` encoding failed | `rejected` |
| backend-sensitive symbol handling can block valid DSGE proof obligations | `admitted_tool_gap` |
| MathDevMCP needs symbol sanitizer / alpha-renaming layer | `tool_requirement_created` |

## Chapter Readiness Delta

The household chapter gains a reliable proof-status distinction:

```text
mathematical_non_equivalence_certified_with_renamed_symbol_tool_gap_recorded
```

This prevents the chapter from mistaking a proof-tool encoding failure for economic uncertainty.
