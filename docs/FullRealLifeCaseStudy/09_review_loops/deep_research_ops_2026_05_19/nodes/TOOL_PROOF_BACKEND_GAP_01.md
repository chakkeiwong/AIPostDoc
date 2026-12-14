# Tool Requirement: Rational-Expression Assumption Handling

Date: 2026-05-19
Originating run: `deep_research_ops_2026_05_19`
Owner MCP: MathDevMCP
Target class: `tool_design_harvesting_operation`

## Original Failure

During proof operations for household and real-side rational expressions, MathDevMCP returned
backend assumption-encoding errors for identities with nonzero-denominator assumptions:

- habit fraction comparison involving `1-h*gamma` and `1-h/gamma`;
- investment grouping involving `1+B`, `gamma`, and `S`.

## Attempted Remedy

The run supplied explicit nonzero assumptions:

```text
gamma != 0
1-h*gamma != 0
1-h/gamma != 0
1+B != 0
S != 0
```

## Result Of Remedy

The backend did not certify these obligations because assumption encoding failed. Other polynomial
or simpler rational equalities in the same run were certified successfully.

## Remaining Failure

The AI-postdoc workflow cannot rely on backend proof status for common DSGE rational coefficient
identities unless assumptions with nonzero denominators are normalized before backend submission.

## Capability Needed

MathDevMCP should add a rational-expression proof path that:

1. parses nonzero denominator assumptions;
2. cross-multiplies only after recording denominator side conditions;
3. returns both a certified numerator equality and a side-condition ledger;
4. distinguishes backend failure from mathematical non-equivalence.

## Proposed Acceptance Test

The tool should certify:

```text
h*gamma/(1-h*gamma) - (h/gamma)/(1-h/gamma)
= h*(gamma^2-1)/(gamma*(1-h*gamma)*(1-h/gamma))
```

under the assumptions:

```text
gamma != 0
1-h*gamma != 0
1-h/gamma != 0
```

It should also certify:

```text
(1/(1+B))*(i_lag + B*i_lead + q/(gamma^2*S))
= i_lag/(1+B) + B*i_lead/(1+B) + q/((1+B)*gamma^2*S)
```

under:

```text
1+B != 0
gamma != 0
S != 0
```

