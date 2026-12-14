# CH-OBC-01 OBC/Lower-Bound Chapter Package Deepening

Date: 2026-05-18
Target class: `chapter_package`
Objective class: `research_salvage` and `tool_design`

## Controller Header

```text
node_id: CH-OBC-01
parent_id: ON-OBC-01
target_chapter: Policy/QE/OBC lower-bound semantics
chapter_completion_impact: admits mathematical max/complementarity chapter package while
  preserving runtime validation blocker
chapter_package_requirements_advanced: economic background; max/complementarity proof;
  product-only counterexample; source placeholder interpretation; tool translation implications
chapter_package_requirements_missing: pydsge runtime validation; typed inspector execution;
  production Dynare translation path
chapter_readiness_before: partial_blocked_runtime
chapter_readiness_after: chapter_package_accepted_math_semantics_runtime_blocked
depth: 2
max_depth: 4
local_round_budget: 5
parent_chapter_gap: OBC mathematics were clear but runtime/tool status needed chapter packaging
selection_score: 14
rounds_used: 5
disposition: chapter_package_accepted_math_semantics_with_runtime_child_blocked
```

## Round 1: Source Witnesses And Hypotheses

Primary witnesses:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_policy_obc_c80/chapter_package_candidate.md`;
- OBC fixture branches in `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-*`;
- previous node `ON-OBC-01_typed_obc_runtime_fixture.md`.

Hypothesis worlds:

| World | Statement | Status |
| --- | --- | --- |
| `OBC-CH-W1-MAX-MATH` | paper object is a max/lower-bound rule | admitted mathematical semantics |
| `OBC-CH-W2-COMPLEMENTARITY` | max is equivalently represented by typed inequalities plus product-zero | admitted mathematical semantics |
| `OBC-CH-W3-PRODUCT-ONLY` | product-zero alone is enough | rejected |
| `OBC-CH-W4-PYDSGE-PLACEHOLDER` | YAML `r=rn` is runtime placeholder | survives, runtime unvalidated |
| `OBC-CH-W5-LITERAL-MAX-DYNARE` | literal max branch is a useful fail-closed diagnostic | admitted diagnostic-only |

## Chapter Economic Background

The lower-bound block determines how monetary policy behaves when the notional Taylor-rule rate
falls below the effective lower bound. Economically this is a regime object: the shadow or notional
rate can move with fundamentals while the observed policy rate is pinned by the bound. That matters
for QE because asset purchases and central-bank liquidity are interpreted in a policy environment
where ordinary interest-rate adjustment may be constrained.

For implementation, the same economic object can appear in several technical forms. A paper may
write `r = max(x_bar, rn)`. A complementarity solver may need inequalities plus a zero-product
condition. A pydsge YAML file may place `r=rn` inside an OBC constraint block as a placeholder
whose meaning comes from runtime metadata. A smooth Dynare diagnostic branch may fail on literal
`max`. These are different representations of the lower-bound object, and the chapter must keep
them separate.

## Round 2: Derivations And Diagnostics

Max/complementarity proposition:

```text
r = max(x_bar, rn)
```

is equivalent to:

```text
r >= x_bar
r >= rn
(r - x_bar)(r - rn) = 0
```

under real scalar ordering. The proof is included in the Trial-2 OBC package.

Product-only counterexample:

If `rn > x_bar`, product-zero permits `r=x_bar`, but the max rule requires `r=rn`. Therefore
product-zero alone is not equivalent to the lower-bound max rule.

MathDevMCP note:

MathDevMCP could not certify the product-zero identity under a substitution assumption in this
session because the backend did not apply `r = xbar` as a rewrite. That is a tool limitation for
substitution/inequality reasoning, not a counterexample to the hand proof.

## Round 3: Provisional Disposition And Children

Admitted local subclaims:

1. Max/complementarity mathematical semantics are chapter-ready.
2. Product-zero-only semantics are rejected as incomplete.
3. YAML `r=rn` must remain source-level placeholder/runtime world, not ordinary unconstrained
   Taylor-rule equality.
4. Literal `max` failure is a translation/tool gap, not paper-error evidence.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `CH-OBC-01a-TYPED-INSPECTOR` | schema-level OBC parser/inspector |
| `CH-OBC-01b-RUNTIME-FIXTURE` | runtime validation only if allowed |
| `CH-OBC-01c-DYNARE-TRANSLATION` | translate complementarity to supported diagnostic representation |

## Round 4: Chapter Integration And `.mod` Implications

Chapter status:

```text
chapter_package_accepted_math_semantics_runtime_blocked
```

`.mod` implications:

- iteration-9 OBC branches remain diagnostic fixtures;
- product-zero branch cannot be promoted as OBC semantics;
- literal-max fail-closed behavior is good diagnostic behavior, not runtime validation;
- no implementation-ready OBC `.mod` exists.

### Implementation Implications

Accepted math semantics permit a future tool to represent the lower bound as a typed
complementarity object. The tool should carry the constrained variable, shadow variable, lower
bound, inequalities, and product-zero condition together. If the inequalities are missing, the
object is not the max rule.

The source-placeholder world means that a bare `r=rn` line cannot be interpreted without its YAML
constraint-block context. In an ordinary equation block it would be an unconstrained Taylor-rule
equality. In an OBC block it is a runtime placeholder candidate. The difference must be recorded in
the intermediate representation.

Literal `max` remains diagnostic-only. A parser that fails closed on unsupported `max` is useful
because it prevents silent smoothing or accidental equality substitution. But that failure is not a
paper error and not evidence that the policy block is impossible.

### Next Tests

| Test | Pass condition | Fail/block condition |
| --- | --- | --- |
| Typed OBC inspector | extracts `r`, `rn`, `x_bar`, inequalities, and source placeholder from the branch | cannot distinguish max/product/placeholder worlds |
| Runtime fixture | validated OBC-aware runtime reproduces interior and constrained regimes | runtime unavailable or placeholder interpreted as ordinary equality |
| Dynare translation path | complementarity/max semantics are translated to an explicitly supported diagnostic representation | translation uses product-zero alone or silently drops inequalities |
| Branch badge update | OBC_runtime badge is pass/fail/blocked with evidence path | badge remains prose-only |

## Round 5: Review, Codex Response, And Backpropagation

Claude review target: `chapter_package`.

Backpropagation:

```text
chapter_readiness_before: partial_blocked_runtime
chapter_readiness_after: chapter_package_accepted_math_semantics_runtime_blocked
remaining_gap: typed runtime validation and Dynare translation path
```

Tool-design requirement:

```text
original_failure: OBC max, product-zero, placeholder, and literal-max branches were easy to conflate
attempted_remedy: chapter package separates mathematical semantics, source placeholder, and runtime
  validation
result_of_remedy: OBC math chapter can be accepted while runtime remains blocked
remaining_failure: no typed OBC runtime inspector in the MCP stack
owner_mcp_or_skill: DynareMCP plus MathDevMCP
schema_or_api_need: typed_obc_contract with constrained variable, shadow variable, bound,
  inequalities, complementarity expression, source placeholder, and runtime_validated flag
motivating_case_artifact: phase10a_trial2_policy_obc_c80/chapter_package_candidate.md
proposed_acceptance_test: product-zero-only fixture is rejected for OBC semantics unless inequality
  fields are present and checked
```
