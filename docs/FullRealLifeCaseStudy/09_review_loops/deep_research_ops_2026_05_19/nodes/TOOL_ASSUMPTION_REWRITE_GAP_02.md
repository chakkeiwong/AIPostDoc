# Tool Requirement: Equality-Assumption Rewrite And Parameter-Formula Substitution

Date: 2026-05-19
Originating run: `deep_research_ops_2026_05_19`
Owner MCP: MathDevMCP
Target class: `tool_design_harvesting_operation`

## Original Failure

During this run, MathDevMCP certified several direct polynomial identities but did not use simple
equality assumptions as rewrite rules in two proof obligations:

1. SDF sign simplification:

```text
OM*xhat + OM*rd = 0
```

under:

```text
xhat = -rd
```

2. Parameter-function alias:

```text
rho_qe_b1 = rootb1 + rootb2
```

under:

```text
rho_qe_b1 = rootb1 + rootb2
```

In both cases the backend returned `unverified` rather than applying the supplied equality
assumption.

## Attempted Remedy

The proof obligations were submitted with explicit equality assumptions. Direct symbolic
equivalence without assumptions worked for other obligations in the same run, including:

- C.71 grouping;
- C.76 balance-sheet substitution;
- C.77 aggregate-minus-bank-held residual;
- normalized capital `k_1` identity.

## Result Of Remedy

The equality assumptions were not converted into rewrite substitutions. The SDF proof obligation
returned backend expression:

```text
OM*(rd + xhat)
```

and the parameter alias obligation returned:

```text
rho_qe_b1 - rootb1 - rootb2
```

This is a tool limitation, not mathematical evidence against the propositions.

## Remaining Failure

The AI-postdoc workflow needs to handle common research claims of the form:

```text
given source formula A = f(B), prove expression E(A,B) = 0
```

Without equality-assumption rewriting, the agent must either hand-derive simple substitution steps
or risk misclassifying tool limitations as mathematical uncertainty.

## Capability Needed

MathDevMCP should add an assumption-rewrite proof path that:

1. parses equality assumptions into candidate substitutions;
2. applies acyclic substitutions before simplification;
3. records which assumptions were used;
4. refuses cyclic or ambiguous substitutions with a clear diagnostic;
5. distinguishes `unverified_due_to_rewrite_not_applied` from genuine non-equivalence.

## Proposed Acceptance Tests

Test 1:

```text
lhs: OM*xhat + OM*rd
rhs: 0
assumptions: xhat = -rd
expected: equivalent, used_assumption: xhat = -rd
```

Test 2:

```text
lhs: rho_qe_b1
rhs: rootb1 + rootb2
assumptions: rho_qe_b1 = rootb1 + rootb2
expected: equivalent, used_assumption: rho_qe_b1 = rootb1 + rootb2
```

Test 3:

```text
lhs: (1-(1-delta)/gamma)*gamma
rhs: gamma - 1 + delta
assumptions: gamma != 0
expected: equivalent, side_condition: gamma != 0
```

## Tool-Design Delta

The previous tool gap packet covered rational-expression denominator assumptions. This packet is
distinct: it covers equality-assumption rewriting and source parameter-function substitution.

Together they imply that MathDevMCP should expose a richer proof-obligation result type:

```text
status,
backend_status,
used_assumptions,
unused_assumptions,
side_conditions,
rewrite_steps,
normalized_residual,
tool_limitation_kind
```

## Postdoc Process Lesson

When a proof backend returns `unverified`, the AI-postdoc must not immediately demote the
mathematical claim. It must ask whether the missing piece is a research assumption, a derivation
gap, or a tool-encoding gap. This operation classifies the current failures as tool-encoding gaps
because the hand substitutions are direct and the same backend certified adjacent direct
identities.
