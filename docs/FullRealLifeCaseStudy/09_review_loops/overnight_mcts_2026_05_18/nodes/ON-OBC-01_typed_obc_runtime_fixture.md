# ON-OBC-01 Typed OBC Runtime Fixture Contract

Date: 2026-05-18
Target class: `evidence_docket`
Objective class: `research_salvage`
Status: `admitted_local_contract_runtime_unvalidated`

## Controller Header

```text
node_id: ON-OBC-01
parent_id: phase10_stop_certificate_2026_05_17
research_question: Can the C.80 lower-bound object be advanced into a typed fixture contract while
  preserving the distinction between mathematical semantics, arithmetic diagnostics, source
  placeholders, and runtime validation?
selection_score: 12
round_budget: 3
rounds_used: 3
disposition: admitted_local_contract_runtime_unvalidated
```

## Round 1: Evidence And Hypotheses

Evidence read:

- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_policy_obc_c80/chapter_package_candidate.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_policy_obc_c80/proof_obligation_ledger.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_policy_obc_c80/source_witness_packet.md`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_9.md`
- iteration-9 OBC branch reports and proposition packets found by repository search.

Witness summary:

- Rendered C.80 is a lower-bound `max` expression.
- YAML supplies `rn` as the shadow/notional rate and a constraint block containing `r=rn`.
- Existing OBC diagnostic branches cover literal max, product-zero, and placeholder worlds.
- The product-zero branch is arithmetically testable but semantically incomplete without
  inequalities.
- Runtime pydsge/OBC behavior has not been executed and remains outside the current scope.

Hypothesis worlds:

| World | Statement | Current status |
| --- | --- | --- |
| `OBC-W1-MAX-MATH` | paper C.80 is the mathematical rule `r=max(x_bar,rn)` | `dominant_semantics_world` |
| `OBC-W2-COMPLEMENTARITY-TYPED` | max can be represented by inequalities plus product-zero | `admitted_mathematical_equivalent` |
| `OBC-W3-PRODUCT-ONLY` | product-zero alone is enough | `rejected_as_semantics_incomplete` |
| `OBC-W4-PYDSGE-PLACEHOLDER` | YAML `r=rn` in a constraint block is a runtime placeholder | `survives_runtime_unvalidated` |
| `OBC-W5-LITERAL-MAX-DYNARE` | literal max can be placed in diagnostic source but fails closed in current tooling | `tool_gap_diagnostic` |

## Round 2: Derivation And Diagnostics

### Typed Complementarity Contract

The mathematical max rule:

```text
r = max(x_bar, rn)
```

is equivalent to:

```text
r >= x_bar,
r >= rn,
(r-x_bar)(r-rn)=0.
```

The proof is already in the Trial-2 OBC package. The key implementation point is that the
inequalities and product-zero expression must travel together. Product-zero alone is only a
root-finding artifact.

### Product-Zero Arithmetic Diagnostics

MathDevMCP arithmetic checks in this node:

```text
(xbar-xbar)*(xbar-rn) = 0
(rn-xbar)*(rn-rn) = 0
```

Both were certified equivalent to zero by SymPy. This demonstrates why product-zero residual
checks can pass in both possible branch assignments. It does not prove correct lower-bound
selection, because the inequalities decide which branch is admissible.

Counterexample to product-only semantics:

```text
rn > x_bar, r = x_bar
```

Product-zero holds, but the max rule requires `r=rn`. Thus product-only semantics must be pruned
as a full OBC representation.

### Runtime Fixture Contract

A future runtime fixture must preserve this typed record:

```text
obc_fixture_id: BGS-C80-RUNTIME-FIXTURE
constrained_variable: r
shadow_variable: rn
lower_bound: x_bar
paper_semantics: r = max(x_bar, rn)
typed_complementarity:
  inequalities:
    - r >= x_bar
    - r >= rn
  product_zero: (r-x_bar)*(r-rn)=0
source_placeholder:
  expression: r = rn
  context: YAML constraint block
diagnostic_worlds:
  - literal_max_fail_closed
  - product_zero_arithmetic_only
  - source_placeholder_runtime_unvalidated
runtime_validated: false
required_future_tests:
  - interior assignment where rn > x_bar selects r=rn
  - constrained assignment where x_bar > rn selects r=x_bar
  - placeholder branch proves it is interpreted by an OBC-aware runtime, not as ordinary equality
```

## Round 3: Dossier Packet And Disposition

Admitted local subclaims:

1. C.80's mathematical lower-bound object is correctly represented by max semantics or a typed
   complementarity system with inequalities.
2. Product-zero arithmetic alone is insufficient and is demoted to diagnostic-only.
3. YAML `r=rn` must be carried as a source/runtime placeholder, not an unconstrained policy
   equality.
4. A concrete typed runtime fixture contract is now specified.

Rejected world:

- `OBC-W3-PRODUCT-ONLY` is rejected as full semantics because it admits invalid branch selections.

Surviving worlds:

- `OBC-W1-MAX-MATH`, dominant mathematical semantics.
- `OBC-W2-COMPLEMENTARITY-TYPED`, best tool representation.
- `OBC-W4-PYDSGE-PLACEHOLDER`, source-level runtime world, unvalidated.
- `OBC-W5-LITERAL-MAX-DYNARE`, fail-closed diagnostic/tool-gap world.

Expanded child nodes:

| Child node | Reason |
| --- | --- |
| `ON-OBC-01a-TYPED-INSPECTOR` | implement or use a tool that carries inequalities, branch selection, and placeholder metadata |
| `ON-OBC-01b-RUNTIME-FIXTURE` | with approval, run a small pydsge/OBC-aware fixture for interior and constrained assignments |
| `ON-OBC-01c-DYNARE-TRANSLATION` | decide whether Dynare should use complementarity tooling, piecewise regimes, or a placeholder warning |

`.mod` candidate/no-mod decision:

- No new `.mod` candidate is created because iteration-9 already has the three diagnostic OBC
  branches: literal max, product-zero, and placeholder.
- No runtime/OBC readiness promotion is justified because no OBC-aware runtime fixture has been
  executed.

Disposition:

```text
admitted_local_contract_runtime_unvalidated
```

Forbidden claims:

- validated OBC runtime behavior;
- policy-block readiness;
- likelihood/filter readiness under OBC;
- treating `r=rn` as ordinary unconstrained policy.

Tool-design lesson:

The three-MCP stack needs a shared typed-complementarity schema. MathDevMCP can certify arithmetic
pieces, DynareMCP can preserve fail-closed diagnostics, and ResearchAssistant can supply source
semantics, but the workflow needs a tool-level object that prevents product-zero and placeholder
worlds from being promoted to OBC correctness.
