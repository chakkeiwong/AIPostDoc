# DATA-OBC-DEEP-02 Packet: OBC Runtime Semantics And QE Feedback

Date: 2026-05-19
Primary node: `DATA-OBC-DEEP-01`
Child nodes: `CH-OBC-INSPECTOR-01`, `CH-OBC-QE-GAP-LINK-01`
Target chapter: OBC and diagnostic implementation semantics
Target class: `mod_candidate_promotion`

## Operation Summary

This operation refines the OBC branch. It does not run pydsge and does not validate runtime OBC
behavior. It uses source witnesses and existing diagnostic fixtures to classify what the current
`.mod` candidates can and cannot prove.

The main chapter delta is that OBC semantics are tied directly to the QE feedback equations through
the gap `r-rn`. Treating `r=rn` as an ordinary global policy equation would erase the mechanism that
the constrained-runtime semantics are meant to expose.

## Source Witnesses

- YAML declares `r` as constrained:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:10`.
- YAML policy rule and QE feedback equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:139-141`.
- YAML constraint placeholder:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:143-144`.
- YAML lower-bound object:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:205`.
- OBC diagnostic fixtures:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-placeholder/branch_report.md`,
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-product/branch_report.md`,
  `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-max/branch_report.md`.

## OBC Source Contract

The source contract has four distinct pieces:

| Piece | Witness | Interpretation |
| --- | --- | --- |
| constrained variable | `constrained: [r]` | `r` is not merely an unconstrained policy-rate variable. |
| shadow rule | `rn = rho*rn(-1) + ...` | `rn` is the Taylor/shadow policy object. |
| placeholder constraint | `constraint: r = rn` | source-level placeholder in pydsge-style OBC context. |
| lower-bound object | `x_bar = -(PI/(beta*gamma^(-sig_c))-1)*100 + elb_level` | bound object used to interpret constrained regimes. |

## QE Feedback Link

The YAML QE feedback equations use:

```text
((r - rn) - rho*(r(-1) - rn(-1)))/(1-rho)
```

inside the bond-QE and capital-QE rules. Therefore the OBC gap `r-rn` is not a cosmetic variable:
it can be a policy transmission input. A branch that globally imposes `r=rn` as an ordinary
unconstrained equality removes this gap and cannot test constrained QE feedback behavior.

This statement does not claim that QE feedback is empirically active in the calibrated branch.
The YAML parameter block sets `phi_qeb` and `phi_qek` to zero in the baseline witness. The point is
structural: if a hypothesis world studies nonzero QE feedback, it must preserve the OBC gap
semantics.

## Fixture Ranking

| Fixture | What it proves | What it cannot prove |
| --- | --- | --- |
| `bgs-branch-iter09-obc-placeholder` | preserves the source placeholder `r=rn`; parser/timing smoke succeeds | constrained runtime behavior; binding regime; QE gap dynamics |
| `bgs-branch-iter09-obc-product` | arithmetic complementarity equality can be represented | inequalities and regime selection; economically valid root choice |
| `bgs-branch-iter09-obc-max` | literal `max(x_bar,rn)` is a semantic benchmark and fail-closed parser gap | Dynare-linear implementation or pydsge runtime validation |

## Proposition: Placeholder, Product-Zero, And Max Worlds Are Not Substitutes

### Statement

The three OBC fixture worlds must remain separate diagnostic worlds. None can be promoted to OBC
runtime readiness without a typed inspector or runtime validation.

### Proof

The placeholder world records the source syntax but hides constrained-regime behavior when read as
ordinary Dynare equality. The product-zero world can encode the equality

```text
(r - x_bar)(r - rn) = 0
```

but lacks the inequalities needed to rule out invalid roots. The literal-max world records the
semantic target but is explicitly unsupported by the bounded source evaluator. Since each fixture
passes and fails on different dimensions, replacing one by another would change the hypothesis
world rather than promote a single implementation.

### Status

`proved_by_fixture_comparison`.

## `.mod` Badge Delta

| Badge | Status after this operation | Claim limit |
| --- | --- | --- |
| OBC source placeholder | `admitted` | source syntax only |
| OBC product equality | `admitted_as_arithmetic_fixture` | no inequality semantics |
| OBC literal max | `admitted_as_semantic_fixture_fail_closed` | unsupported runtime expression |
| OBC runtime | `blocked_pending_typed_inspector_or_pydsge_runtime` | no runtime validation |
| QE gap preservation | `required_for_nonzero_phi_qe_worlds` | baseline `phi_qeb=phi_qek=0` limits quantitative relevance |

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `OBC-W1-SOURCE-PLACEHOLDER` | admitted as source witness, rejected as global unconstrained interpretation. |
| `OBC-W2-PRODUCT-ZERO` | admitted as arithmetic fixture, blocked for inequalities. |
| `OBC-W3-LITERAL-MAX` | admitted as semantic benchmark, blocked for runtime. |
| `OBC-W4-NONZERO-QE-FEEDBACK-GAP` | expanded as child: requires preserving `r-rn` and nonzero `phi_qe` hypothesis. |
| `OBC-W5-OBC-RUNTIME-READY` | rejected for current evidence. |

## Tool-Design Requirement

Owner MCP or skill: `DynareMCP` plus `MathDevMCP`.

Capability needed: `typed_obc_runtime_inspector`.

Minimum schema:

```text
constrained_variable,
shadow_rate,
bound_expression,
placeholder_equation,
binding_regime_equations,
nonbinding_regime_equations,
inequality_conditions,
gap_variables_used_downstream,
unsupported_function_nodes,
runtime_validation_status
```

Acceptance test:

Given the BGS YAML, the inspector should identify `r` as constrained, `rn` as the shadow rule,
`x_bar` as the lower-bound object, the QE feedback equations as downstream users of `r-rn`, and
return `runtime_validation_status=blocked` unless a trusted runtime path is supplied.

## Chapter Readiness Delta

OBC readiness improves from:

```text
typed_contract_admitted_runtime_blocked
```

to:

```text
typed_contract_admitted_runtime_blocked_with_qe_gap_dependency_explicit
```

This is thesis-useful because it explains why an apparently small implementation shortcut can erase
the policy mechanism being investigated.
