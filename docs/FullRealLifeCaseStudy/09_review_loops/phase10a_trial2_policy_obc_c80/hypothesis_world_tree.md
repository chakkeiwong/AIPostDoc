# Trial-2 Policy/QE/OBC C.80 Hypothesis World Tree

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Research-Salvage Question

What lower-bound semantics should be carried forward for BGS C.80, and which branches are merely
diagnostic artifacts rather than runtime validation?

## Candidate Worlds

| World | Choices | Witnesses | Status |
| --- | --- | --- | --- |
| `OBC-W1-MAX-MATH` | paper C.80 is the mathematical max rule `r=max(x_bar,rn)` | rendered C.80 crop | `dominant_semantics_world` |
| `OBC-W2-COMPLEMENTARITY-TYPED` | max rule represented as two inequalities plus product-zero | proposition packet and hand proof | `mathematically_equivalent_world` |
| `OBC-W3-PRODUCT-ONLY` | product-zero equality without inequalities | iter09 product branch | `diagnostic_only_incomplete` |
| `OBC-W4-PYDSGE-PLACEHOLDER` | YAML `r=rn` in constraint block is an OBC runtime placeholder | YAML constraint block, pydsge-source interpretation | `source_semantics_survivor_runtime_unvalidated` |
| `OBC-W5-LITERAL-MAX-DYNARE` | literal `max` in Dynare-like source | iter09 max branch | `fail_closed_translation_gap` |
| `OBC-W6-UNCONSTRAINED-TAYLOR` | `r=rn` as ordinary unconstrained equality | placeholder branch constrained-regime residual | `rejected_as_general_policy_semantics` |

## Rejected Or Demoted Worlds

| World | Decision | Reason |
| --- | --- | --- |
| `OBC-W3-PRODUCT-ONLY` | demoted | product-zero omits inequalities and admits invalid regimes |
| `OBC-W6-UNCONSTRAINED-TAYLOR` | rejected as C.80 semantics | ignores lower-bound max; placeholder branch fails constrained-regime residual as standalone equality |
| `OBC-LITERAL-MAX-FAIL-MEANS-PAPER-WRONG` | rejected | parser/translation failure is a tool gap, not model evidence |

## Surviving Worlds

1. `OBC-W1-MAX-MATH`: dominant mathematical semantics.
2. `OBC-W2-COMPLEMENTARITY-TYPED`: equivalent representation and best target for typed tooling.
3. `OBC-W4-PYDSGE-PLACEHOLDER`: source-level runtime placeholder world, not validated here.
4. `OBC-W5-LITERAL-MAX-DYNARE`: useful fail-closed tool diagnostic.

## Next Research Branches

- implement or plan a typed OBC inspector that stores inequalities and product-zero together;
- if approved later, run a tiny pydsge/runtime fixture to validate placeholder semantics;
- propagate OBC tags into diagnostic `.mod` portfolios so `r=rn` cannot be mistaken for an
  unconstrained Taylor rule.
