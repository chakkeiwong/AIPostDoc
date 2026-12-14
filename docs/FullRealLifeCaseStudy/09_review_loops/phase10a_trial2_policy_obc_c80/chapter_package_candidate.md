# Trial-2 Chapter Package Candidate: Policy/QE/OBC Lower-Bound Semantics

Date: 2026-05-17
Dossier target: policy/QE/OBC block around C.80
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Iteration: Phase 10a Trial-2 substantive iteration 4 of 10
Status before critic review: `chapter_package_candidate_pending_claude`

## Reader-Facing Thesis

This package does not claim to validate BGS lower-bound runtime behavior. It asks:

> What mathematical and source-level objects are represented by C.80 and the YAML constraint block,
> and how should the toolchain avoid confusing them?

The answer is:

1. The paper C.80 object is a lower-bound max rule.
2. The mathematical max rule is equivalent to a typed complementarity system with inequalities.
3. Product-zero arithmetic without inequalities is not equivalent to the max rule.
4. YAML `r=rn` should be treated as a source-level OBC runtime placeholder, not as an ordinary
   unconstrained Taylor-rule equality.
5. DynareMCP's fail-closed literal max behavior is useful, but it is not runtime validation.

The parent policy/OBC chapter remains blocked from final promotion because runtime OBC semantics
have not been validated.

## Economic Background

The monetary policy block distinguishes an interior or shadow rate from the actually constrained
policy rate. In a lower-bound episode, shocks to the notional rule may change expectations even
when the observed policy rate is pinned by the bound. This is why C.80 is not just a smooth Taylor
rule. It is a regime-switching or complementarity object.

For model implementation, this distinction is high stakes. A diagnostic `.mod` that treats `r=rn`
as a normal equality erases the lower bound. A product-zero equation can find roots that violate the
bound unless inequalities are attached. A literal `max` expression may be mathematically faithful
but unsupported by a smooth solver. The toolchain must preserve these differences.

## Source Witnesses

See `source_witness_packet.md`. The key witnesses are:

- rendered page 57 crop for C.80;
- YAML Taylor/shadow-rate equation for `rn`;
- YAML constraint block `r=rn`;
- YAML `x_bar` definition;
- Iteration 9 OBC diagnostic branches for literal max, product-zero, and placeholder worlds.

## Notation And Timing

See `notation_timing_dictionary.md`. The core objects are:

```text
r      = constrained policy rate,
rn     = notional or shadow Taylor-rule rate,
x_bar  = lower bound.
```

The current package treats C.80 as typed non-smooth policy semantics, not as an ordinary smooth
equation.

## Proposition 1: The Max Rule Is Equivalent To Typed Complementarity

### Statement

For real `r`, `x_bar`, and `rn`, the max rule:

```text
r = max(x_bar, rn)
```

is equivalent to:

```text
r >= x_bar,
r >= rn,
(r-x_bar)(r-rn)=0.
```

### Proof

If `r=max(x_bar,rn)`, then `r` is at least both arguments. It also equals one of the two arguments,
so either `r-x_bar=0` or `r-rn=0`; therefore the product is zero.

Conversely, suppose the two inequalities and product-zero condition hold. The product-zero
condition says `r=x_bar` or `r=rn`. If `r=x_bar`, then the inequality `r>=rn` implies
`x_bar>=rn`, so `x_bar` is the maximum. If `r=rn`, then `r>=x_bar` implies `rn>=x_bar`, so `rn` is
the maximum. Therefore `r=max(x_bar,rn)`.

### Status

`proved_by_hand`. MathDevMCP cannot currently certify the whole theorem because its expression
schema does not encode max or inequalities.

## Proposition 2: Product-Zero Alone Is Not Enough

### Statement

The equation:

```text
(r-x_bar)(r-rn)=0
```

without inequalities is not equivalent to the max rule.

### Proof

Let `rn > x_bar`. Product-zero permits `r=x_bar`, because then `(r-x_bar)=0`. But the max rule
requires `r=rn`. Therefore product-zero alone admits an invalid lower-branch solution.

Similarly, if `x_bar > rn`, product-zero permits `r=rn`, while the max rule requires `r=x_bar`.

### Diagnostic Evidence

The iter09 product-zero branch passes arithmetic residual checks in both interior and constrained
assignments. That is exactly why it is useful as a diagnostic artifact and insufficient as an OBC
semantics proof.

### Status

`proved_by_counterexample`.

## Proposition 3: YAML `r=rn` Is A Source-Level Placeholder World

### Statement

The YAML constraint block `r=rn` should be treated as a pydsge-style source-level OBC placeholder,
not as a standard unconstrained policy equation.

### Evidence

The YAML source separately declares `r` as constrained, defines `x_bar`, and places `r=rn` in a
constraint block. The placeholder diagnostic branch has zero residual in an interior assignment
`r=rn=1`, but fails as a standalone equality in a constrained assignment such as `r=0`, `rn=-1`.

This means `r=rn` cannot be interpreted as the entire lower-bound semantics. It needs runtime OBC
metadata or a solver that knows the constraint.

### Status

`candidate_semantics`, not runtime validation.

## Proposition 4: Literal `max` Failure Is A Tool Translation Gap, Not Model Evidence

### Statement

DynareMCP's literal max diagnostic branch preserves the unsupported `max` expression and fails
closed during translation/residual evaluation. This is useful tool behavior but not evidence that
the paper's C.80 equation is wrong.

### Evidence

The iter09 max branch report records:

- source parser records the max expression;
- timing inspection succeeds;
- translation and residual evaluation fail closed on unsupported `max`.

### Status

`diagnostic_evidence`.

## Hypothesis Tree Summary

| World | Decision |
| --- | --- |
| `OBC-W1-MAX-MATH` | dominant paper mathematical semantics |
| `OBC-W2-COMPLEMENTARITY-TYPED` | equivalent representation and best tooling target |
| `OBC-W3-PRODUCT-ONLY` | diagnostic only, incomplete |
| `OBC-W4-PYDSGE-PLACEHOLDER` | source-level survivor, runtime unvalidated |
| `OBC-W5-LITERAL-MAX-DYNARE` | fail-closed tool diagnostic |
| `OBC-W6-UNCONSTRAINED-TAYLOR` | rejected as general C.80 semantics |

## Implementation Implications

DynareMCP should not flatten these worlds into one status. The next tool feature should carry a
typed OBC record:

```text
constrained_variable: r
shadow_variable: rn
lower_bound: x_bar
math_semantics: max
complementarity_conditions:
  - r >= x_bar
  - r >= rn
  - (r-x_bar)(r-rn)=0
source_placeholder: r = rn
runtime_validated: false
```

Diagnostic `.mod` files may test arithmetic pieces, but they must remain labelled as diagnostic.

## Forbidden Claims

This package forbids:

- "The BGS OBC runtime semantics are validated."
- "`r=rn` is an unconstrained Taylor rule."
- "Product-zero residual success proves the lower bound."
- "Literal max translation failure is a paper/model error."
- "The policy block is Dynare, likelihood, or TFP ready."

## Chapter-Package Decision Before Critic Review

The narrow OBC package is a candidate for local admission of mathematical semantics subclaims. The
full policy/QE/OBC chapter remains:

```text
blocked_by_tool_or_gate_absence
```

Because this is iteration 4 of 10, acceptance should continue Phase 10a rather than move to Phase
10.
